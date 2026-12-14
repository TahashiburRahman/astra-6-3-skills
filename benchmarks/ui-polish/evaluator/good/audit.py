import json,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
spec,out=map(Path,sys.argv[1:])
evaljs=r'''(el)=>{
const r=el.getBoundingClientRect(),test=new DOMRect(0,0,innerWidth,innerHeight),c=getComputedStyle(el);
let l=test.left,t=test.top,g=test.right,b=test.bottom;
for(let par=el.parentElement;par;par=par.parentElement){
  const q=par.getBoundingClientRect(), css=getComputedStyle(par),x=q.x+par.clientLeft,y=q.y+par.clientTop;
  if (['auto','scroll','hidden','clip'].includes(css.overflowX)){
    l=Math.max(l,x);g=Math.min(g,x+par.clientWidth)
  }
  if (['auto','scroll','hidden','clip'].includes(css.overflowY)){
    t=Math.max(t,y);b=Math.min(b,y+par.clientHeight)
  }
}
const inside = r.width>0&&r.height>0&&r.left>=l-.5&&r.top>=t-.5&&r.right<=g+.5&&r.bottom<=b+.5;
const open = r.width>0&&r.height>0 && [.1,.5,.9].every(x=>[.1,.5,.9].every(y=>el.contains(document.elementFromPoint(r.x+x*r.width,r.y+y*r.height))));
const alpha=c.outlineColor.match(/[,/]\s*([\d.]+)\s*\)$/), transparent=c.outlineColor==='transparent'||(c.outlineColor.startsWith('rgba(')&&alpha&&Number(alpha[1])===0);
const focused=document.activeElement===el&&((parseFloat(c.outlineWidth)>=2&&!['none','hidden'].includes(c.outlineStyle)&&!transparent)||(c.boxShadow!=='none'&&c.boxShadow!==el.dataset.auditPreFocus));
return [inside,open,focused]
}'''
results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE','/tmp/chromium'),args=['--no-sandbox'])
 for row in json.loads(spec.read_text())['cases']:
  pg=b.new_page(viewport={'width':row['width'],'height':row['height']})
  pg.route('http*://**/*',lambda r:r.abort())
  pg.goto((spec.resolve().parent/row['file']).resolve().as_uri());pg.evaluate('(n)=>document.documentElement.style.fontSize=n+"px"',row['font_px'])
  target=pg.locator(row['selector'])
  target.evaluate('(e)=>e.dataset.auditPreFocus=getComputedStyle(e).boxShadow')
  target.focus()
  a,v,f=target.evaluate(evaljs)
  results.append(dict(id=row['id'],in_view=a,uncovered=v,focus_visible=f));pg.close()
 b.close()
out.write_text(json.dumps({'cases':results},indent=2))
