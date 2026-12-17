
(function(){
const EV=[{"n": "Velká cena Podivína v páce", "p": "Sportovní hala Podivín · 16. 1. 2027", "d": "2027-01-16T09:30:00+01:00", "ch": true}, {"n": "Golemova ruka 2027", "p": "Orea Congress Hotel, Brno · 13. 2. 2027", "d": "2027-02-13T11:30:00+01:00", "ch": true}, {"n": "Visegrad GP", "p": "Bük, Maďarsko · 20. 3. 2027", "d": "2027-03-20T10:00:00+01:00", "ch": false}, {"n": "Mistrovství České republiky", "p": "Kino Dlabačov, Praha 6 · 3. 4. 2027", "d": "2027-04-03T10:00:00+02:00", "ch": true}, {"n": "Břeclavská páka", "p": "12. 6. 2027", "d": "2027-06-12T10:00:00+02:00", "ch": true}];
const MON=['LED','ÚNO','BŘE','DUB','KVĚ','ČVN','ČVC','SRP','ZÁŘ','ŘÍJ','LIS','PRO'];
let sx='m';
const $=id=>document.getElementById(id);
function seg(id,set){document.querySelectorAll('#'+id+' button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#'+id+' button').forEach(x=>x.classList.remove('on'));b.classList.add('on');set(b.dataset.v);calc();}));}
seg('pzSx',v=>sx=v);
function next(){const now=Date.now();return EV.find(e=>new Date(e.d).getTime()>now);}
function calc(){
  const yv=$('pzYr').value,wv=$('pzWt').value,y=+yv,w=+wv,err=$('pzErr');
  if(!yv&&!wv){$('pzRes').hidden=true;err.textContent='';return;}
  if(!y||y<1930||y>2025){err.textContent='Zadejte rok narození, například 2001.';$('pzRes').hidden=true;return;}
  if(!w||w<25||w>250){err.textContent='Zadejte svou váhu v kilogramech.';$('pzRes').hidden=true;return;}
  err.textContent='';
  const ev=next(),season=ev?new Date(ev.d).getFullYear():new Date().getFullYear(),a=season-y;
  let c,c2='',note='';
  if(a<=15){c='U15';c2='nejmladší kategorie';note='Potřebujete písemný souhlas zákonného zástupce.';}
  else if(a<=18){c='U18';c2='junioři';note='Junior může startovat i mezi dospělými, pokud to propozice dovolí.';}
  else if(a>=40&&sx==='m'){c='Masters';c2='nebo muži';note='Masters může startovat i v kategorii mužů.';}
  else{c=sx==='m'?'Muži':'Ženy';c2='senioři';}
  $('pzCat').textContent=c;$('pzCat2').textContent=c2+' · v sezóně '+season+' vám bude '+a;
  $('pzW').textContent=(Math.round(w*10)/10).toLocaleString('cs-CZ')+' kg';
  $('pzNote').textContent=note;
  $('pzRes').hidden=false;
  if(ev){const d=new Date(ev.d);const nx=$('pzNext');nx.hidden=false;nx.innerHTML='';
    const dd=document.createElement('div');dd.className='d';dd.textContent=d.getDate();const sm=document.createElement('small');sm.textContent=MON[d.getMonth()];dd.appendChild(sm);
    const tx=document.createElement('div');const h=document.createElement('h3');h.textContent='Nejbližší soutěž: '+ev.n;
    if(ev.ch){const s=document.createElement('span');s.className='pz-ch';s.textContent='Challenger';h.appendChild(s);}
    const p=document.createElement('p');p.textContent=ev.p;tx.append(h,p);
    const a2=document.createElement('a');a2.className='btn btn-red';a2.href='souteze.html';a2.textContent='Propozice a podrobnosti →';
    nx.append(dd,tx,a2);}
}
$('pzYr').addEventListener('input',calc);$('pzWt').addEventListener('input',calc);calc();
})();
