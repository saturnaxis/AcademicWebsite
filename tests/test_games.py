import copy, json, re, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'tests')]
from design_contract import GAME_FACTS
from scripts import build
from scripts.games import ARTWORK, SEPARATE_SITE, check_catalog, load_games, load_guides, validate_games, validate_guides

class GameTests(unittest.TestCase):
    def setUp(self):
        self.games=load_games();self.projects,_=build.load()
    def test_every_game_has_details(self):
        check_catalog(self.games,self.projects)
        with self.assertRaises(ValueError): check_catalog({k:v for k,v in list(self.games.items())[1:]},self.projects)
        with self.assertRaises(ValueError): check_catalog({**self.games,'Unknown':{}},self.projects)
    def test_invalid_details(self):
        changes=(('topics',[]),('topics',['Motion','Motion']),('devices',''),('status',None),('download',''),('synopsis',''),('synopsis','x'*281),('screenshots',[]),('screenshots',[{'path':'assets/images/portrait.jpg','alt':'a','caption':'b'}]*2),('screenshots',[{'path':'assets/images/game-missing.webp','alt':'a','caption':'b'}]*2),('extra','x'))
        for key,value in changes:
            games=copy.deepcopy(self.games);next(iter(games.values()))[key]=value
            with self.subTest(key=key,value=value),self.assertRaises(ValueError): validate_games(games)
    def test_card_and_popup(self):
        page=build.render('games')
        cards=re.findall(r'<article class="project-card".*?</article>',page,re.S)
        self.assertEqual(len(cards),len(self.games))
        for p in self.projects:
            if p['category']=='games': self.assertEqual(p['description'].rstrip('.').count('.'),0,p['id'])  # A tile has one sentence.
        for card in cards:
            self.assertEqual(card.count('class="summary"'),1)
            for absent in ('<dl','class="project-group"'): self.assertNotIn(absent,card)  # Compact: the facts are in Details.
            self.assertIn('>Play ↗</a>',card);self.assertNotIn('Visit project',card)
        for ident in self.games:
            self.assertEqual(page.count(f'<template id="game-details-{ident}">'),1)
            details=page[page.index(f'<template id="game-details-{ident}">'):]
            self.assertEqual(tuple(re.findall(r'<dt>(.*?)</dt>',details))[:len(GAME_FACTS)],GAME_FACTS)
        for line in (SEPARATE_SITE,ARTWORK): self.assertEqual(page.count(line),len(self.games))
        for absent in ('id="search"','id="result-count"','id="empty"'): self.assertNotIn(absent,page)
    def test_details_only_where_a_game_opens(self):
        self.assertIn('game-details-PhysicsQuest_LostLab',build.render('teaching'))
        self.assertNotIn('game-details-',build.render('publications'))
    def test_no_game_loads_inside_the_site(self):
        for page in ('games','teaching','teaching/dashboard'): self.assertNotIn('<iframe',build.render(page))
    def test_screenshots(self):
        shown=[s['path'] for g in self.games.values() for s in g['screenshots']]
        self.assertEqual(len(set(shown)),len(shown))
        page=build.render('games');start=page.index('<template id="game-details-')
        for path in shown:
            self.assertEqual(page.count('src="../'+path+'"'),1)
            self.assertGreater(page.index(path),start)  # Requested only when a popup opens.
            self.assertLess((ROOT/path).stat().st_size,150_000)
        for p in self.projects:
            if p['category']=='games': self.assertTrue(p['artwork']['path'].endswith('-card.webp') and p['artwork']['alt'] and 'Screenshot' in p['artwork']['credit'] and 'ChatGPT 6.2 Sol' in p['artwork']['credit'])
    def test_names(self):
        self.assertEqual({p['id']:p['title'] for p in self.projects}['PhysicsQuestRPG'],'PhysicsQuest RPG')
class GuideTests(unittest.TestCase):
    def setUp(self):
        self.games=load_games();self.guides=load_guides(self.games)
    def test_guides_on_the_games_page(self):
        page=build.render('games')
        self.assertEqual([g['id'] for g in self.guides],['at-events'])
        for g in self.guides: self.assertEqual(page.count(f'id="{g["id"]}"'),1);self.assertIn(f'<a href="#{g["id"]}">',page)
    def test_invalid_guides(self):
        for key,value in (('game','Unknown'),('id','At events'),('title',''),('lead',''),('tips',[]),('tips',[{'name':'Only a name'}]),('extra','x')):
            guides=copy.deepcopy(self.guides);guides[0][key]=value
            with self.subTest(key=key,value=value),self.assertRaises(ValueError): validate_guides(guides,self.games)
        with self.assertRaises(ValueError): validate_guides(self.guides*2,self.games)
    def test_the_lost_laboratory_belongs_to_one_course(self):
        courses=json.loads((ROOT/'data/courses.json').read_text())
        self.assertEqual([c['code'] for c in courses if 'lost-laboratory' in c['resources']],['PHYS 2425'])
        self.assertNotIn('in class',build.render('games'))
if __name__=='__main__': unittest.main()
