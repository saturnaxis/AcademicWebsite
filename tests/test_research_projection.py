import copy, unittest
from unittest.mock import patch
from scripts import build

class ResearchProjectionTests(unittest.TestCase):
    """Only papers with a study reach the theme pages and the explorer; the constellation uses the whole list."""
    def setUp(self):
        self.projects=build.load()[0]; self.content=build.load_content(self.projects); self.base=build.leo_graph(self.projects)
    def test_listed_papers_have_no_study(self):
        page=build.render('research'); topics=[build.render('research/'+t) for t in self.base['counts']]
        for paper in build.load_papers(self.content):
            self.assertNotIn(f'data-paper="{paper["id"]}"',page)
            for html in topics: self.assertNotIn(paper['title'],html)
    def test_explicit_associations_only(self):
        content=copy.deepcopy(self.content); study=content['publications'][0]; themes=study['themes']; study['themes']=themes[:1]
        with patch.object(build,'load_content',return_value=content): graph=build.leo_graph(self.projects)
        for theme,count in self.base['counts'].items(): self.assertEqual(graph['counts'][theme],count-(theme in themes[1:]))
