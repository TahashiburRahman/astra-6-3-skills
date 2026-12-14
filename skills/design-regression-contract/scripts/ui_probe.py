"""Local Chromium evidence for a specific responsive interaction matrix."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from urllib.request import url2pathname

MEASURE = r"""({target, contrasts, beforeShadow}) => {
 const el=document.querySelector(target), width=document.documentElement.clientWidth,
       height=document.documentElement.clientHeight;
 const overflowPx=Math.max(0,document.documentElement.scrollWidth-width);
 if(!el) return {error:'target missing',overflowPx};
 const r=el.getBoundingClientRect(), cs=getComputedStyle(el);
 const rect={left:r.left,top:r.top,width:r.width,height:r.height};
 const identity=n=>n ? (n.id?'#'+n.id:n.localName) : null;
 const probe=(x,y)=>{
   const inViewport=x>=0&&y>=0&&x<width&&y<height;
   const n=inViewport ? document.elementFromPoint(x,y) : null;
   let rail=null;
   if(n&&!el.contains(n)&&!n.contains(el)) for(let p=n;p;p=p.parentElement){
     if(['fixed','sticky'].includes(getComputedStyle(p).position)){rail=identity(p);break;}
   }
   return {x,y,inViewport,top:identity(n),hitsTarget:!!n&&el.contains(n),rail};
 };
 const hits=[.1,.5,.9].flatMap(x=>[.1,.5,.9].map(y=>probe(r.left+x*r.width,r.top+y*r.height)));
 let inView=r.width>0&&r.height>0&&r.left>=-.5&&r.top>=-.5&&r.right<=width+.5&&r.bottom<=height+.5;
 const clips=s=>/^(auto|scroll|hidden|clip)$/.test(s);
 for(let p=el.parentElement;p&&inView;p=p.parentElement){
   const b=p.getBoundingClientRect(), s=getComputedStyle(p),
         x=b.left+p.clientLeft, y=b.top+p.clientTop;
   if(clips(s.overflowX)&&(r.left<x-.5||r.right>x+p.clientWidth+.5)) inView=false;
   if(clips(s.overflowY)&&(r.top<y-.5||r.bottom>y+p.clientHeight+.5)) inView=false;
 }
 const style=cs.outlineStyle, ow=parseFloat(cs.outlineWidth)||0,
       oo=parseFloat(cs.outlineOffset)||0, d=oo+ow/2;
 const edges=Object.fromEntries(Object.entries({
    top:[r.left+r.width/2,r.top-d],right:[r.right+d,r.top+r.height/2],
    bottom:[r.left+r.width/2,r.bottom+d],left:[r.left-d,r.top+r.height/2]
 }).map(([side,[x,y]])=>[side,probe(x,y)]));
 const simpleColor=s=>{const m=s.match(/^rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)$/);
   return m?[+m[1],+m[2],+m[3],m[4]===undefined?1:+m[4]]:null;};
 const lum=c=>c.slice(0,3).reduce((out,v,i)=>{
   v/=255; return out+[.2126,.7152,.0722][i]*(v<=.04045?v/12.92:((v+.055)/1.055)**2.4);
 },0);
 const contrastFor=selector=>{
   const text=document.querySelector(selector);
   if(!text) return {selector,status:'unverified',why:'selector missing'};
   const style=getComputedStyle(text), fg=simpleColor(style.color);
   const fail=why=>({selector,status:'unverified',why});
   if(!fg||fg[3]!==1) return fail('text color not opaque RGB');
   let bg=null;
   for(let n=text;n;n=n.parentElement){
     const s=getComputedStyle(n), c=simpleColor(s.backgroundColor);
     if(s.opacity!=='1'||s.mixBlendMode!=='normal'||s.filter!=='none'||s.backdropFilter!=='none')
       return fail('composited ancestor');
     if(!bg){
       if(!c||s.backgroundImage!=='none') return fail('background not a simple solid');
       if(c[3]===1) bg=c;
       else if(c[3]!==0) return fail('translucent background');
     }
   }
   if(!bg) return fail('no explicit opaque background');
   const ratio=(Math.max(lum(fg),lum(bg))+.05)/(Math.min(lum(fg),lum(bg))+.05);
   const size=parseFloat(style.fontSize), threshold=size>=24||(size>=18.6667&&+style.fontWeight>=700)?3:4.5;
   return {selector,status:ratio>=threshold?'pass':'fail',ratio,threshold,scope:'solid CSS ancestor background; not composite pixel contrast'};
 };
 const outline=style!=='none'&&style!=='hidden'&&ow>0&&cs.outlineColor!=='transparent'&&cs.outlineColor!=='rgba(0, 0, 0, 0)';
 const targetActive=el===document.activeElement;
 return {overflowPx,rect,targetActive,hits,in_view:inView,
   uncovered:r.width>0&&r.height>0&&hits.every(h=>h.inViewport&&h.hitsTarget),
   focus_visible:targetActive&&((outline&&ow>=2)||(cs.boxShadow!=='none'&&cs.boxShadow!==beforeShadow)),
   outline:{
   present:outline,
   width:ow,offset:oo,style,color:cs.outlineColor,edges
 },contrast:contrasts.map(contrastFor)};
}"""


def read_matrix(path):
    data = json.loads(path.read_text(encoding="utf8"))
    root = path.parent.resolve()
    def local_path(name):
        entry=(root/name).resolve()
        if Path(name).is_absolute() or not entry.is_relative_to(root) or not entry.is_file():
            raise ValueError("entry must be a local file under the matrix directory")
        return entry
    entry=local_path(data["entry"]) if "entry" in data else None
    cases = data["cases"]
    if not isinstance(cases, list) or not 1 <= len(cases) <= 32:
        raise ValueError("expected 1–32 cases")
    seen = set()
    for case in cases:
        cid = case["id"]
        if not isinstance(cid, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,47}", cid) or cid in seen:
            raise ValueError("case IDs must be unique and filename-safe")
        seen.add(cid)
        w, h = case["width"], case["height"]
        if any(type(i) is not int or not 120 <= i <= 3840 for i in (w, h)):
            raise ValueError("viewport dimensions must be integers from 120 to 3840")
        tabs = case.get("max_tabs", 12)
        if type(tabs) is not int or not 1 <= tabs <= 40:
            raise ValueError("max_tabs must be 1–40")
        if "file" in case:
            local_path(case["file"])
        elif entry is None:
            raise ValueError("supply a case file or a common entry")
        name=case.get("target",case.get("selector"))
        if not isinstance(name,str) or not name:
            raise ValueError("target or selector must be a nonempty CSS selector")
        font=case.get("font_px")
        if font is not None and (type(font) not in {int,float} or not 8<=font<=64):
            raise ValueError("font_px must be 8–64")
        if case.get("focus", "tab" if "target" in case else "direct") not in {"tab","direct"}:
            raise ValueError("focus must be tab or direct")
        steps = case.get("steps", [])
        if not isinstance(steps, list) or len(steps) > 12 or any(
            not isinstance(s, dict) or len(s) != 1 or next(iter(s)) not in {"click", "press"}
            or not isinstance(next(iter(s.values())), str) for s in steps
        ):
            raise ValueError("steps are a bounded array of click selectors or press keys")
        if not isinstance(case.get("contrast", []), list) or any(
            not isinstance(x, str) for x in case.get("contrast", [])
        ):
            raise ValueError("contrast must be an array of CSS selectors")
    return root, entry, cases


def run(matrix, browser_path, shot_dir):
    from playwright.sync_api import Error, sync_playwright

    root, entry, cases = read_matrix(matrix)
    if shot_dir:
        shot_dir.mkdir()
    rows = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=str(browser_path), headless=True,
                                    args=["--disable-background-networking"])
        try:
            for case in cases:
                case_entry=(root/case["file"]).resolve() if "file" in case else entry
                row = {"id": case["id"], "viewport": [case["width"], case["height"]],
                       "steps": case.get("steps", []), "blocked": []}
                rows.append(row)
                context = browser.new_context(viewport={"width": case["width"], "height": case["height"]},
                                              service_workers="block", accept_downloads=False)
                def local_only(route):
                    u = urlsplit(route.request.url)
                    file_local = u.scheme == "file" and not u.netloc and Path(url2pathname(u.path)).resolve().is_relative_to(root)
                    if file_local or u.scheme in {"about", "data", "blob"}:
                        route.continue_()
                    else:
                        if u.scheme in {"http", "https", "ws", "wss"}:
                            row["blocked"].append(u.scheme + "://" + str(u.hostname or "?"))
                        else:
                            row["blocked"].append(u.scheme + ":")
                        route.abort()
                context.route("**/*", local_only)
                context.route_web_socket("**/*", lambda ws: ws.close())
                try:
                    page = context.new_page()
                    page.set_default_timeout(2000)
                    page.goto(case_entry.as_uri(), wait_until="load")
                    if "font_px" in case:
                        page.evaluate("size=>document.documentElement.style.fontSize=size+'px'",case["font_px"])
                    def check_url():
                        current=urlsplit(page.url)
                        if current.scheme!="file" or current.netloc or not Path(url2pathname(current.path)).resolve().is_relative_to(root):
                            raise ValueError("navigation left the local fixture")
                    check_url()
                    for step in row["steps"]:
                        if "click" in step:
                            page.locator(step["click"]).click()
                        else:
                            page.keyboard.press(step["press"])
                        check_url()
                    target=case.get("target",case.get("selector"))
                    before_shadow=page.evaluate("s=>{const el=document.querySelector(s);return el?getComputedStyle(el).boxShadow:null}",target)
                    row["tabPath"] = []
                    direct=case.get("focus","tab" if "target" in case else "direct")=="direct"
                    if direct:
                        page.locator(target).focus()
                    for _ in range(1 if direct else (case.get("max_tabs", 12)+1)):
                        active = page.evaluate("""selector=>{
                            const a=document.activeElement;
                            return {name:a.id?'#'+a.id:a.localName,
                                    target:a===document.querySelector(selector)};
                        }""", target)
                        row["tabPath"].append(active["name"])
                        if direct or active["target"] or len(row["tabPath"])>case.get("max_tabs",12):
                            break
                        page.keyboard.press("Tab")
                    row.update(page.evaluate(MEASURE, {"target":target, "contrasts":case.get("contrast",[]), "beforeShadow":before_shadow}))
                    if shot_dir:
                        image=shot_dir/(case["id"]+".png")
                        page.screenshot(path=str(image), timeout=4000)
                        row["screenshot"]=image.name
                except (Error, ValueError) as e:
                    row["error"]=str(e).splitlines()[0]
                finally:
                    context.close()
        finally:
            browser.close()
    return {"entry": entry.relative_to(root).as_posix() if entry else None, "cases": rows,
            "limits": ["Chromium geometry and hit-test evidence; not assistive-technology or physical-tap coverage.",
                       "Outline samples detect viewport clipping and hit-testable fixed/sticky rails; other paint occlusion needs screenshots.",
                       "Only run a local fixture you trust to execute. This is not an OS sandbox."]}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("matrix", type=Path)
    p.add_argument("--browser", type=Path, required=True)
    p.add_argument("--out", type=Path, help="fresh JSON receipt path, or stdout if omitted")
    p.add_argument("--screenshots", type=Path, help="fresh directory for PNGs")
    args=p.parse_args()
    if not args.browser.is_file():
        p.error("--browser must point to an already installed Chromium executable; no download is attempted")
    if args.out and args.out.exists():
        p.error("--out must not exist")
    try:
        receipt=run(args.matrix.resolve(),args.browser.resolve(),args.screenshots)
        out=json.dumps(receipt,ensure_ascii=False,indent=2)+"\n"
        if args.out:
            with args.out.open("x",encoding="utf8") as f:
                f.write(out)
        else:
            print(out,end="")
    except (ImportError, OSError, ValueError, KeyError, TypeError) as e:
        p.exit(2,f"Error: {e}\n")
    return 1 if any("error" in row for row in receipt["cases"]) else 0


if __name__=="__main__":
    raise SystemExit(main())
