# Vyhledávání na celém webu (hledat.html) – přání ČAWA 20. 12. 2026 (inspirace latarm.lv).
# Spouští se z build_site.py (sdílený namespace): vytvoří stránku; index (assets/hledani.json) staví _hl_index()
# na konci features.py z hotových stránek v site/ – stránky, články, výsledky, kluby, závodníci (zavodnici.html#slug), dokumenty.
# Bez databáze a bez služeb třetích stran; JS v assets/hledat.js (CSP: jen vlastní skripty). Stránka noindex, mimo sitemap.
import json as _hl_json

_HL_CSS = '''<style>
.hl-form{display:flex;gap:10px;max-width:760px}
.hl-form input{flex:1;min-width:0;font:inherit;font-size:18px;padding:14px 16px;border:2px solid var(--line);border-radius:12px;background:#fff;color:var(--ink)}
.hl-form input:focus{outline:none;border-color:var(--blue)}
.hl-info{color:var(--muted);margin:14px 0 6px;min-height:1.4em}
.hl-res{display:grid;gap:12px;max-width:760px}
.hl-res a{display:block;padding:16px 18px;border:1px solid var(--line);border-radius:14px;background:#fff;color:var(--ink);transition:border-color .2s}
.hl-res a:hover,.hl-res a:focus-visible{border-color:var(--blue)}
.hl-res .k{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--blue);background:var(--blue-lt);padding:3px 8px;border-radius:6px;margin-bottom:6px}
.hl-res b{display:block;font-size:17px;line-height:1.3}
.hl-res small{display:block;color:var(--muted);font-size:14px;margin-top:4px;overflow-wrap:anywhere}
.hl-res mark{background:#fde9a8;color:inherit;border-radius:3px;padding:0 1px}
</style>'''

page('hledat.html', 'Hledat na webu', None,
     page_head('Hledat na webu', 'Soutěže, výsledky, závodníci, kluby, články i dokumenty ke stažení.', [(None, 'Hledat')]) +
     _HL_CSS +
     wrap_section('<form class="hl-form" action="hledat.html" method="get" role="search">'
                  '<input type="search" id="hlQ" name="q" placeholder="Např. Podivín, Vaculovič, soutěžní řád…" aria-label="Hledaný výraz" autocomplete="off">'
                  '<button class="btn btn-red" type="submit">Hledat</button></form>'
                  '<p class="hl-info" id="hlInfo" aria-live="polite"></p><div class="hl-res" id="hlRes"></div>', 'on-white') +
     '<script src="assets/hledat.js"></script>',
     desc='Vyhledávání na webu České asociace armwrestlingu.')
_t = open(f'{OUT}/hledat.html', encoding='utf-8').read()
open(f'{OUT}/hledat.html', 'w', encoding='utf-8').write(_t.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1))

