import copy, html, json, re, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(ROOT),str(ROOT/'tests')]
from scripts import build
from scripts.media_mentions import load_mentions, validate_mentions
from scripts.records import month
from design_contract import NEWEST_MEDIA

class MediaMentionTests(unittest.TestCase):
    def setUp(self): self.rows=load_mentions()

    def test_invalid_mentions_stop_the_build(self):
        for change in (dict(outlet=' '),dict(title=''),dict(date='2025'),dict(date='2025-13'),dict(kind='podcast'),dict(id='Not An ID'),
                       dict(url='http://example.org/article'),dict(url='javascript:alert(1)'),dict(image='photo.jpg')):
            rows=copy.deepcopy(self.rows); rows[0].update(change)
            with self.subTest(change=change),self.assertRaises(ValueError): validate_mentions(rows)
        for rows in ([],self.rows[::-1],[self.rows[0],*self.rows],[self.rows[0],dict(self.rows[0],id='another-id')]):
            with self.assertRaises(ValueError): validate_mentions(rows)

    def test_about_has_every_mention_and_the_homepage_the_newest(self):
        self.check('about',self.rows); self.check('home',self.rows[:NEWEST_MEDIA])
        self.assertLess(NEWEST_MEDIA,len(self.rows))
        self.assertIn(f'href="about/#in-the-media">See all {len(self.rows)} articles and videos</a>',build.render('home'))
        self.assertNotIn('id="in-the-media"',build.render('research'))

    def check(self, page, rows):
        section=build.render(page).split('<section id="in-the-media"')[1].split('</section>')[0]
        cards=section.split('<li class="mention">')[1:]
        self.assertEqual(len(cards),len(rows))
        for row,card in zip(rows,cards):
            shown=html.unescape(re.sub(r'<[^>]+>','\n',card))
            for value in (row['outlet'],row['title'],month(row['date']),dict(article='Read article',video='Watch video')[row['kind']]): self.assertIn(value,shown)
            self.assertIn(f'href="{html.escape(row["url"])}" target="_blank" rel="noopener noreferrer"',card)
        # The page asks the outlets for nothing, and shows none of their pictures.
        self.assertIsNone(re.search(r'<(?:img|iframe|script|link)\b',section))

if __name__=='__main__': unittest.main()
