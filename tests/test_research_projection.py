import unittest
from copy import deepcopy
from scripts import build
from scripts.publication_merge import merge_fixture, research_projection, scholarly_links
from scripts.scix_sync import SyncError

class ResearchProjectionTests(unittest.TestCase):
    def setUp(self):
        self.projects=build.load()[0]
        self.local=build.load_content(self.projects)['publications']
        self.base=build.leo_graph(self.projects)
        self.fixture=merge_fixture(self.local, {'synthetic':True,'publications':[
            {'bibcode':'2026ApJ..1234.0456Q','doi':['10.1234/fixture'],'title':'Synthetic only','authors':['Fixture'],'year':'2026'}]})
    def test_unassigned_does_not_change_graph(self):
        graph=build.leo_graph(self.projects,fixture_candidate=self.fixture)
        self.assertEqual(graph['bibliography_total'],self.base['bibliography_total']+1)
        self.assertEqual({k:v for k,v in graph.items() if k!='bibliography_total'}, {k:v for k,v in self.base.items() if k!='bibliography_total'})
        self.assertNotIn('Synthetic only',build.render('research'))
    def test_explicit_associations_only(self):
        candidate=deepcopy(self.fixture)
        candidate['publications'][0]['themes']=[]
        graph=build.leo_graph(self.projects,fixture_candidate=candidate)
        self.assertEqual(graph['publication_total'],self.base['publication_total']-1)
        self.assertEqual(graph['counts']['exomoons'],self.base['counts']['exomoons']-1)
        self.assertNotIn(self.local[0]['id'],[p['id'] for p in graph['papers']])
    def test_reject_unreviewed_and_nonfixture(self):
        candidate=deepcopy(self.fixture); candidate['bibliography_only'][0]['themes']=['exomoons']
        with self.assertRaises(SyncError): research_projection(self.local,fixture_candidate=candidate)
        with self.assertRaises(SyncError): research_projection(self.local,fixture_candidate={'synthetic':False})
    def test_stable_ids_and_links(self):
        candidate=merge_fixture(self.local,{'synthetic':True,'publications':[{'bibcode':'2026ApJ..1234.0456Q','doi':[self.local[0]['links']['publication']],'title':'Fixture','authors':['Fixture']}]})
        graph=build.leo_graph(self.projects,fixture_candidate=candidate)
        self.assertEqual(graph['papers'],self.base['papers'])
        record=next(p for p in research_projection(self.local,fixture_candidate=candidate)['associated'] if p['id']==self.local[0]['id'])
        self.assertEqual(record['result'],self.local[0]['result'])
        self.assertIn('scix',scholarly_links(record))
        self.assertEqual(graph['shared'],self.base['shared'])
