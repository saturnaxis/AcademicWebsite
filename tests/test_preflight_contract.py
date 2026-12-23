import unittest
from preflight_contract import focused_viewports, focused_routes, VIEWPORTS, PAGES

class PreflightContract(unittest.TestCase):
    def test_smallest_first(self):
        self.assertEqual([w for w,h in focused_viewports()],[320,390,768,1440])
        self.assertCountEqual(focused_viewports(),VIEWPORTS)
        self.assertEqual(focused_viewports(768),((768,1024),))
    def test_routes(self):
        leaves=('research/exomoons/','research/circumbinary-planets/')
        self.assertEqual(focused_routes('research/',leaves),('research/',*leaves))
        for page in PAGES:
            if page!='research/': self.assertEqual(focused_routes(page,leaves),(page,))
        with self.assertRaises(ValueError): focused_routes('unknown/',leaves)
