import unittest
from unittest.mock import patch
from scripts import build

class FeaturedTeachingTests(unittest.TestCase):
    def test_render(self):
        projects,_=build.load()
        html=build.featured_teaching(projects,'../')
        self.assertEqual(html.count('class="teaching-feature"'),4)
        for ident in ('ModernPhysics','CalculusGuide','IntroPhysics','PhysicsQuest_LostLab'):
            p=next(p for p in projects if p['id']==ident)
            self.assertIn(f'data-launch="{ident}"',html)
            self.assertIn(f'data-project-detail="{ident}"',html)
            self.assertIn(p['homepage'] or p['repo'],html)
        self.assertIn('href="../teaching/dashboard/"',html)
        self.assertIn(build.decorate_artwork('teaching',html,projects),build.render('teaching'))
        self.assertNotIn('class="teaching-action-grid"',build.render('teaching/dashboard'))
    def test_invalid_selection(self):
        projects,_=build.load()
        for raw in ('[]','["ModernPhysics","ModernPhysics","IntroPhysics","CalculusGuide"]','["ModernPhysics","missing","IntroPhysics","CalculusGuide"]'):
            with patch.object(build,'read',return_value=raw),self.assertRaises(ValueError):
                build.featured_teaching(projects,'../')
