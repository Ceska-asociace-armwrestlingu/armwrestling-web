import re, json
comps=[]; cur=None
GROUP={'NOVICE':'Nováčci','SENIOR':'Senioři','MASTER':'Masters'}
def tc(s):
    return ' '.join(w[0]+w[1:].lower() if w.isupper() and len(w)>1 else w for w in s.split())
def label(cat):
    t=cat.replace('OPEN CLASS','OPEN').split()
    nov = t[0]=='NOVICE' and t[1].startswith('JUNIOR')
    if nov: t=t[1:]
    g=t[0]; sex=t[1]; hand=t[2]; w=' '.join(t[3:])
    women = sex=='WOMEN'
    if g.startswith('JUNIOR'):
        u='U'+g[6:]; grp=('Juniorky ' if women else 'Junioři ')+u
        if nov: grp='Nováčci junioři '+u
    elif g=='SENIOR': grp='Ženy' if women else 'Muži'
    elif g=='MASTER': grp='Masters ženy' if women else 'Masters'
    elif g=='NOVICE': grp='Nováčci ženy' if women else 'Nováčci'
    order={'Muži':0,'Ženy':1}.get(grp, 2 if grp.startswith('Junio') else 3 if grp.startswith('Masters') else 4)
    w=w.replace('KG','kg').replace('OPEN','open')
    return grp, ('levá' if hand=='LEFT' else 'pravá'), w, order
for line in open('results_data.txt',encoding='utf-8'):
    line=line.strip()
    if not line: continue
    if line.startswith('## '):
        i,n,d,u=line[3:].split('|'); cur={'id':i,'n':n,'d':d,'u':u,'cats':[],'teams':[],'sup':[],'pdf':[]}; comps.append(cur); continue
    if line.startswith('TEAMS:'):
        tt=[x.strip() for x in line[6:].split(';')]; cur['teams']=[x.split('|') if '|' in x else [f'{i+1}.',x] for i,x in enumerate(tt)]; continue
    if line.startswith('SUPER:'):
        cur['sup']=[x.strip() for x in line[6:].split(';')]; continue
    if line.startswith('PDF:'):
        a,b=line[4:].split('|'); cur['pdf'].append([a.strip(),b.strip()]); continue
    cat,rest=line.split(':',1)
    rows=[]
    for m in re.finditer(r'(\d+)\.\s+([^;(]+?)\s*\(([^)]*)\)',rest):
        club=m.group(3).strip()
        if club.lower() in ('individual','jednotlivec','indiv.'): club=''
        rows.append([tc(m.group(2).strip()),club])
    g,h,w,o=label(cat.strip())
    cur['cats'].append({'g':g,'h':h,'w':w,'o':o,'r':rows})
for c in comps:
    c['cats'].sort(key=lambda x:(x['o'],x['g'],x['h']!='levá'))
json.dump(comps,open('results.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
for c in comps: print(c['id'],len(c['cats']),sum(len(x['r']) for x in c['cats']),len(c['teams']))
