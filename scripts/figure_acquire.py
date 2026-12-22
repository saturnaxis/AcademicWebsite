#!/usr/bin/env python3
"""Offline, review-only figure acquisition. Never writes into the website tree."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MAX_ARCHIVE = 64 * 1024**2
MAX_EXPANDED = 256 * 1024**2
MAX_ASSET = 32 * 1024**2
MAX_PIXELS = 40_000_000
MAX_MEMBERS = 5000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_name(name):
    p = PurePosixPath(name)
    require(bool(name) and not p.is_absolute() and '..' not in p.parts
            and '\\' not in name and '\x00' not in name, 'Unsafe archive path')
    return str(p)


def extract(archive, entry):
    require(archive.is_file() and archive.stat().st_size <= MAX_ARCHIVE, 'Archive missing or oversized')
    require(digest(archive.read_bytes()) == entry['archive_sha256'], 'Archive checksum mismatch')
    target = safe_name(entry['source_asset'])
    seen = set()
    total = 0
    result = None
    with tarfile.open(archive, 'r:gz') as tar:
        for member in tar:
            name = safe_name(member.name)
            require(name not in seen and len(seen) < MAX_MEMBERS, 'Duplicate or excessive archive members')
            seen.add(name)
            require(member.isfile() or member.isdir(), 'Unsupported archive member type')
            total += member.size
            require(total <= MAX_EXPANDED and member.size <= MAX_ASSET, 'Expanded size limit exceeded')
            if name == target:
                require(member.isfile(), 'Figure is not a regular file')
                with tar.extractfile(member) as stream:
                    result = stream.read(MAX_ASSET + 1)
                require(len(result) == member.size, 'Truncated asset')
    require(result is not None and digest(result) == entry['source_sha256'], 'Asset missing or checksum mismatch')
    return result


def render(source, fmt, folder):
    from PIL import Image, ImageChops, ImageStat
    import fitz
    evidence = {}
    if fmt == 'pdf':
        with fitz.open(source) as doc:
            require(len(doc) == 1 and not doc.needs_pass, 'Expected one unencrypted PDF page')
            page = doc[0]
            rect = page.rect
            require(rect.width > 0 and rect.height > 0, 'Invalid PDF dimensions')
            scale = 2400 / max(rect.width, rect.height)
            pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False, colorspace=fitz.csRGB)
            image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            evidence['pdf_crop_dimensions_pt'] = [rect.width, rect.height]
        proc = subprocess.run(['pdftoppm', '-f', '1', '-l', '1', '-cropbox', '-scale-to', '2400', '-png', '-singlefile', str(source), str(folder/'independent')], capture_output=True, timeout=60)
        require(proc.returncode == 0, 'Independent PDF rendering failed')
        with Image.open(folder/'independent.png') as other:
            require(abs(other.width-image.width) <= 2 and abs(other.height-image.height) <= 2, 'Renderer dimensions disagree')
            diff = ImageChops.difference(image, other.convert('RGB').resize(image.size))
            mae = sum(ImageStat.Stat(diff).mean)/3
            evidence.update(independent_renderer='Poppler', mean_absolute_rgb_difference=round(mae, 4), poppler_diagnostics=proc.stderr.decode(errors='replace')[:2000])
            require(mae <= 12, 'Independent render differs substantially')
        evidence['primary_renderer'] = 'MuPDF'
    else:
        with Image.open(source) as original:
            require(original.format == 'PNG' and original.width*original.height <= MAX_PIXELS and getattr(original,'n_frames',1)==1, 'Invalid PNG dimensions or format')
            original.load()
            image = original.convert('RGBA' if 'A' in original.getbands() or 'transparency' in original.info else 'RGB')
    require(image.width*image.height <= MAX_PIXELS, 'Pixel limit exceeded')
    # Lossless, no cropping, recoloring, or downsampling of raster source.
    output = folder/'candidate.webp'
    image.save(output, format='WEBP', lossless=True, method=6, exact=True)
    require(output.stat().st_size <= MAX_ASSET, 'Output size limit exceeded')
    with Image.open(output) as decoded:
        require(decoded.size == image.size and decoded.convert(image.mode).tobytes() == image.tobytes(), 'Lossless pixel verification failed')
    evidence.update(dimensions=list(image.size), output_sha256=digest(output.read_bytes()), output_bytes=output.stat().st_size, pixel_roundtrip='exact', visual_approval='pending')
    return evidence


def acquire(manifest, archives, output):
    require(manifest.get('schema_version') == 1 and manifest.get('live_acquisition_enabled') is False, 'Offline manifest required')
    output = output.resolve()
    require(not output.is_relative_to(ROOT) and not ROOT.is_relative_to(output), 'Review output must be outside repository')
    output.mkdir(parents=True, exist_ok=True)
    entries = manifest['figures']
    ids = [e['publication_id'] for e in entries]
    require(len(ids) == len(set(ids)), 'Duplicate publication IDs')
    require(all(re.fullmatch(r'[a-z0-9][a-z0-9-]*', i) for i in ids), 'Invalid publication ID')
    report = []
    for entry in entries:
        ident = entry['publication_id']
        try:
            require(entry['permission_status'] == 'pending_review', 'Only pending review candidates supported')
            require(re.fullmatch(r'\d{4}\.\d{5}v\d+', entry['arxiv_id']), 'Invalid versioned arXiv ID')
            fmt = entry['original_format']
            require(fmt in ('pdf','png') and entry['source_asset'].endswith('.'+fmt), 'Unsupported format')
            data = extract(archives / ('arXiv-'+entry['arxiv_id']+'.tar.gz'), entry)
            destination = output/ident
            require(not destination.exists() and not destination.is_symlink(), 'Existing candidate retained; use fresh output directory')
            with tempfile.TemporaryDirectory(dir=output) as temp:
                folder = Path(temp)/'candidate'; folder.mkdir()
                source = folder/('original.'+fmt); source.write_bytes(data)
                evidence = render(source, fmt, folder)
                record = dict(entry, optimization=evidence, publication_allowed=False)
                (folder/'provenance.json').write_text(json.dumps(record, indent=2, sort_keys=True)+'\n')
                folder.rename(destination)
            report.append({'publication_id':ident,'status':'candidate', **evidence})
        except Exception as exc:
            report.append({'publication_id':ident,'status':'failed','error':str(exc)})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, default=ROOT/'data/publication-figures.json')
    parser.add_argument('--archives', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    report = acquire(json.loads(args.manifest.read_text()), args.archives, args.output)
    print(json.dumps(report, indent=2))
    return int(any(r['status'] != 'candidate' for r in report))


if __name__ == '__main__':
    raise SystemExit(main())
