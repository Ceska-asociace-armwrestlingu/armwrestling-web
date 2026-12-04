import re,os,glob,collections,html as H
files=sorted(glob.glob('site/*.html'))
ids={f:set(re.findall(r'\sid="([^"]+)"',open(f,encoding='utf-8').read())) for f in files}
issues=collections.defaultdict(list); ext=collections.Counter(); extsrc=collections.defaultdict(set)
for f in files:
    s=open(f,encoding='utf-8').read(); fn=os.path.basename(f)
    for h in re.findall(r'href="([^"]*)"',s):
        h=H.unescape(h)
        if h in ('','#'): 
            if h=='' : issues['prázdný href'].append(fn)
            continue
        if h.startswith(('mailto:','tel:')): continue
        if h.startswith('http'): ext[h]+=1; extsrc[h].add(fn); continue
        path,_,anc=h.partition('#')
        tgt='site/'+path if path else f
        if path and not os.path.exists(tgt): issues['chybí soubor'].append((fn,h)); continue
        if anc and tgt!='site/zavodnici.html' and anc not in ids.get(tgt,set()): issues['chybí kotva'].append((fn,h))
    for src in re.findall(r'src="([^"]+)"',s):
        if not src.startswith(('http','data:')) and not os.path.exists('site/'+src): issues['chybí obrázek/skript'].append((fn,src))
    dup=[k for k,v in collections.Counter(re.findall(r'\sid="([^"]+)"',s)).items() if v>1]
    if dup: issues['duplicitní id'].append((fn,dup))
    for bad in ['{{','undefined','NaN','None<','>None','[&hellip;]','&amp;#']:
        if bad in re.sub(r'<script.*?</script>','',s,flags=re.S): issues['podezřelý text '+bad].append(fn)
    for img in re.findall(r'<img[^>]*>',s):
        if 'alt=' not in img: issues['obrázek bez alt'].append(fn)
    t=re.search(r'<title>(.*?)</title>',s).group(1)
    issues['_titles'].append(t)
    if 'href="http://' in s: issues['http bez s'].append(fn)
dupt=[t for t,c in collections.Counter(issues.pop('_titles')).items() if c>1]
print('stránek:',len(files)); print('duplicitní titulky:',dupt)
for k,v in issues.items(): print('##',k,len(v),v[:8])
print('\nexterní odkazy:',len(ext))
import json; json.dump({u:sorted(extsrc[u]) for u in ext},open('ext.json','w'),ensure_ascii=False,indent=0)
for u,c in ext.most_common(): print(c,u[:140])
