
(function(){
const EV=[{"n": "Velká cena Podivína v páce", "p": "Sportovní hala Podivín · 16. 1. 2027", "d": "2027-01-16T09:30:00+01:00", "ch": true, "c": [{"k": "s", "sx": "z", "u": 0, "l": "Ženy", "w": ["60", "+60"]}, {"k": "s", "sx": "m", "u": 0, "l": "Muži", "w": ["75", "85", "95", "105", "+105"]}, {"k": "x", "sx": "m", "u": 0, "l": "Masters muži", "w": ["90", "+90"]}, {"k": "j", "sx": "m", "u": 23, "l": "Junioři U23", "w": ["85", "95", "+95"]}, {"k": "j", "sx": "m", "u": 18, "l": "Junioři U18", "w": ["75", "85", "+85"]}, {"k": "j", "sx": "m", "u": 15, "l": "Junioři U15", "w": []}, {"k": "j", "sx": "z", "u": 18, "l": "Juniorky U18", "w": ["60", "+60"]}, {"k": "j", "sx": "z", "u": 15, "l": "Juniorky U15", "w": []}, {"k": "n", "sx": "m", "u": 0, "l": "Nováčci muži", "w": ["85", "+85"]}, {"k": "n", "sx": "z", "u": 0, "l": "Nováčci ženy", "w": []}]}, {"n": "Golemova ruka 2027", "p": "Orea Congress Hotel, Brno · 13. 2. 2027", "d": "2027-02-13T11:30:00+01:00", "ch": true, "c": [{"k": "s", "sx": "z", "u": 0, "l": "Ženy", "w": ["65", "+65"]}, {"k": "s", "sx": "m", "u": 0, "l": "Muži", "w": ["65", "75", "85", "95", "+95"]}, {"k": "x", "sx": "m", "u": 0, "l": "Masters muži", "w": ["100", "+100"]}, {"k": "j", "sx": "m", "u": 23, "l": "Junioři U23", "w": ["65", "75", "85", "95", "+95"]}, {"k": "j", "sx": "m", "u": 18, "l": "Junioři U18", "w": ["75", "85", "+85"]}, {"k": "j", "sx": "m", "u": 15, "l": "Junioři U15", "w": ["65", "+65"]}, {"k": "j", "sx": "z", "u": 23, "l": "Juniorky U23", "w": ["60", "+60"]}, {"k": "j", "sx": "z", "u": 18, "l": "Juniorky U18", "w": ["60", "+60"]}]}, {"n": "Visegrad GP", "p": "Bük, Maďarsko · 20. 3. 2027", "d": "2027-03-20T10:00:00+01:00", "ch": false, "c": []}, {"n": "Mistrovství České republiky", "p": "Kino Dlabačov, Praha 6 · 3. 4. 2027", "d": "2027-04-03T10:00:00+02:00", "ch": true, "c": []}, {"n": "Břeclavská páka", "p": "12. 6. 2027", "d": "2027-06-12T10:00:00+02:00", "ch": true, "c": []}];
const MON=['LED','ÚNO','BŘE','DUB','KVĚ','ČVN','ČVC','SRP','ZÁŘ','ŘÍJ','LIS','PRO'];
let sx='m';
const $=id=>document.getElementById(id);
function seg(id,set){document.querySelectorAll('#'+id+' button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#'+id+' button').forEach(x=>x.classList.remove('on'));b.classList.add('on');set(b.dataset.v);calc();}));}
seg('pzSx',v=>sx=v);
function next(){const now=Date.now();return EV.find(e=>new Date(e.d).getTime()>now);}
function wcls(c,w){if(!c.w.length)return'open';for(const x of c.w){if(x[0]==='+')return x+' kg';if(w<=+x)return x+' kg';}return c.w[c.w.length-1]+' kg';}
function calc(){
  const yv=$('pzYr').value,wv=$('pzWt').value,y=+yv,w=+wv,err=$('pzErr'),res=$('pzRes'),rh=$('pzResH');
  const hide=()=>{res.hidden=true;rh.hidden=true;$('pzNext').hidden=true;$('pzNote').textContent='';};
  if(!yv&&!wv){hide();err.textContent='';return;}
  if(!y||y<1930||y>2025){err.textContent='Zadejte rok narození, například 2001.';hide();return;}
  if(!w||w<25||w>250){err.textContent='Zadejte svou váhu v kilogramech.';hide();return;}
  err.textContent='';
  const ev=next(),season=ev?new Date(ev.d).getFullYear():new Date().getFullYear(),a=season-y,nov=$('pzNov').checked;
  const ju=a<=15?15:a<=18?18:a<=23?23:0;   // jen jedna juniorská kategorie
  let out=[],note='';
  const C=(ev&&ev.c)||[];
  if(C.length){
    for(const c of C){if(c.sx!==sx)continue;
      if((c.k==='j'&&c.u===ju)||(c.k==='s'&&a>=16)||(c.k==='x'&&a>=40)||(c.k==='n'&&nov&&a>=16))out.push([c.l,wcls(c,w),'jsxn'.indexOf(c.k)]);}
    out.sort((p,q)=>p[2]-q[2]);
    rh.textContent='Na soutěži '+ev.n+' můžete startovat v '+(out.length===1?'kategorii':'kategoriích')+':';
    if(!out.length)note='Pro váš věk tato soutěž kategorii nemá. Podívejte se na další soutěže v kalendáři.';
    if(nov&&a>=16&&!C.some(c=>c.k==='n'&&c.sx===sx))note='Tato soutěž nemá kategorii Nováčci – můžete startovat v kategoriích výše.';
  }else{
    const lab=ju?(sx==='m'?'Junioři U':'Juniorky U')+ju:(a>=40&&sx==='m'?'Masters':(sx==='m'?'Muži':'Ženy'));
    out.push([lab,'podle propozic']);if(a>=16&&ju)out.push([sx==='m'?'Muži':'Ženy','podle propozic']);
    rh.textContent='Věkové kategorie (váhy uvádějí propozice soutěže):';
  }
  if(a<=15)note='Potřebujete písemný souhlas zákonného zástupce.';
  res.innerHTML='';
  for(const [l,wc] of out){const d=document.createElement('div');const s=document.createElement('span');s.textContent=l;const b=document.createElement('b');b.textContent=wc;d.append(s,b);res.appendChild(d);}
  const sm=document.createElement('small');sm.style.gridColumn='1/-1';sm.textContent='V sezóně '+season+' vám bude '+a+' let · vaše váha '+(Math.round(w*10)/10).toLocaleString('cs-CZ')+' kg';
  res.appendChild(sm);
  rh.hidden=false;res.hidden=false;
  $('pzNote').textContent=note;
  if(ev){const d=new Date(ev.d);const nx=$('pzNext');nx.hidden=false;nx.innerHTML='';
    const dd=document.createElement('div');dd.className='d';dd.textContent=d.getDate();const sm=document.createElement('small');sm.textContent=MON[d.getMonth()];dd.appendChild(sm);
    const tx=document.createElement('div');const h=document.createElement('h3');h.textContent='Nejbližší soutěž: '+ev.n;
    if(ev.ch){const s=document.createElement('span');s.className='pz-ch';s.textContent='Challenger';h.appendChild(s);}
    const p=document.createElement('p');p.textContent=ev.p;tx.append(h,p);
    const a2=document.createElement('a');a2.className='btn btn-red';a2.href='souteze.html';a2.textContent='Propozice a podrobnosti →';
    nx.append(dd,tx,a2);}
}
$('pzYr').addEventListener('input',calc);$('pzWt').addEventListener('input',calc);$('pzNov').addEventListener('change',calc);calc();
})();