open(f'{OUT}/assets/hledat.js', 'w', encoding='utf-8').write(r'''(()=>{
const $=id=>document.getElementById(id),q=$('hlQ'),info=$('hlInfo'),res=$('hlRes');
const fold=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
let IX=null;
fetch('assets/hledani.json').then(r=>r.json()).then(d=>{IX=d.map(e=>({t:e[0],u:e[1],k:e[2],x:e[3]||'',ft:fold(e[0]),fx:fold(e[3]||'')}));run();})
  .catch(()=>{info.textContent='Vyhledávání se nepodařilo načíst. Zkuste stránku obnovit.';});
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function hi(s,terms){let o=esc(s);for(const t of terms){if(t.length<2)continue;const f=fold(o);let out='',i=0,p;while((p=f.indexOf(t,i))>-1){out+=o.slice(i,p)+'<mark>'+o.slice(p,p+t.length)+'</mark>';i=p+t.length;}o=out+o.slice(i);}return o;}
function snip(e,terms){if(!e.x)return'';const p=Math.max(0,...terms.map(t=>e.fx.indexOf(t)).filter(i=>i>-1).slice(0,1),0);let a=Math.max(0,p-70);if(a){const sp=e.x.indexOf(' ',a);if(sp>-1&&sp<p)a=sp+1;}let z=Math.min(e.x.length,a+200);if(z<e.x.length){const sp=e.x.lastIndexOf(' ',z);if(sp>p)z=sp;}return(a?'…':'')+e.x.slice(a,z)+(z<e.x.length?'…':'');}
function run(){
  const v=q.value.trim(),terms=fold(v).split(/\s+/).filter(Boolean);
  const url=v?'?q='+encodeURIComponent(v):location.pathname;history.replaceState(null,'',url);
  res.innerHTML='';
  if(!terms.length){info.textContent='Napište, co hledáte – stačí část slova.';return;}
  if(!IX){info.textContent='Načítám…';return;}
  const hits=[];
  for(const e of IX){let s=0,ok=true;for(const t of terms){const a=e.ft.indexOf(t),b=e.fx.indexOf(t);if(a<0&&b<0){ok=false;break;}s+=a>-1?(a===0||e.ft[a-1]===' '?12:8):2;}
    if(ok)hits.push([s+(e.k==='Stránka'?1:0),e]);}
  hits.sort((x,y)=>y[0]-x[0]);
  info.textContent=hits.length?('Nalezeno: '+hits.length+(hits.length>40?' (zobrazeno 40 nejlepších)':'')):'Nic jsme nenašli. Zkuste jiné nebo kratší slovo.';
  for(const [,e] of hits.slice(0,40)){const a=document.createElement('a');a.href=e.u;
    a.innerHTML='<span class="k">'+esc(e.k)+'</span><b>'+hi(e.t,terms)+'</b>'+(e.x?'<small>'+hi(snip(e,terms),terms)+'</small>':'');res.appendChild(a);}
}
const p=new URLSearchParams(location.search).get('q');if(p)q.value=p;
let tm;q.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(run,120);});
document.querySelector('.hl-form').addEventListener('submit',ev=>{ev.preventDefault();run();});
q.focus();run();
})();''')

def _hl_index():
    """Index pro vyhledávání z hotových stránek v site/ (spouští se na konci features.py)."""
    skip = {'404.html', 'dekujeme-odber.html', 'typografie.html', 'hledat.html'}
    kind = lambda fn: ('Článek' if fn.startswith('clanek-') else 'Výsledky' if fn.startswith('vysledky-') else
                       'Klub' if fn.startswith('klub-') else 'English' if fn == 'golems-hand.html' else 'Stránka')
    out, docs = [], {}
    for fn in sorted(os.listdir(OUT)):
        if not fn.endswith('.html') or fn in skip: continue
        h = open(f'{OUT}/{fn}', encoding='utf-8').read()
        t = re.search(r'<title>(.*?)</title>', h, re.S)
        t = html.unescape(re.sub(r'\s*–\s*ČAWA\s*$', '', t.group(1).strip())) if t else fn
        m = re.search(r'<main[^>]*>(.*)</main>', h, re.S); body = m.group(1) if m else h
        body = re.sub(r'<(script|style|svg|form|nav)\b.*?</\1>', ' ', body, flags=re.S)
        body = re.sub(r'<div class="crumbs">.*?</div>', ' ', body, flags=re.S)
        x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', body))).strip()
        out.append([t, fn, kind(fn), x[:6000]])
        for href, txt in re.findall(r'<a [^>]*?href="(dokumenty/[^"]+)"[^>]*>(.*?)</a>', h, re.S):
            txt = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', txt))).strip()
            if txt.startswith('Výsledky'): txt = f'{t}: {txt}'
            if len(txt) > len(docs.get(href, '')): docs[href] = txt
    for href, txt in sorted(docs.items()):
        out.append([txt or href.split('/')[-1], href, 'Dokument', href.split('/')[-1]])
    a = open(f'{OUT}/assets/athletes.js', encoding='utf-8').read()
    m = re.search(r'window\.AT=(\[.*?\]);', a, re.S)
    for e in (_hl_json.loads(m.group(1)) if m else []):
        clubs = ', '.join(c[0] for c in e.get('c', []))
        out.append([e['n'], f"zavodnici.html#{e['s']}", 'Závodník', clubs])
    open(f'{OUT}/assets/hledani.json', 'w', encoding='utf-8').write(_hl_json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    return len(out)
