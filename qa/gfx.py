import glob,json,os,subprocess,time,atexit
# web se testuje přes místní server (jako na Netlify), ne přes file:// – 404.html používá <base href="/">
_srv=subprocess.Popen(['python3','-m','http.server','8799','-d','site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); atexit.register(_srv.terminate); time.sleep(1)
URL=lambda f:'http://localhost:8799/'+os.path.basename(f)
from playwright.sync_api import sync_playwright
files=sorted(glob.glob('site/*.html'))
JS='''()=>{
 const out=[];const W=document.documentElement.clientWidth;
 if(document.documentElement.scrollWidth>W) out.push('vodorovné přetečení stránky '+document.documentElement.scrollWidth);
 document.querySelectorAll('h1,h2,h3,h4,.t,b,strong,td,th,a.btn,.chip-d,.pill,.lic,span.reg').forEach(e=>{
   if(e.closest('.tbl-scroll,.fee-wrap,.tbl-wrap,.hero-mark')) return;
   const r=e.getBoundingClientRect(); if(!r.width) return;
   if(e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='visible') out.push('oříznutý text: '+e.tagName+' '+e.textContent.trim().slice(0,40));
   if(r.right>W+1) out.push('mimo obrazovku: '+e.tagName+'.'+e.className+' '+e.textContent.trim().slice(0,40));
 });
 document.querySelectorAll('header *, .page-head *, main *, section *, footer *').forEach(e=>{
   if(e.closest('.tbl-scroll,.fee-wrap,.tbl-wrap,.hero-mark,.wedges,nav>ul,.sub')) return;
   const r=e.getBoundingClientRect(); if(r.width<=0||r.height<=0) return;
   if(r.right>W+1||r.left<-1){ let p=e.parentElement,clip=false; while(p&&p!==document.body){const o=getComputedStyle(p).overflowX; if(o!=='visible'){clip=true;break;} p=p.parentElement;} if(!clip) out.push('přesah šířky: '+e.tagName+'.'+String(e.className).slice(0,30)+' '+Math.round(r.right)); }
 });
 document.querySelectorAll('img').forEach(i=>{ if(i.src.startsWith(location.origin)&&i.complete&&i.naturalWidth===0) out.push('nenačtený obrázek '+i.getAttribute('src')); });
 document.querySelectorAll('section,.wrap').forEach(s=>{ if(s.offsetHeight>0 && !s.textContent.trim() && !s.querySelector('img,svg')) out.push('prázdný blok '+s.className); });
 return out;}'''
res={}
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in ((1360,900),(1024,768),(768,1024),(440,956),(402,874),(390,844),(360,780)):  # 402/440 = iPhone 17 Pro / Pro Max
        ctx=br.new_context(viewport={'width':w,'height':h})
        for f in files:
            pg=ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e,errs=errs:errs.append('JS: '+str(e)[:80]))
            pg.on('console',lambda m,errs=errs:errs.append('console: '+m.text[:80]) if m.type=='error' and 'net::' not in m.text and 'Failed to load resource' not in m.text else None)
            pg.goto(URL(f)); pg.wait_for_timeout(120)
            iss=errs+pg.evaluate(JS)
            if iss: res.setdefault(f.split('/')[-1],{})[w]=sorted(set(iss))[:6]
            pg.close()
        ctx.close()
print(json.dumps(res,ensure_ascii=False,indent=1)[:6000])

# --- funkční kontroly: generované skripty nesmí být prázdné a interaktivní části se musí naplnit ---
import sys
problems=[]
for f in glob.glob('site/assets/*.js'):
    if os.path.getsize(f) < 200: problems.append('prázdný nebo podezřele malý soubor: '+f)
CHECKS=[('vysledky.html','#resList li'),('vysledky.html','#podium *'),('zavodnici.html','.at-top'),('index.html','#nextEv *')]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=br.new_page(viewport={'width':1360,'height':900})
    for fn,sel in CHECKS:
        pg.goto(URL(fn)); pg.wait_for_timeout(400)
        if pg.locator(sel).count()==0: problems.append(f'nenaplněno: {fn} {sel}')
    br.close()
print('FUNKČNÍ KONTROLY:', 'OK' if not problems else problems)
if problems: sys.exit(1)
