import copy, unittest, json
from scripts.content import validate, postcard, FIELDS, ROOT
class ContentTests(unittest.TestCase):
 def setUp(self):
  self.projects=json.loads((ROOT/'data/projects.json').read_text()); self.data={k:[] for k in FIELDS}
  self.data['research']=[dict(id='fixture-theme',title='Test theme',overview='Test only')]
  self.record=dict(id='fixture-paper',title='Test fixture <not science>',authors=['Fixture author'],year=2026,type='Test only',themes=['fixture-theme'],summary=dict(about='Fixture question',importance='Fixture context',relevance='Fixture relevance'),result='Fixture result',figure=None,links={'publication':'https://example.org/test'},projects=[])
  self.data['publications']=[self.record]
 def test_valid(self): self.assertEqual(validate(self.data,self.projects),self.data)
 def test_render(self):
  h=postcard(self.record); self.assertIn('&lt;not science&gt;',h); self.assertIn('Main finding',h); self.assertNotIn('Audio overview',h); self.assertNotIn('data-media',h); self.assertIn('Main finding',postcard(self.record,compact=True))
 def test_optional(self):
  self.record['links']['audio']='https://example.org/audio'; self.record['figure']=self.approved_figure(); validate(self.data,self.projects); h=postcard(self.record,'../'); self.assertIn('Audio overview',h); self.assertIn('alt="Fixture alt"',h); self.assertIn('Fixture caption',h)
 def approved_figure(self):
  return dict(path='assets/images/kepler16-dark.webp',alt='Fixture alt',caption='Fixture caption',credit='Fixture credit',source_url='https://example.org/paper',source_figure='Figure 2',license='CC-BY-4.0',license_url='https://creativecommons.org/licenses/by/4.0/',permission_status='approved',modifications='None',review_evidence='Synthetic test only',review_date='2026-12-22')
 def test_figure_provenance(self):
  for key,value in [('permission_status','pending'),('permission_status','denied'),('source_url','http://example.org'),('license_url',None),('review_date','2026-02-30'),('review_evidence',' '),('modifications',''),('path','assets/images/missing.png')]:
   with self.subTest(key=key,value=value):
    self.record['figure']=dict(self.approved_figure(),**{key:value})
    with self.assertRaises(ValueError): validate(self.data,self.projects)
    with self.assertRaises(ValueError): postcard(self.record)
  for key in self.approved_figure():
   self.record['figure']=self.approved_figure(); del self.record['figure'][key]
   with self.subTest(missing=key),self.assertRaises(ValueError): validate(self.data,self.projects)
 def test_figure_credit(self):
  self.record['figure']=self.approved_figure(); h=postcard(self.record)
  for value in ['CC BY 4.0</a>','href="https://creativecommons.org/licenses/by/4.0/"','href="https://example.org/paper"','Changes: None','Figure 2']: self.assertIn(value,h)
  self.assertIn('<noscript><p class="postcard-credit">Figure. Credit: Fixture credit',h)
  for variant in ('condensed','contextual'): self.assertEqual(postcard(self.record,variant=variant).count('<template data-media="figure"'),1)
  self.record['figure']=None; h=postcard(self.record)
  self.assertNotIn('data-media',h); self.assertIn('Fixture result',h)
 def video(self,**changes):
  return dict(dict(youtube_id='abcDEF_-123',title='Fixture <video>',creator='Fixture creator',kind='simulation',source='authors',description='Fixture description',start=None,captions='available',review_evidence='Synthetic test only',review_date='2026-12-23'),**changes)
 def test_video_validation(self):
  self.record['story']=self.story()
  for good in (self.video(),self.video(start=75),self.video(source='publisher',captions='unconfirmed')):
   self.record['video']=good; self.assertEqual(validate(self.data,self.projects),self.data)
  bad=[self.video(**{k:v}) for k,v in [('youtube_id','short'),('youtube_id','abc/../?x=1'),('youtube_id',None),('title',' '),('creator',''),('description',''),('kind','advert'),('kind',[]),('source','unknown'),('captions',True),('start',0),('start',True),('start','75'),('review_date','2026-02-30'),('review_evidence',''),('extra','x'),('poster',None)]]+[None,'https://youtu.be/x']
  for value in bad:
   self.record['video']=value
   with self.subTest(value=value),self.assertRaises(ValueError): validate(self.data,self.projects)
  self.record['video']=self.video(); self.record['links']['video']='https://example.org/video'
  with self.assertRaises(ValueError): validate(self.data,self.projects)
  del self.record['links']['video'],self.record['story']
  with self.assertRaises(ValueError): validate(self.data,self.projects)
 def test_video_postcard(self):
  self.record['story']=self.story(); self.record['video']=self.video(start=75); self.record['links']['software']='https://github.com/example/code'; h=postcard(self.record)
  self.assertIn('&lt;video&gt;',h); self.assertIn('href="https://www.youtube.com/watch?v=abcDEF_-123&amp;t=75s" data-media-open="video"',h)
  card,popup=h.split('<template data-media="video"'); popup,bar=popup.split('</template>',1); card+=bar  # Nothing inside a template loads until the reader opens it.
  for absent in ('<iframe','<img','ytimg','youtube.com/embed'): self.assertNotIn(absent,card)
  self.assertEqual(popup.count('<iframe'),1); self.assertIn('src="https://www.youtube.com/embed/abcDEF_-123?rel=0&amp;start=75"',popup); self.assertNotIn('autoplay',h)
  for variant in ('condensed','contextual'): self.assertEqual(postcard(self.record,variant=variant).count('<template data-media="video"'),1)
  self.record['figure']=self.approved_figure(); h=postcard(self.record)
  places=[h.index(x) for x in ('>Journal</a>','>Main figure</a>','>YouTube</a>','>GitHub</a>') if x in h]; self.assertEqual(places,sorted(places)); self.assertGreaterEqual(len(places),3)
 def test_unconfirmed_captions_make_no_claim(self):
  from scripts.content import postcard_video
  self.assertIn('Captions available',''.join(postcard_video(self.video(),'Fixture')))
  h=''.join(postcard_video(self.video(source='publisher',captions='unconfirmed'),'Fixture'))
  self.assertIn('Fixture creator · From the journal publisher</p>',h); self.assertNotIn('aptions',h)
 def test_published_videos(self):
  from scripts import build
  records={r['id']:r['video'] for r in json.loads((ROOT/'data/publications.json').read_text()) if 'video' in r}
  self.assertEqual({k:v['youtube_id'] for k,v in records.items()},{'patel-2026-tidally-torn':'eJvsEVhTSzw','kipping-2022-exomoon-survey':'Blej3YvveCI','satyal-2022-moon-packing':'28T91fgkpkA'})
  h=build.render('research/exomoons'); self.assertIn('watch?v=eJvsEVhTSzw',h)
  self.assertIn('only when you open one of its videos',h)
 def test_simulation_validation(self):
  from scripts.content import load
  published=next(r for r in json.loads((ROOT/'data/publications.json').read_text()) if r['id']=='quarles-2016-alpha-centauri')['simulation']
  self.record['story']=self.story(); self.record['simulation']=published; self.assertEqual(validate(self.data,self.projects),self.data)
  bad=[dict(published,**{k:v}) for k,v in [('path','assets/media/research/missing.mp4'),('path','https://example.org/a.mp4'),('poster','assets/images/portrait.jpg'),('title',''),('credit',None),('permission_status','pending'),('review_date','2026-02-30'),('extra','x')]]+[None,{}]
  for value in bad:
   self.record['simulation']=value
   with self.subTest(value=value),self.assertRaises(ValueError): validate(self.data,self.projects)
  self.record['simulation']=published; self.record['video']=self.video()
  with self.assertRaises(ValueError): validate(self.data,self.projects)
  del self.record['video'],self.record['story']
  with self.assertRaises(ValueError): validate(self.data,self.projects)
 def test_published_simulations(self):
  from scripts import build
  records={r['id']:r for r in json.loads((ROOT/'data/publications.json').read_text()) if 'simulation' in r}
  self.assertEqual(set(records),{'quarles-2016-alpha-centauri','quarles-2019-early-solar-system'})
  for ident,theme in (('quarles-2016-alpha-centauri','circumstellar-planets'),('quarles-2019-early-solar-system','solar-system-dynamics')):
   s=records[ident]['simulation']; h=build.render('research/'+theme)
   self.assertNotIn('CC',s['credit']+s['modifications'])  # Both papers predate the AAS open license.
   for value in ('<video class="media-player" controls playsinline preload="metadata"','>Simulation</a>','src="../../'+s['path']+'"','width="1280" height="720"','No sound'): self.assertIn(value,h)
   for absent in ('autoplay','<iframe'): self.assertNotIn(absent,h)
   for variant in ('condensed','contextual'): self.assertEqual(postcard(records[ident],variant=variant).count('<video'),1)
 def test_published_figures(self):
  records=json.loads((ROOT/'data/publications.json').read_text())
  self.assertEqual({r['id']:1+len(r.get('gallery',[])) for r in records if r['figure']},{'briseno-2026-moon-packing':1,'patel-2026-tidally-torn':1,'wagner-2025-astrometry':1,'beichman-2025-worlds-next-door':1,'quarles-2020-circumstellar-stability':2,'quarles-2019-obliquity-binaries':1,'hong-2019-kepler-1647':1,'quarles-2018-circumbinary-stability':2,'quarles-2018-planet-packing':4,'quarles-2018-forced-eccentricity':4,'quarles-2017-trappist-1':1,'quarles-2016-alpha-centauri':4,'barnes-2016-early-venus':1})
  for record in records:
   for figure in [record['figure'],*record.get('gallery',[])] if record['figure'] else []:
    with self.subTest(figure=figure['path']):
     self.assertTrue(30<=len(figure['caption'].split())<=50)
     # AAS journals became open access in October 2021. Before that, the authors control reproduction and AAS holds the copyright.
     license,holder=('CC-BY-4.0','© The Author(s)') if record['year']>2021 else ('Shown by an author with attribution','© Mary Ann Liebert, Inc.') if record['type']=='Astrobiology' else ('Reproduced by permission of the AAS','© AAS')
     self.assertEqual(figure['license'],license); self.assertEqual(figure['source_url'],record['links']['publication'])
     if record['year']<2022: self.assertTrue(figure['credit'].endswith(holder))
     self.assertIn(str(record['year']),figure['credit']); self.assertNotEqual(figure['alt'],figure['caption'])
 def test_gallery(self):
  second=dict(self.approved_figure(),path='assets/images/kepler16-light.webp',alt='Second alt',caption='Second caption')
  self.record['story']=self.story(); self.record['figure']=self.approved_figure(); self.record['gallery']=[second]
  self.assertEqual(validate(self.data,self.projects),self.data); h=postcard(self.record,'../')
  self.assertEqual(h.count('<template data-media="figure"'),1); self.assertIn('>Figures</a>',h); self.assertNotIn('Main figure',h)
  self.assertLess(h.index('Fixture alt'),h.index('Second alt')); self.assertEqual(h.split('<noscript>')[1].split('</noscript>')[0].count('href="../assets/images/kepler16-'),2)  # Both reachable without scripting.
  for gallery in ([],None,[dict(second,permission_status='pending')],[self.approved_figure()],[second,second],[dict(second,path=f'assets/images/tile-{n}.svg') for n in ('research','games','education','game-lab','game-rpg','game-run')]):
   self.record['gallery']=gallery
   with self.subTest(gallery=gallery),self.assertRaises(ValueError): validate(self.data,self.projects)
  self.record['gallery']=[second]; self.record['figure']=None
  with self.assertRaises(ValueError): validate(self.data,self.projects)
 def test_vertical_video(self):
  from scripts.content import postcard_video,validate_video
  self.assertIn('class="media-player media-player-vertical"',''.join(postcard_video(self.video(vertical=True),'Fixture')))
  self.assertNotIn('vertical',''.join(postcard_video(self.video(),'Fixture')))
  for value in (False,'yes',1.0,None):
   with self.subTest(value=value),self.assertRaises(ValueError): validate_video(self.video(vertical=value))
 def test_image_size(self):
  from scripts.content import image_size
  images=ROOT/'assets/images'
  for name,size in [('figure-briseno-2026-moon-packing.webp',(2400,1253)),('figure-patel-2026-tidally-torn.webp',(2400,1672)),('figure-wagner-2025-astrometry.jpg',(1088,390)),('figure-beichman-2025-worlds-next-door.jpg',(1280,953)),('wizard-portrait.webp',(320,480)),('tile-research.svg',None)]:
   with self.subTest(name=name): self.assertEqual(image_size(images/name),size)
  self.assertIn('width="',postcard(dict(self.record,figure=self.approved_figure())))
 def test_study_addresses(self):
  from scripts.content import study_href
  from scripts import build
  data={k:json.loads((ROOT/f'data/{k}.json').read_text()) for k in ('publications','research')}
  for record in data['publications']:
   href=study_href(data,record,'../'); theme=href.split('/')[2]
   with self.subTest(record=record['id']):
    self.assertEqual(href,f'../research/{theme}/#paper-{record["id"]}')
    self.assertEqual(theme,next(t for t in record['themes'] if t!='stellar-binaries'))
    self.assertIn(f'id="paper-{record["id"]}"',build.render('research/'+theme))
  home=build.render('home'); highlights=[h['target'] for h in json.loads((ROOT/'data/highlights.json').read_text()) if h['kind']=='publications']
  for record in (r for r in data['publications'] if r['id'] in highlights):
   self.assertIn(f'href="{study_href(data,record)}" data-paper-detail="{record["id"]}"',home)
  self.assertIsNone(study_href(data,dict(data['publications'][0],themes=['stellar-binaries'])))
 def test_theme_page_order(self):
  from scripts import build
  from scripts.content import related_themes
  data={k:json.loads((ROOT/f'data/{k}.json').read_text()) for k in ('publications','research')}
  h=build.render('research/circumstellar-planets')
  parts=['<h1>','id="studies"','class="study-index"','class="theme-postcards"','Software and projects','Research guides and methods','Related themes']
  places=[h.index(p) for p in parts]; self.assertEqual(places,sorted(places))
  # Long lists offer search; short ones do not.
  self.assertLess(h.index('id="studies"'),h.index('class="study-filter"')); self.assertLess(h.index('class="study-filter"'),h.index('class="study-index"'))
  self.assertNotIn('study-filter',build.render('research/solar-system-dynamics'))
  self.assertEqual([t['id'] for t in related_themes(data,'exomoons')],['circumstellar-planets'])
  self.assertEqual([t['id'] for t in related_themes(data,'solar-system-dynamics')],['habitability-climate'])
  self.assertEqual(related_themes(dict(data,publications=[]),'solar-system-dynamics'),[])
  from scripts.content import research_theme_page
  projects=json.loads((ROOT/'data/projects.json').read_text())
  h=research_theme_page(dict(data,publications=[]),projects,'solar-system-dynamics')
  self.assertIn('browse my publications',h)
  for absent in ('Browse studies','Software and projects','Related themes'): self.assertNotIn(absent,h)
 def test_study_filter_threshold(self):
  from scripts.content import browse_studies, STUDY_FILTER_MIN
  def page(count,videos=0):
   rows=[dict(self.record,id=f'fixture-{i}',story=self.story(),**({'video':self.video()} if i<videos else {})) for i in range(count)]
   return browse_studies(rows)
  self.assertNotIn('study-filter',page(STUDY_FILTER_MIN-1)); self.assertNotIn('study-index',page(1))
  h=page(STUDY_FILTER_MIN); self.assertIn('class="study-filter" role="search" aria-label="Studies on this page" hidden',h); self.assertNotIn('study-video',h)
  self.assertIn('study-video',page(STUDY_FILTER_MIN,1)); self.assertNotIn('study-video',page(STUDY_FILTER_MIN,STUDY_FILTER_MIN))
 def test_author_terminology(self):
  """Published titles stay as printed; the site's own text follows DESIGN_PRINCIPLES.md."""
  import re
  def strings(value,key=''):
   if isinstance(value,dict):
    for k,v in value.items(): yield from strings(v,k)
   elif isinstance(value,list):
    for v in value: yield from strings(v,key)
   elif isinstance(value,str): yield key,value
  avoid=re.compile(r'\b(?:solar system|Solar system|[Mm]oon-(?:mass|sized?))\b')
  for name in ('publications','research','courses','resources','highlights','projects'):
   for key,value in strings(json.loads((ROOT/f'data/{name}.json').read_text())):
    if name=='publications' and key=='title': continue
    with self.subTest(file=name,key=key): self.assertIsNone(avoid.search(value),value)
 def story(self,headline=8,overview=70,finding=30):
  return {k:' '.join(['word']*n) for k,n in dict(headline=headline,overview=overview,finding=finding).items()}
 def test_story_validation(self):
  self.record['story']=self.story(); self.assertEqual(validate(self.data,self.projects),self.data)
  for lengths in [(6,60,25),(14,90,45)]:
   self.record['story']=self.story(*lengths); validate(self.data,self.projects)
  bad=[self.story(*n) for n in [(5,70,30),(15,70,30),(8,59,30),(8,91,30),(8,70,24),(8,70,46)]]
  bad+=[None,{},'text',dict(self.story(),extra='x'),dict(self.story(),finding=7)]
  for value in bad:
   self.record['story']=value
   with self.subTest(value=value),self.assertRaises(ValueError): validate(self.data,self.projects)
 def test_story_postcard(self):
  self.record['story']=dict(self.story(),headline='A headline with <markup> to escape here'); self.record['links']['software']='https://github.com/example/code'
  h=postcard(self.record)
  parts=['postcard-headline','postcard-title','postcard-meta','postcard-authors','postcard-overview','postcard-result','postcard-links postcard-actions']
  self.assertEqual([h.count(f'class="{p}"') for p in parts],[1]*len(parts))
  places=[h.index(p) for p in parts]; self.assertEqual(places,sorted(places))
  self.assertIn('&lt;markup&gt;',h); self.assertIn('Main finding',h)
  for absent in ('<figure>','<img','postcard-question','data-media'): self.assertNotIn(absent,h)
  self.record['figure']=self.approved_figure(); h=postcard(self.record,'../')
  self.assertIn('href="../assets/images/kepler16-dark.webp" data-media-open="figure"',h)
  self.assertLess(h.index('<img'),h.index('</template>')); self.assertLess(h.index('</template>'),h.index('postcard-actions'))
  self.assertTrue(h.endswith('</a></div></article>'))  # The action bar closes the card.
  self.record['figure']['permission_status']='pending'
  with self.assertRaises(ValueError): postcard(self.record)
 def test_story_leaves_compact_cards_unchanged(self):
  for variant in ('condensed','contextual'):
   before=postcard(self.record,variant=variant); after=postcard(dict(self.record,story=self.story()),variant=variant)
   self.assertEqual(before,after)
 def test_invalid(self):
  for key,value in [('themes',['missing']),('links',{'video':'javascript:alert(1)'}),('year',True),('figure',dict(path='../private.pdf',alt='a',caption='b',credit='c'))]:
   d=copy.deepcopy(self.data); d['publications'][0][key]=value
   with self.subTest(key=key),self.assertRaises(ValueError): validate(d,self.projects)
 def test_duplicate(self):
  self.data['publications'].append(copy.deepcopy(self.record))
  with self.assertRaises(ValueError): validate(self.data,self.projects)
 def test_relationships(self):
  p=next(p for p in self.projects if p['category']=='education'); self.data['resources']=[dict(id='fixture-resource',project=p['id'],group='Fixture')]; self.data['courses']=[dict(id='fixture-course',title='Fixture',institution='Fixture',resources=['fixture-resource'])]; self.data['highlights']=[dict(id='fixture-highlight',kind='resources',target='fixture-resource')]; validate(self.data,self.projects); self.data['highlights'][0]['target']='missing'
  with self.assertRaises(ValueError): validate(self.data,self.projects)

 def test_recent_activity(self):
  from scripts.content import load, recent_activity
  data=load(self.projects); h=recent_activity(data,self.projects)
  self.assertEqual(h.count('id="paper-'),4)
  self.assertEqual(h.count('Why do I care?'),0)
  self.assertEqual(h.count('data-postcard-variant="condensed"'),4)
  self.assertEqual(h.count('data-paper-detail='),4)
  self.assertEqual(h.count('class="scientific-postcard"'),4)
  self.assertEqual(h.count('class="activity-resource"'),2)
  self.assertEqual(h.count('Main finding'),4)
  self.assertIn('A Physicist’s Guide to Calculus',h)
  self.assertIn('Physics Quest: The Lost Laboratory',h)
  self.assertNotIn('fixture',h.lower())
  self.assertNotIn('Audio overview',h)

 def test_teaching_schema(self):
  p=next(p for p in self.projects if p['category']=='games')
  self.data['resources']=[dict(id='game-resource',project=p['id'],group='Interactive learning')]
  self.data['courses']=[dict(id='fixture-course',title='Fixture',institution='Fixture',code='TEST 101',description='Fixture',methods='Fixture',resources=['game-resource'])]
  validate(self.data,self.projects)
  self.data['courses'][0]['methods']=''
  with self.assertRaises(ValueError): validate(self.data,self.projects)

 def test_postcard_author_abbreviation(self):
  from scripts.content import postcard_authors
  names=['Alan Briseño','Shaan D. Patel','Marialis Rosario-Franco','S. Pete Worden','Billy Quarles']
  original=names[:]
  self.assertEqual(postcard_authors(names[:1]),'Briseño, A.')
  self.assertEqual(postcard_authors(names[:4]),'Briseño, A., Patel, S. D., Rosario-Franco, M., Worden, S. P.')
  self.assertEqual(postcard_authors(names),'Briseño, A., Patel, S. D., Rosario-Franco, M., Worden, S. P., et al.')
  self.record['authors']=names
  self.assertIn('et al.',postcard(self.record))
  self.assertNotIn('Quarles',postcard(self.record))
  self.assertEqual(names,original)

 def test_research_umbrella(self):
  self.data['research'].append(dict(id='umbrella',title='Umbrella',overview='Broad scope',children=['fixture-theme']))
  validate(self.data,self.projects)
  for children in ([],['missing'],['umbrella'],['fixture-theme','fixture-theme']):
   d=copy.deepcopy(self.data); d['research'][-1]['children']=children
   with self.subTest(children=children),self.assertRaises(ValueError): validate(d,self.projects)

 def test_canonical_research_cards(self):
  from scripts.content import load, research_theme_cards, research_navigation
  from scripts import build
  data=load(self.projects); cards=research_theme_cards(data)
  self.assertEqual(cards.count('<article '),6)
  self.assertNotIn('id="theme-stellar-binaries"',cards)
  nav=research_navigation(data)
  self.assertIn(cards,build.render('research'))
  self.assertNotIn(nav,build.render('research'))
  self.assertEqual(nav.count('id="theme-'),6)
  for r in data['research']:
   if 'children' not in r: self.assertIn(research_navigation(data,r['id']),build.render('research/'+r['id']))
  self.assertIn('id="theme-exomoons"',cards)

 def test_research_project_roles(self):
  from scripts.content import load
  data=load(self.projects)
  assigned={p for r in data['research'] for key in ('projects','references') for p in r.get(key,[])}
  self.assertEqual(assigned,{p['id'] for p in self.projects if p['category']=='research'})
  for key,refs in [('projects',['spock-tutorial']),('references',['ThreeBody_Stability']),('projects',['missing']),('projects',['CBP_stability','CBP_stability'])]:
   d=copy.deepcopy(data); d['research'][0][key]=refs
   with self.subTest(key=key,refs=refs),self.assertRaises(ValueError): validate(d,self.projects)

 def test_research_routes(self):
  from scripts import build
  routes=build.research_routes(self.projects)
  self.assertEqual(len(routes),6)
  self.assertNotIn('research/stellar-binaries',routes)
  for route in routes:
   h=build.render(route)
   self.assertEqual(h.count('<h1>'),1)
   self.assertIn('href="../../research/" aria-current="page"',h)
   self.assertIn('href="../../publications/"',h)
   self.assertIn('data-root="../../"',h)
   self.assertNotIn('@@',h)
  self.assertIn('Worlds Next Door',build.render('research/circumstellar-planets'))
  self.assertNotIn('Worlds Next Door',build.render('research/circumbinary-planets'))
  for route in routes: self.assertNotIn('For more work on this topic',build.render(route))
