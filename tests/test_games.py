import copy, json, re, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'tests')]
from design_contract import GAME_FACTS
from scripts import build
from scripts.games import SEPARATE_SITE, check_catalog, load_games, validate_games

class GameTests(unittest.TestCase):
    def setUp(self):
        self.games=load_games();self.projects,_=build.load()
    def test_every_game_has_details(self):
        check_catalog(self.games,self.projects)
        with self.assertRaises(ValueError): check_catalog({k:v for k,v in list(self.games.items())[1:]},self.projects)
        with self.assertRaises(ValueError): check_catalog({**self.games,'Unknown':{}},self.projects)
    def test_invalid_details(self):
        changes=(('topics',[]),('topics',['Motion','Motion']),('devices',''),('status',None),('download',''),('controls',[]),('parts',[{'name':'Only a name'}]),('extra','x'))
        for key,value in changes:
            games=copy.deepcopy(self.games);next(iter(games.values()))[key]=value
            with self.subTest(key=key,value=value),self.assertRaises(ValueError): validate_games(games)
        games=copy.deepcopy(self.games);game=next(iter(games.values()));game['parts'].append(game['parts'][0])
        with self.assertRaises(ValueError): validate_games(games)
    def test_card_and_popup(self):
        page=build.render('games')
        cards=re.findall(r'<article class="project-card".*?</article>',page,re.S)
        self.assertEqual(len(cards),len(self.games))
        for card in cards:
            self.assertEqual(tuple(re.findall(r'<dt>(.*?)</dt>',card))[:len(GAME_FACTS)],GAME_FACTS)
            self.assertIn('>Play ↗</a>',card);self.assertNotIn('Visit project',card)
        for ident in self.games: self.assertEqual(page.count(f'<template id="game-details-{ident}">'),1)
        self.assertEqual(page.count(SEPARATE_SITE),len(self.games))
        for absent in ('id="search"','id="result-count"','id="empty"'): self.assertNotIn(absent,page)
    def test_details_only_where_a_game_opens(self):
        self.assertIn('game-details-PhysicsQuest_LostLab',build.render('teaching'))
        self.assertNotIn('game-details-',build.render('publications'))
    def test_no_game_loads_inside_the_site(self):
        for page in ('games','teaching','teaching/dashboard'): self.assertNotIn('<iframe',build.render(page))
    def test_names(self):
        self.assertEqual({p['id']:p['title'] for p in self.projects}['PhysicsQuestRPG'],'PhysicsQuest RPG')
if __name__=='__main__': unittest.main()
