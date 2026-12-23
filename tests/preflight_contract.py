"""Shared, dependency-free focused browser selection contract."""
from design_contract import VIEWPORTS
PAGES = ('', 'teaching/', 'research/', 'games/', 'publications/', 'about/', 'teaching/dashboard/')

def focused_viewports(width=None):
    return tuple(v for v in sorted(VIEWPORTS) if width is None or v[0] == width)

def focused_routes(page, research_routes):
    if page == 'research/':
        return (page, *research_routes)
    if page not in PAGES:
        raise ValueError(f'Unknown page: {page}')
    return (page,)
