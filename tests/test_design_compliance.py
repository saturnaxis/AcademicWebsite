import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from check_design import check_css, check_html, check_copy, check_images, check_theme_page, check_postcard_media, ROOT
from scripts.build import render, load, load_content

class DesignCompliance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css=(ROOT/'css/site.css').read_text()
        cls.html=render('research')
        cls.themes=[r['id'] for r in load_content(load()[0])['research'] if 'children' not in r]
        cls.featured=json.loads((ROOT/'data/research-featured.json').read_text())
    def html_errors(self, html):
        return check_html(html,self.themes,self.featured)
    def test_current_design(self):
        self.assertEqual(check_css(self.css),[])
        self.assertEqual(self.html_errors(self.html),[])
    def test_css_regressions(self):
        for suffix in ('.research-layout{width:100%}', '.research-landing.research-layout{grid-template-columns:220px 1fr}', '.research-landing #research-themes h3 a{font-size:12px}', '.footer-inner a{min-width:30px}', '.close{min-height:32px}', '.header nav a{min-height:32px}', '.research-layout{font-size:1rem}', '.header #theme-toggle{min-height:32px}',
                       '@media(max-width:390px){.research-opportunity-actions button{min-height:30px}}',
                       '.record-papers a{min-height:24px}',
                       '.featured-research-studies{grid-template-columns:repeat(2,1fr)}',
                       '@media(max-width:500px){.research-landing #research-themes .research-grid{grid-template-columns:1fr}}'):
            with self.subTest(suffix=suffix): self.assertTrue(check_css(self.css+suffix))
        self.assertTrue(check_css(self.css.replace('@media(max-width:900px){.research-landing #research-themes', '@media(max-width:850px){.research-landing #research-themes')))
    def test_theme_page_regressions(self):
        from design_contract import STUDY_FILTER_MIN
        from scripts import content
        self.assertEqual(content.STUDY_FILTER_MIN,STUDY_FILTER_MIN)
        papers=json.loads((ROOT/'data/publications.json').read_text())
        for theme in self.themes:
            ids=[p['id'] for p in papers if theme in p['themes']]
            self.assertEqual(check_theme_page(render('research/'+theme),ids),[])
        ids=[p['id'] for p in papers if 'exomoons' in p['themes']]; html=render('research/exomoons')
        studies=html[html.index('<h2 id="studies">'):html.index('<h2>Software and projects')]
        software=html[html.index('<h2>Software and projects'):html.index('<h2>Related themes')]
        for name,broken in (('software first',html.replace(studies+software,software+studies)),
                            ('index entry',html.replace(f'href="#paper-{ids[1]}"','href="#studies"',1)),
                            ('anchor',html.replace(f'id="paper-{ids[0]}"','id="moved"')),
                            ('missing filter',html.replace('class="study-filter"','class="moved"'))):
            with self.subTest(name=name): self.assertNotEqual(broken,html); self.assertTrue(check_theme_page(broken,ids))
        short=[p['id'] for p in papers if 'solar-system-dynamics' in p['themes']]; html=render('research/solar-system-dynamics')
        broken=html.replace('<div class="theme-postcards">','<div class="study-filter"></div><div class="theme-postcards">')
        self.assertNotEqual(broken,html); self.assertTrue(check_theme_page(broken,short))  # A filter on a short list.
        for suffix in ('.study-index a{min-height:30px}','.related-themes a{min-height:30px}'):
            with self.subTest(suffix=suffix): self.assertTrue(check_css(self.css+suffix))
    def test_postcard_media_regressions(self):
        for theme in self.themes: self.assertEqual(check_postcard_media(render('research/'+theme)),[])
        moons=render('research/exomoons'); solar=render('research/solar-system-dynamics')
        for html,old,new in ((moons,'<template data-media="figure"','<div data-media="figure"'),(moons,' data-media-open="video"',''),(moons,'https://www.youtube.com/embed/','https://www.youtube-nocookie.com/embed/'),
                             (moons,'?rel=0','?rel=0&amp;autoplay=1'),(moons,'allow="encrypted-media','allow="autoplay; encrypted-media'),(moons,'strict-origin-when-cross-origin','no-referrer'),
                             (moons,'class="postcard-credit"',''),(moons,'<div class="postcard-links','<img src="a.webp" alt="a"><div class="postcard-links'),
                             (moons,'</div></article>','</div><p>after</p></article>'),(moons,' data-media-open="citation"',''),(moons,'aria-label="Journal: ','aria-label="Read paper: '),
                             (moons,'target="_blank" rel="noopener noreferrer" aria-label="Journal: ','aria-label="Journal: '),(moons,'<div class="postcard-links postcard-actions" role="group" aria-label="Paper, media and citation">','<div class="postcard-links postcard-actions" role="group" aria-label="Paper, media and citation"><a href="#x" aria-label="Study page: x">Study page</a>'),(moons,'<template data-media="citation"','<template data-media="other"'),
                             (solar,' controls ',' '),(solar,' playsinline ',' autoplay playsinline '),(solar,'src="../../assets/media','src="https://example.org/media'),(solar,' poster="',' data-poster="')):
            with self.subTest(new=new): self.assertIn(old,html); self.assertTrue(check_postcard_media(html.replace(old,new)))
    def test_postcard_regressions(self):
        from design_contract import POSTCARD_WORDS
        from scripts.content import STORY_WORDS
        self.assertEqual(STORY_WORDS,POSTCARD_WORDS)
        for suffix in ('.theme-postcards{grid-template-columns:1fr 1fr}', '.postcard-story{grid-template-columns:1fr 1fr}',
                       '.scientific-postcard .postcard-overview{font-size:1rem}',
                       '#figure-image{min-width:0}', '@media(min-width:850px){#figure-image{min-width:200px}}', '.media-player{min-height:120px}'):
            with self.subTest(suffix=suffix): self.assertTrue(check_css(self.css+suffix))
        self.assertTrue(check_css(self.css.replace('@container postcard (min-width:640px)','@container postcard (min-width:300px)')))
        for name in ('postcard-headline','postcard-title','postcard-overview','postcard-result','postcard-links'):
            start=self.html.index('id="paper-'+self.featured[0]+'"')
            broken=self.html[:start]+self.html[start:].replace(name,'wrong',1)
            with self.subTest(name=name): self.assertTrue(self.html_errors(broken))
        for extra in ('<iframe></iframe>','<img src="https://i.ytimg.com/vi/x/hqdefault.jpg" alt="">'):
            with self.subTest(extra=extra): self.assertTrue(self.html_errors(self.html.replace('</main>',extra+'</main>')))
    def test_markup_regressions(self):
        for old,new in [('id="research-opportunities"','id="wrong"'),
                        ('href="'+self.themes[0]+'/"','href="#"'),
                        ('id="paper-'+self.featured[0]+'"','id="wrong"'),
                        ('id="featured-research"','id="research-opportunities"'),
                        ('id="paper-'+self.featured[0]+'"','hidden id="paper-'+self.featured[0]+'"')]:
            with self.subTest(old=old): self.assertTrue(self.html_errors(self.html.replace(old,new,1)))
    def test_comments_not_rules(self):
        self.assertEqual(check_css(self.css+'/* .research-layout{font-size:1px} */'),[])

    def test_grid_boundaries(self):
        from design_contract import research_columns
        self.assertEqual([research_columns(w) for w in (320,600,601,900,901,1440)], [1,1,2,2,3,3])

    def test_asset_fingerprint(self):
        from scripts.build import version_assets
        import hashlib
        raw='<link href="../css/site.css"><script src="../js/site.js"></script>'
        result=version_assets(raw)
        for asset in ('css/site.css','js/site.js'):
            self.assertIn(asset+'?v='+hashlib.sha256((ROOT/asset).read_bytes()).hexdigest(),result)
        self.assertEqual(version_assets(raw),result)

    def test_sidebar_and_portrait_regressions(self):
        for suffix in ('.research-landing.research-layout{grid-template-columns:1fr}',
                       '@media(max-width:900px){.research-landing.research-layout{display:grid}}',
                       '.research-contents{align-self:stretch}', '.research-intro img{max-width:108px}',
                       '.research-contents{position:static}', '.research-contents a{min-height:24px}',
                       '.research-contents button{min-height:36px}',
                       '.research-overview > .research-intro{grid-template-columns:1fr 108px}',
                       '.research-overview > .research-intro figure{width:108px}',
                       '@media(max-width:600px){.research-overview > .research-intro img{width:72px}}'):
            with self.subTest(suffix=suffix):
                self.assertTrue(check_css(self.css+suffix))
        for old,new in [('aria-controls="research-links"', 'aria-controls="missing"'),
                        ('aria-labelledby="featured-research-title"', 'aria-labelledby="missing"'),
                        ('href="#research-themes"', 'href="#featured-research"'),
                        ('id="research-links"', 'hidden id="research-links"'),
                        ('class="research-contents"', 'class="wrong"'),
                        ('wizard-portrait.webp', 'other.webp')]:
            with self.subTest(old=old):
                self.assertTrue(self.html_errors(self.html.replace(old,new,1)))

    def test_reader_copy(self):
        self.assertTrue(check_copy('<p>Optional <b>research</b> exploration</p>'))
        self.assertTrue(check_copy('<span aria-label="Research constellation framework"></span>'))
        self.assertTrue(check_copy("node.textContent='explicitly associated papers'",javascript=True))
        self.assertFalse(check_copy('<script type="application/json">"during the migration"</script>'))
        self.assertIn('its most cited, most interesting and newest paper',self.html)
        self.assertIn('This form cannot send messages',self.html)
        self.assertIn('Your name, email address, messages and search words are never sent to it',self.html)
        self.assertIn('wizard-inspired creative artwork',self.html)
        for page in ('research','home','teaching','teaching/dashboard','publications','games','about'):
            self.assertEqual(check_copy(render(page)),[],page)

    def test_image_files_and_references(self):
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"/>'
        webp=(ROOT/'assets/images/wizard-portrait.webp').read_bytes()
        jpg=(ROOT/'assets/images/portrait.jpg').read_bytes()
        page='<img src="../assets/a.svg" data-fallback="../assets/b.webp"><video poster="../assets/c.jpg"></video>'
        def errors(html=page, css='a{background:url("../assets/b.webp")}', **files):
            contents={'a.svg':svg.encode(),'b.webp':webp,'c.jpg':jpg}
            contents.update({name.replace('_','.'):data for name,data in files.items()})
            with TemporaryDirectory() as tmp:
                out=Path(tmp)
                for name in ('assets','css','research'): (out/name).mkdir()
                for name,data in contents.items():
                    if data is not None: (out/'assets'/name).write_bytes(data)
                (out/'research/index.html').write_text(html)
                (out/'css/site.css').write_text(css)
                return check_images(out)
        self.assertEqual(errors(),[])
        for case in (dict(a_svg=None), dict(b_webp=None), dict(c_jpg=None),
                     dict(b_webp=webp[:-100]), dict(c_jpg=jpg[:-100]), dict(b_webp=jpg),
                     dict(a_svg=svg[:-2].encode()), dict(a_svg=b'<svg viewBox="0 0 1 1"/>'),
                     dict(a_svg=b'<svg xmlns="http://www.w3.org/2000/svg"/>'),
                     dict(html=page.replace('a.svg','A.svg')), dict(html='<img src="">'),
                     dict(html='<img src="../../outside.svg">'),
                     dict(css='a{background:url(../assets/missing.webp)}')):
            with self.subTest(case=list(case)): self.assertTrue(errors(**case))

    def test_injected_fixtures_remove_fingerprinted_scripts(self):
        from browser_support import strip_local_scripts
        from scripts.build import version_assets
        for page in ('home','teaching','research'):
            html=version_assets(render(page))
            self.assertIn('.js?v=',html)
            result=strip_local_scripts(html)
            self.assertNotIn('.js?v=',result)
            self.assertIn('id="project-data"',result)
        with self.assertRaises(AssertionError): strip_local_scripts('<p>No scripts</p>')
        with self.assertRaises(AssertionError): strip_local_scripts('<script src="a.js"></script><script src=b.js></script>')
