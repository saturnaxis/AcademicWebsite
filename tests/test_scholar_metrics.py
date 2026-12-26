import copy, io, json, sys, tempfile, threading, unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from scripts import scholar_metrics as sm
KEY='k3y'*16; AUTHOR='t_7fmG4AAAAJ'
BY_HAND={'source':'by hand','retrieved':'2026-12-25','citations':4074,'h':26}
# The form of SerpApi's documented answer, with invented counts.
ANSWER={'search_metadata':{'status':'Success'},'search_parameters':{'engine':'google_scholar_author','author_id':AUTHOR,'hl':'en'},'author':{'name':'Billy Quarles'},
        'cited_by':{'table':[{'citations':{'all':4100,'since_2021':2340}},{'h_index':{'all':27,'since_2021':23}},{'i10_index':{'all':46,'since_2021':40}}]}}

class StandIn:
    """A local stand-in for SerpApi that plays its answers in order and repeats the last."""
    def __init__(self,*answers):
        self.answers,self.requests=list(answers),[]
        outer=self
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                outer.requests.append(self.path)
                status,body=outer.answers.pop(0) if len(outer.answers)>1 else outer.answers[0]
                body=body if isinstance(body,bytes) else json.dumps(body).encode()
                self.send_response(status)
                if status==302: self.send_header('Location',outer.base+'/other')
                self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
            def log_message(self,*args): pass
        self.server=ThreadingHTTPServer(('127.0.0.1',0),Handler); self.base=f'http://127.0.0.1:{self.server.server_port}'
    def __enter__(self): threading.Thread(target=self.server.serve_forever,args=(.01,),daemon=True).start(); return self
    def __exit__(self,*args): self.server.shutdown(); self.server.server_close()

class ScholarMetricsTests(unittest.TestCase):
    def run_step(self,*answers,saved=BY_HAND,event='push',today='2027-01-01',key=KEY):
        """The deployment step as the workflow runs it. The key never shows, and a failure changes nothing."""
        waits=[]
        with tempfile.TemporaryDirectory() as folder,StandIn(*(answers or [(500,{})])) as server:
            path,env,summary=(Path(folder)/n for n in ('scholar.json','env','summary')); path.write_text(json.dumps(saved))
            environ={'GITHUB_EVENT_NAME':event,'GITHUB_OUTPUT':str(env),'GITHUB_STEP_SUMMARY':str(summary)}|({'SERPAPI_KEY':key} if key else {})
            with redirect_stdout(io.StringIO()) as printed: self.assertEqual(sm.main(path,environ,lambda k,a: sm.ask(k,a,server.base+'/search',waits.append),today),0)
            self.found=json.loads(path.read_text()); self.requests=server.requests; self.printed=printed.getvalue()
            texts=[path.read_text(),self.printed,*(p.read_text() for p in (env,summary) if p.exists())]
            self.assertEqual(env.exists(),self.found!=saved)
        if key: self.assertNotIn(key,''.join(texts))
        return self.found

    def test_first_reading_then_once_a_month(self):
        new={'source':'SerpApi','retrieved':'2027-01-01','citations':4100,'h':27}
        self.assertEqual(self.run_step((200,ANSWER)),new); self.assertNotIn('::warning::',self.printed)
        self.assertEqual(len(self.requests),1); query=parse_qs(urlsplit(self.requests[0]).query)
        self.assertEqual(query,{'engine':['google_scholar_author'],'author_id':[AUTHOR],'hl':['en'],'api_key':[KEY]})
        for event,today,asked in (('push','2027-02-01',0),('schedule','2027-01-31',0),('schedule','2027-02-01',1),('workflow_dispatch','2027-03-01',0)):
            with self.subTest(event=event,today=today):
                found=self.run_step((200,ANSWER),saved=new,event=event,today=today); self.assertEqual(len(self.requests),asked); self.assertEqual(found['retrieved'],today if asked else '2027-01-01')

    def test_without_a_key_nothing_is_asked(self):
        self.assertEqual(self.run_step((200,ANSWER),key=None),BY_HAND); self.assertEqual(self.requests,[])
        self.assertIn('SERPAPI_KEY',self.printed); self.assertNotIn('::warning::',self.printed)

    def test_failures_keep_the_last_numbers(self):
        for answers,asked,reason in (([(401,{})],1,'refused the key'),([(403,{})],1,'refused the key'),([(429,{})],1,'no searches left'),([(400,{})],1,'rejected'),([(302,{})],1,'rejected'),
                                     ([(503,{'error':'x'})],2,'could not be reached'),([(200,b'<html>')],1,'expected form'),([(200,[])],1,'expected form'),([(200,b' '*(sm.MAX_BYTES+1))],1,'too large')):
            with self.subTest(status=answers[0][0],reason=reason):
                self.assertEqual(self.run_step(*answers),BY_HAND); self.assertEqual(len(self.requests),asked)
                self.assertIn('::warning::',self.printed); self.assertIn(reason,self.printed)
        self.assertEqual(self.run_step((200,ANSWER),key='not a key'),BY_HAND); self.assertEqual(self.requests,[])
        self.assertEqual(self.run_step((500,{}),(200,ANSWER))['h'],27)  # Asked once more.

    def test_doubtful_answers_are_refused(self):
        def changed(*steps,value):
            body=copy.deepcopy(ANSWER); part=body
            for step in steps[:-1]: part=part[step]
            part[steps[-1]]=value; return body
        table=('cited_by','table')
        for body in (changed('search_metadata','status',value='Error'),changed('search_parameters','author_id',value='other'),changed('author','name',value='Somebody Else'),changed('author',value=None),
                     changed('cited_by',value=[]),changed(*table,value=[]),changed(*table,0,value={'citations':4100}),changed(*table,0,'citations','all',value='4100'),changed(*table,1,'h_index','all',value=90),
                     changed(*table,1,value={'indice_h':{'all':27}}),changed(*table,0,'citations','all',value=900),changed(*table,1,'h_index','all',value=3)):
            with self.subTest(body=json.dumps(body)[:200]): self.assertEqual(self.run_step((200,body)),BY_HAND); self.assertIn('::warning::',self.printed)

    def test_workflow_boundary(self):
        workflows={p.name:p.read_text() for p in (ROOT/'.github/workflows').glob('*.yml')}; pages=workflows['pages.yml']
        step=next(s for s in pages.split('\n      - ') if 'secrets.SERPAPI_KEY' in s)
        for required in ("if: github.ref == 'refs/heads/main'",'timeout-minutes: 5','id: scholar'): self.assertIn(required,step)
        self.assertTrue(step.endswith('run: python -m scripts.scholar_metrics')); self.assertLess(pages.index('scripts.scholar_metrics'),pages.index('python scripts/build.py'))
        keep=next(s for s in pages.split('\n      - ') if 'path: data/scholar-metrics.json' in s); self.assertIn("if: steps.scholar.outputs.updated == 'true'",keep); self.assertIn('name: saved-scholar',keep)
        save=pages.split('\n  save-citations:\n')[1].split('\n  milestone:\n')[0]; self.assertIn("needs.build.outputs.scholar == 'true'",save)
        for name,text in workflows.items():
            if name!='pages.yml': self.assertNotIn('SERPAPI',text)

if __name__=='__main__': unittest.main()
