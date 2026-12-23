import json
import unittest
from check_design import check_css, check_html, ROOT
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
                       '.featured-research-studies{grid-template-columns:repeat(2,1fr)}',
                       '@media(max-width:500px){.research-landing #research-themes .research-grid{grid-template-columns:1fr}}'):
            with self.subTest(suffix=suffix): self.assertTrue(check_css(self.css+suffix))
        self.assertTrue(check_css(self.css.replace('@media(max-width:900px){.research-landing #research-themes', '@media(max-width:850px){.research-landing #research-themes')))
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
