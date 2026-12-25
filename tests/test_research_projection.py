import copy, unittest
from unittest.mock import patch
from scripts import build

class ResearchProjectionTests(unittest.TestCase):
    """Only papers with a study reach the Research pages and the constellation."""
    def setUp(self):
        self.projects=build.load()[0]; self.content=build.load_content(self.projects); self.base=build.leo_graph(self.projects)
    def test_listed_papers_do_not_change_the_graph(self):
        self.assertEqual(self.base['publication_total'],len(self.content['publications']))
        page=build.render('research')
        for paper in build.load_papers(self.content): self.assertNotIn(paper['id'],{p['id'] for p in self.base['papers']}); self.assertNotIn(f'paper-{paper["id"]}"',page)
    def test_explicit_associations_only(self):
        content=copy.deepcopy(self.content); study=content['publications'][0]; themes=study['themes']; study['themes']=themes[:1]
        with patch.object(build,'load_content',return_value=content): graph=build.leo_graph(self.projects)
        for theme,count in self.base['counts'].items(): self.assertEqual(graph['counts'][theme],count-(theme in themes[1:]))
