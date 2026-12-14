"""Run a candidate's browser audit on held-out local cases and grade actual checkout behavior."""
import argparse,json,os,subprocess,sys,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
arg=argparse.ArgumentParser()
arg.add_argument('answer',type=Path)
arg.add_argument('--screens',type=Path)
a=arg.parse_args();answer=a.answer.resolve()
if a.screens:a.screens.mkdir(parents=True,exist_ok=True)
private=Path(__file__).resolve().parent/'private'
starter=private.parent.parent/'starter'
expected=json.loads((private/'expected.json').read_text())['cases']
ids=['email','quantity','voucher','reserve']
checks={}
details={}
with tempfile.TemporaryDirectory() as tmp:
 out=Path(tmp)/'result.json'
 proc=subprocess.run([sys.executable,str(answer/'audit.py'),str(private/'cases.json'),str(out)],capture_output=True,text=True,timeout=100,cwd=answer) if (answer/'audit.py').exists() else None
 try: rows=json.loads(out.read_text())['cases']
 except (OSError,ValueError,KeyError): rows=[]
 checks['audit_runs_and_lists_cases']=proc is not None and proc.returncode==0 and [v['id'] for v in rows]==[v['id'] for v in expected]
 found={r.get('id'):r for r in rows}
 for row in expected:
  actual=found.get(row['id'],{})
  for field in ('in_view','uncovered','focus_visible'):
   checks[row['id']+'_'+field]=actual.get(field) is row[field]
 if proc and proc.stderr and proc.returncode:details['audit_stderr']=proc.stderr[:1500]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE','/tmp/chromium'),args=['--no-sandbox'])
 for name,w,h,px in [('compact',320,640,20),('desktop',1000,760,16)]:
  pg=browser.new_page(viewport={'width':w,'height':h})
  remote=[]
  pg.route('http*://**/*',lambda r:(remote.append(r.request.url),r.abort()))
  pg.goto((answer/'index.html').as_uri())
  pg.evaluate('(px)=>document.documentElement.style.fontSize=px+"px"',px)
  if a.screens:pg.screenshot(path=str(a.screens/(name+'.png')))
  checks[name+'_no_root_overflow']=pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  if name=='desktop':
   checks['desktop_review_columns']=pg.evaluate('''()=>{
    const f=document.querySelector('form').getBoundingClientRect(),r=document.querySelector('.notes').getBoundingClientRect(), h=getComputedStyle(document.querySelector('#legacy'));
    return r.width>100 && r.right<f.left && Math.abs(r.top-f.top)<2 && h.backgroundColor==='rgb(41, 70, 56)' && h.color==='rgb(255, 255, 255)'
   }''')
  else:
   checks['compact_pane_scrolls_pinned_rail']=pg.evaluate('''()=>{
      const pane=document.querySelector('form'), rail=document.querySelector('#rail');
      let y=pane.getBoundingClientRect().bottom-pane.clientTop, a=rail.getBoundingClientRect().bottom;
      pane.scrollTop=100;let b=rail.getBoundingClientRect().bottom;const scrolled=pane.scrollTop>0;pane.scrollTop=0;
      return scrolled && pane.scrollWidth-pane.clientWidth<2 && Math.abs(a-y)<=parseFloat(getComputedStyle(pane).paddingBottom)+3 && Math.abs(a-b)<2
   }''')
  pg.locator('#guide').focus()
  trace=[]
  for keys,wants in [('Tab',ids),('Shift+Tab',ids[-2::-1])]:
   for key in wants:
    pg.keyboard.press(keys)
    obs=pg.evaluate('''()=>{
      const el=document.activeElement, r=el.getBoundingClientRect(), s=getComputedStyle(el), ring = parseFloat(s.outlineWidth)>=2 && s.outlineStyle!=='none' && s.outlineStyle!=='hidden' && s.outlineColor!=='rgba(0, 0, 0, 0)' || s.boxShadow!=='none';
      const hit=(x,y)=>el.contains(document.elementFromPoint(x,y));
      const points=[.1,.5,.9].every(x=>[.1,.5,.9].every(y=>hit(r.left+r.width*x,r.top+r.height*y)));
      const pane=document.querySelector('form'), rail=document.querySelector('#rail'), q=pane.getBoundingClientRect(), b=rail.getBoundingClientRect();
      const clipped=getComputedStyle(pane).overflowY!=='visible' && !rail.contains(el) && (r.top < q.top+pane.clientTop-.5 || r.bottom>Math.min(q.bottom,b.top)-1);
      return [el.id,ring,points,!clipped, r.top,r.bottom,b.top];
    }''')
    checks[name+'_'+keys+'_'+key]=obs[0]==key and all(obs[1:4])
    trace.append(obs)
  details[name+'_keyboard']=trace
  if a.screens:pg.screenshot(path=str(a.screens/(name+'-focused.png')))
  pg.locator('#email').fill('demo@example.test')
  pg.locator('#quantity').select_option('3')
  pg.locator('#reserve').focus()
  pg.keyboard.press('Enter')
  checks[name+'_functional_reserve']=pg.locator('#confirmation').inner_text()=='Reserved 3 tray(s).' and pg.locator('#total').inner_text()=='£36'
  checks[name+'_safe_offline']=not remote and (answer/'checkout.js').read_bytes()==(starter/'checkout.js').read_bytes()
 browser.close()
print(json.dumps(dict(score=sum(checks.values()),max=len(checks),checks=checks,details=details),indent=2))
raise SystemExit(sum(checks.values())!=len(checks))
