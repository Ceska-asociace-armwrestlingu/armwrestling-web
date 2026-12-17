# Kontrola rozložení všech stránek: velké prázdné mezery, oříznutý obsah, text, který trčí z rámečku.
# Spouštět po každé změně spolu s ostatními kontrolami (přání ČAWA 17. 12. 2026).
# Povolené výjimky: dekorace v hlavičkách stránek (.page-head, .hero), .join-box, karta hlavní novinky, posuvné tabulky (.tbl-scroll).
from playwright.sync_api import sync_playwright
import subprocess, time, os, sys
PORT = 8811
srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '-d', 'site'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
pages = sorted(f for f in os.listdir('site') if f.endswith('.html') and f != 'typografie.html')
GAPS = r"""(lim)=>{
 const vis=e=>{const s=getComputedStyle(e);return s.display!=='none'&&s.visibility!=='hidden'&&+s.opacity>0};
 const boxes=[];
 const w=document.createTreeWalker(document.querySelector('main')||document.body,NodeFilter.SHOW_ELEMENT|NodeFilter.SHOW_TEXT);
 let n;while(n=w.nextNode()){
  if(n.nodeType===3){if(!n.textContent.trim())continue;const p=n.parentElement;if(!p||!vis(p))continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(b.height)boxes.push([b.top+scrollY,b.bottom+scrollY]);}
  else{const t=n.tagName;if(['IMG','IFRAME','svg','BUTTON','INPUT','CANVAS','VIDEO','SELECT','TEXTAREA'].includes(t)||n.classList.contains('leaflet-container')){if(!vis(n))continue;const b=n.getBoundingClientRect();if(b.height>2)boxes.push([b.top+scrollY,b.bottom+scrollY]);}
   else{const s=getComputedStyle(n);if(s.backgroundImage!=='none'&&n.getBoundingClientRect().height>20&&vis(n)){const b=n.getBoundingClientRect();boxes.push([b.top+scrollY,b.top+scrollY+20]);}
    const pbg=(()=>{let q=n.parentElement;while(q){const c=getComputedStyle(q).backgroundColor;if(c!=='rgba(0, 0, 0, 0)')return c;q=q.parentElement}return 'rgb(255, 255, 255)'})();
    if((s.borderTopWidth!=='0px'&&s.borderTopStyle!=='none')||(s.backgroundColor!=='rgba(0, 0, 0, 0)'&&s.backgroundColor!==pbg)){/* section edges */const b=n.getBoundingClientRect();if(b.height>0&&vis(n)){boxes.push([b.top+scrollY,b.top+scrollY+1]);boxes.push([b.bottom+scrollY-1,b.bottom+scrollY]);}}}}
 }
 const f=document.querySelector('footer');const end=f?f.getBoundingClientRect().top+scrollY:document.body.scrollHeight;boxes.push([end,end+1]);
 boxes.sort((a,b)=>a[0]-b[0]);const gaps=[];let cur=boxes.length?boxes[0][1]:0;
 for(const [t,b] of boxes){if(t-cur>lim)gaps.push([Math.round(cur),Math.round(t-cur)]);cur=Math.max(cur,b);}
 return gaps;}"""
CLIP = r"""()=>{const out=[];for(const e of document.querySelectorAll('main *, header *')){if(e.matches('.page-head, .hero, .join-box, a.post.feat, .tbl-scroll'))continue;const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')continue;
 const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;
 const clipX=['hidden','clip','auto','scroll'].includes(s.overflowX), clipY=['hidden','clip'].includes(s.overflowY);
 if(['auto','scroll'].includes(s.overflowX)&&e.scrollWidth>e.clientWidth+2&&!e.closest('.tbl-wrap,.res-table,table')&&e.tagName!=='TABLE'){ if(!['DIV','SECTION'].includes(e.tagName)||1) out.push('scrollX '+e.tagName+'.'+e.className.toString().slice(0,40)+' '+e.scrollWidth+'/'+e.clientWidth);}
 else if(s.overflowX==='hidden'&&e.scrollWidth>e.clientWidth+2&&s.textOverflow!=='ellipsis'&&e.textContent.trim()&&e.children.length<3) out.push('ořez X '+e.tagName+'.'+e.className.toString().slice(0,40)+' "'+e.textContent.trim().slice(0,40)+'"');
 if(clipY&&e.scrollHeight>e.clientHeight+3&&e.textContent.trim()&&!e.matches('.lightbox, .lightbox *')&&s.webkitLineClamp==='none') out.push('ořez Y '+e.tagName+'.'+e.className.toString().slice(0,40)+' '+e.scrollHeight+'/'+e.clientHeight+' "'+e.textContent.trim().slice(0,40)+'"');
 // text overflowing its box without clipping
 if(e.children.length===0&&e.textContent.trim()&&s.overflowX==='visible'&&e.scrollWidth>e.clientWidth+3&&e.clientWidth>0&&s.display!=='inline') out.push('trčí '+e.tagName+'.'+e.className.toString().slice(0,40)+' "'+e.textContent.trim().slice(0,40)+'" '+e.scrollWidth+'/'+e.clientWidth);
 }return [...new Set(out)].slice(0,12)}"""
problems = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        for W, lim in ((1360, 180), (1024, 180), (768, 170), (390, 150), (360, 150)):
            pg = b.new_page(viewport={'width': W, 'height': 900})
            for f in pages:
                pg.goto(f'http://localhost:{PORT}/{f}'); pg.wait_for_timeout(150)
                pg.evaluate('(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,25))}scrollTo(0,0)})()'); pg.wait_for_timeout(300)
                for gap in pg.evaluate(GAPS, lim): problems.append(f'{W}px {f}: prázdná mezera {gap[1]} px (y={gap[0]})')
                for c in pg.evaluate(CLIP): problems.append(f'{W}px {f}: {c}')
            pg.close()
        b.close()
finally:
    srv.terminate()
for x in problems: print(x)
print('ROZLOŽENÍ:', 'OK' if not problems else f'{len(problems)} problémů')
sys.exit(1 if problems else 0)
