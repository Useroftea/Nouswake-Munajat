'use strict';
const D=window.MUNAJAT,I=window.ICONS,$=s=>document.querySelector(s),view=$('#view'),tabs=$('#tabs'),root=document.documentElement;
const byId=new Map(D.duas.map(d=>[d.id,d])),cat=Object.fromEntries(D.cats.map(c=>[c[0],c])),grp=Object.fromEntries(D.groups.map(g=>[g[0],g]));
const N=window.Native||null;                                   // the Android side, absent in a browser
const ic=(n,c='')=>`<svg class="i ${c}" viewBox="0 0 24 24" aria-hidden="true">${I[n]||''}</svg>`;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---------- saved choices ---------- */
const base={theme:'red',gran:false,en:false,say:'ta',sz:1,favs:[],met:false,upd:{day:0,v:'',later:0}};
let S={...base};
try{Object.assign(S,JSON.parse(localStorage.getItem('munajat')||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem('munajat',JSON.stringify(S))}catch(e){}};
const en=t=>S.en&&!S.gran&&t?`<span class="en">${t}</span>`:'';
const BG={red:'#fdf3f3',dawn:'#edf3fc',garden:'#f1f7ec',night:'#121738'};
function look(){
  root.dataset.theme=S.theme;root.classList.toggle('gran',S.gran);root.style.setProperty('--sz',S.sz);root.style.setProperty('--tz',S.sz>1?1+(S.sz-1)*(S.gran?.35:.5):S.sz);
  if(N)N.bars(BG[S.theme],S.theme=='night');
}
const GRADE={
 quran:['குர்ஆன்','Qur’an','அல்லாஹ்வின் வேதத்திலிருந்து அப்படியே எடுக்கப்பட்டது.','Taken word for word from the Book of Allah.'],
 sahih:['ஸஹீஹ்','Sahih','ஆதாரப்பூர்வமானது. ஹதீஸ் அறிஞர்கள் இதை உறுதியானது என்று ஏற்றுக்கொண்டுள்ளனர்.','Authentic. Hadith scholars accept it as sound.'],
 hasan:['ஹஸன்','Hasan','நல்ல தரமானது; ஏற்றுக்கொள்ளத்தக்கது.','Good and acceptable, one step below sahih.'],
 differ:['கருத்து வேறுபாடு','Scholars differ','சில அறிஞர்கள் இதை ஆதாரப்பூர்வமானது என்றும், சிலர் பலவீனமானது என்றும் கூறுகின்றனர்.','Some scholars grade it authentic and others grade it weak.'],
 weak:['ளஈஃப்','Weak','பலவீனமானது. நபி (ஸல்) சொன்னதாக உறுதியாகக் கூற முடியாது.','Weak. We cannot say with confidence that the Prophet ﷺ said it.'],
 athar:['முன்னோர் கூற்று','Early saying','இது நபிமொழி அல்ல; ஒரு நபித்தோழர் அல்லது இமாமின் சொந்த வார்த்தைகள். நூல் குறிப்பிடப்பட்டுள்ளது.','Not a hadith. These are the words of a Companion or an Imam, with the book named.']};
const badge=g=>`<span class="badge b-${g}">${GRADE[g][0]}${S.en&&!S.gran?' · '+GRADE[g][1]:''}</span>`;
const SCHOLAR={'Al-Albani':'அல்பானீ','Zubair Ali Zai':'ஸுபைர் அலீ ஸயீ','Shu‘ayb al-Arna’ut':'ஷுஐப் அல்அர்னாஊத்','Bashshar Awwad':'பஷ்ஷார் அவ்வாத்','Al-Hakim':'ஹாகிம்'};
function gradeTa(v){
  const chain=/isnaad|chain/i.test(v)?'தொடர்: ':'';
  if(/his own words/i.test(v))return'ஸஹீஹ் (அவருடைய சொந்தக் கூற்று)';
  if(/Munkar/i.test(v))return'முன்கர் (மிகப் பலவீனமானது)';
  if(/Daif/i.test(v))return chain+'ளஈஃப் (பலவீனமானது)';
  if(/Hasan Sahih/i.test(v))return chain+'ஹஸன் ஸஹீஹ்';
  if(/Sahih/i.test(v))return chain+'ஸஹீஹ்';
  return chain+'ஹஸன்';
}

/* ---------- the striped arch ---------- */
function period(){const h=new Date().getHours();return h>=4&&h<11?'am':h>=11&&h<15?'noon':h>=15&&h<19?'pm':'night'}
const SKY={am:['#ffd9b0','#fff1dc'],noon:['#bfe3f7','#eef8fd'],pm:['#f7a27c','#fde0c2'],night:['#1b2358','#3d4a98']};
function arch(p,still){
  const cx=200,cy=205,r=128,R=168,n=17,a0=-22,a1=202,st=[];
  const pt=(rad,a)=>[cx+rad*Math.cos(a*Math.PI/180),cy-rad*Math.sin(a*Math.PI/180)].map(v=>v.toFixed(1)).join(' ');
  for(let i=0;i<n;i++){const a=a0+(a1-a0)*i/n,b=a0+(a1-a0)*(i+1)/n,k=Math.min(i,n-1-i);
    st.push(`<path class="${still?'':'stone'}" style="animation-delay:${k*55}ms" fill="var(--s${i%2?2:1})" d="M${pt(r,a)}A${r} ${r} 0 0 0 ${pt(r,b)}L${pt(R,b)}A${R} ${R} 0 0 1 ${pt(R,a)}Z"/>`)}
  const L=cx+r*Math.cos(a1*Math.PI/180),RR=cx+r*Math.cos(a0*Math.PI/180),y0=cy-r*Math.sin(a0*Math.PI/180);
  let col='';for(let i=0;i<4;i++){const y=y0+8+i*17;for(const x of[L-46,RR])col+=`<rect class="${still?'':'stone'}" style="animation-delay:0ms" x="${x}" y="${y}" width="46" height="17" fill="var(--s${i%2?2:1})"/>`}
  const night=p=='night',stars=night?[[120,130],[165,112],[262,118],[285,165],[232,140],[140,178],[205,98]].map(([x,y],i)=>`<circle class="star" style="animation-delay:${i*400}ms" cx="${x}" cy="${y}" r="${1.6+i%3*.5}" fill="#fff"/>`).join(''):'';
  const orb=night?`<path class="sun" d="M212 108a26 26 0 1 0 22 40 21 21 0 0 1-22-40z" fill="#ffe9b0"/>`:`<circle class="sun" cx="200" cy="${p=='noon'?118:p=='am'?128:134}" r="22" fill="${p=='pm'?'#fff3d6':'#ffb648'}"/>`;
  return `<svg class="arch" viewBox="0 28 400 302" aria-hidden="true"><defs><linearGradient id="sk" x2="0" y2="1"><stop stop-color="${SKY[p][0]}"/><stop offset="1" stop-color="${SKY[p][1]}"/></linearGradient></defs>
   <path fill="url(#sk)" d="M${pt(r+1,a0)}A${r+1} ${r+1} 0 1 0 ${pt(r+1,a1)}V330H${RR}Z"/>${stars}${orb}${col}${st.join('')}</svg>`;
}
const NOW={am:[['morning','sayyid','fatima','afiyah','juwayriya','ilm'],'இந்தக் காலையில்','For this morning'],noon:[['sulayman','musa_good','shukr','both_worlds','deen','hudatuqa'],'இந்த நண்பகலில்','For this midday'],
 pm:[['evening','evening_age','yadurr','kalimat'],'இந்த மாலையில்','For this evening'],night:[['sleep','kursi','sleep_aslamt','burden'],'இந்த இரவில்','For tonight']};
function nowList(){const[x]=NOW[period()],k=Math.floor(Date.now()/864e5)%x.length;return[...x.slice(k),...x.slice(0,k)]}
const inkOn=p=>p=='night'?'#fff':'#3b0b14';
/* The first words of a dua, as many as the arch can hold. Never stops after a word that leaves the meaning hanging, and never splits "la ilaha illa huwa". */
const bare=t=>t.replace(/[\u064b-\u0652\u0670]/g,''),HANG=/^(لا|الا|إلا|ان|أن|إن|في|على|من|الذي|لما|ما|لي|لك|بك|و)$/;
function opening(t){
  const w=t.replace(/[،.]/g,'').split(/\s+/),b=w.map(bare),k=b.findIndex((x,i)=>x=='لا'&&b[i+1]=='إله'&&b[i+2]=='إلا');
  let n=k>=0&&k<3?k+4:Math.min(4,w.length);
  if(!(k>=0&&k<3)){while(n>2&&b.slice(0,n).join(' ').length>18)n--;while(n>1&&HANG.test(b[n-1]))n--}
  return w.slice(0,n).join(' ');
}
function hero(){
  const p=period(),d=byId.get(nowList()[0]);
  return `<button class="hero press" data-go="now">${arch(p)}<div class="in" style="color:${inkOn(p)}"><small>${NOW[p][1]}</small><b>${opening(d.ar)}</b><span>${d.tt}</span></div></button>`;
}

/* ---------- moving between screens ---------- */
let stack=[{k:'home'}];
const cur=()=>stack[stack.length-1];
function keep(){const s=view.querySelector('.scr');if(s)cur().y=s.scrollTop}
function show(dir,from){
  stopVoice();
  const paint=()=>{
    const v=cur();view.innerHTML='';SCREENS[v.k](v);
    const s=view.querySelector('.scr');if(s&&v.y)s.scrollTop=v.y;
    const t=v.k=='read'||v.k=='hello';tabs.classList.toggle('off',t);
    paintTabs();
    if(from){from.style.viewTransitionName='';const h=view.querySelector('[data-hero]');if(h)h.style.viewTransitionName='hero'}
    if(v.k!='set')said='';
    if(N)N.awake(v.k=='read');
  };
  if(!document.startViewTransition||calm){paint();const f=view.firstElementChild;if(f&&!calm)f.classList.add(dir=='back'?'eb':dir=='fade'?'en0':'ef');return}
  root.classList.remove('back','fade');if(dir)root.classList.add(dir);
  if(from)from.style.viewTransitionName='hero';
  const t=document.startViewTransition(paint);
  t.finished.finally(()=>{const h=view.querySelector('[data-hero]');if(h)h.style.viewTransitionName=''}).catch(()=>{});
}
function go(v,from){keep();stack.push(v);show('',from)}
function back(){
  if(!$('#sheet').hidden){shut();return true}
  if(stack.length>1){stack.pop();show('back');return true}
  if(cur().k!='home'&&cur().k!='hello'){stack=[{k:'home'}];show('fade');return true}
  return false;
}
window.munajatBack=back;
const TABS=[['home','_home','முகப்பு','Home'],['search','_search','தேடல்','Search'],['favs','_fav','பிடித்தவை','Favourites'],['set','_set','அமைப்பு','Settings']];
function paintTabs(){
  const k=stack[0].k;
  if(!tabs.firstChild)tabs.innerHTML=TABS.map(t=>`<button data-tab="${t[0]}"><span class="p">${ic(t[1])}</span><span>${t[2]}</span></button>`).join('');
  tabs.querySelectorAll('button').forEach(b=>b.dataset.tab==k?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));
}

/* ---------- new versions ---------- */
const DAY=864e5,num=v=>v.split('.').reduce((a,x)=>a*1000+ +x,0);
const newer=()=>N&&S.upd.v&&num(S.upd.v)>num(N.version())?S.upd.v:'';
let asked=false,seeking=false,said='';
function seek(byHand){                                         // once a day by itself, or when the button is pressed
  if(!N||!N.newest||seeking||!byHand&&Date.now()-S.upd.day<DAY)return;
  asked=!!byHand;seeking=true;if(asked)say('பார்க்கிறது…');N.newest();
}
const say=t=>{said=t;const e=$('#said');if(e)e.textContent=t};
window.newestIs=v=>{
  seeking=false;const mine=asked;asked=false;
  if(!v){if(mine)say('இணைய இணைப்பு கிடைக்கவில்லை. இணையத்தை இயக்கிவிட்டு மீண்டும் முயலுங்கள்.');return}
  if(v=='busy'){if(mine)say('இப்போது பார்க்க முடியவில்லை. சற்று நேரம் கழித்து முயலுங்கள்.');return}
  if(v=='none'){S.upd={...S.upd,day:Date.now()};save();if(mine)say('இப்போது புதிய பதிப்பு எதுவும் இல்லை.');return}
  const had=newer();S.upd={...S.upd,v,day:Date.now()};save();
  if(mine)say(newer()?'':'உங்களிடம் புதிய பதிப்பே உள்ளது.');
  if(newer()!=had&&(cur().k=='home'||cur().k=='set'))again();
};
window.noBrowser=()=>toast('பதிவிறக்க உலாவி (browser) தேவை');
const updBtn=v=>`<button class="get press" data-getnew="${v}">பதிவிறக்கு${en(' Download')}</button>`;
function updCard(){
  const v=newer();if(!v||Date.now()<S.upd.later)return'';
  return `<div class="upd"><h2>புதிய பதிப்பு வந்துள்ளது</h2>${en('A new version is ready')}<p>பதிவிறக்கிய பிறகு “நிறுவு” (Install) என்பதை அழுத்துங்கள். உங்கள் பிடித்தவை அப்படியே இருக்கும்.</p><div>${updBtn(v)}<button class="press" data-later>பின்னர்${en(' Later')}</button></div></div>`;
}

/* ---------- lists ---------- */
const row=(d,i=0,pop=true)=>`<button class="row ${pop&&i<9?'pop':''}" style="animation-delay:${i*35}ms" data-dua="${d.id}"><h3>${d.tt}</h3>${en(d.te)}<span class="a">${d.ar.replace(/\n/g,' ')}</span><span class="m">${badge(d.g)}<span>${D.people[d.p][S.en&&!S.gran?1:0]}</span></span></button>`;
const none=(i,h,p,b='')=>`<div class="none pop">${ic(i,'big')}<h2>${h}</h2><p>${p}</p>${b}</div>`;
const count=n=>`${n} துஆ${S.en&&!S.gran?` · ${n} duas`:''}`;
let list=[];                                                  // ids the reader swipes through

const SCREENS={
hello(){
  view.innerHTML=`<div class="hello"><div class="hero">${arch(period())}</div><h1>முனாஜாத்</h1><p class="en">Munajat, by NOUSWAKE</p><h2>இந்த ஆப் யாருக்காக?</h2>
  <button class="big f press" data-hello="1">${ic('oldage')}<span><b>பாட்டிக்காக</b><span class="en">பெரிய எழுத்து, எளிய திரை. Big letters</span></span></button>
  <button class="big press" data-hello="0">${ic('lonely')}<span><b>எனக்காக</b><span class="en">முழுமையான திரை. Everything</span></span></button></div>`;
},
home(){
  const gb=`<div class="brand"><h1>முனாஜாத்</h1><button class="granbtn press" data-gran aria-pressed="${S.gran}">${ic('oldage')}<span>பாட்டி</span></button></div>`;
  if(S.gran){
    const T=[['morning','காலை துஆ'],['evening','மாலை துஆ'],['sleep','உறங்கும் முன்'],['pain','உடல் வலி'],['sick','நோய்'],['anxiety','மனக் கவலை'],['afterprayer','தொழுகைக்குப் பின்'],['children','பிள்ளைகள்'],['repent','பாவமன்னிப்பு'],['oldage','முதுமையில்'],['food','உண்ணும்போது'],['travel','பயணம்'],['loss','இறந்தவருக்காக']];
    view.innerHTML=`<div class="scr">${gb}${hero()}<div class="wrap">${updCard()}<div class="tiles">
      <button class="fav press" data-tab="favs">${ic('_fav')}<b>எனக்குப் பிடித்தவை</b></button>
      ${T.map(([c,t],i)=>`<button class="press pop" style="animation-delay:${200+i*40}ms" data-cat="${c}">${ic(c)}<b>${t}</b></button>`).join('')}
      <button class="press" data-go="all">${ic('all')}<b>எல்லா வகைகளும்</b></button></div></div></div>`;
    return;
  }
  const has=c=>D.duas.some(d=>d.c.includes(c));
  view.innerHTML=`<div class="scr">${gb}${hero()}<div class="wrap">${updCard()}
    <button class="find press" data-tab="search">${ic('_search')}<span>துஆவைத் தேடுங்கள்: கவலை, travel, Yunus…</span></button>
    <section class="sec"><h2>இப்போது உங்கள் மனம் எப்படி இருக்கிறது?${en('How are you feeling right now?')}</h2><div class="moods">
      ${D.cats.filter(c=>c[1]=='feel').map((c,i)=>`<button class="press pop" style="animation-delay:${250+i*35}ms" data-cat="${c[0]}">${ic(c[0])}<span>${c[2+1-1]}${en(c[3])}</span></button>`).join('')}</div></section>
    <section class="sec"><h2>யார் கேட்ட துஆ?${en('Whose prayer is it?')}</h2><div class="niches">
      ${D.groups.map(g=>`<button class="niche press" data-grp="${g[0]}"><i>${D.duas.filter(d=>d.w.includes(g[0])).length}</i><span><b>${g[1]}</b>${en(g[2])}</span></button>`).join('')}</div></section>
    ${sections()}</div></div>`;
},
all(){view.innerHTML=`<div class="scr">${title('எல்லா வகைகளும்','All categories')}<div class="wrap">${sections(true)}</div></div>`},
list(v){
  const a=v.cat?D.duas.filter(d=>d.c.includes(v.cat)):D.duas.filter(d=>d.w.includes(v.grp));
  const G=v.cat?D.groups.filter(g=>a.some(d=>d.w.includes(g[0]))):[];
  const b=v.f?a.filter(d=>d.w.includes(v.f)):a;let h='',i=0;const order=[];
  if(v.cat&&!v.f&&G.length>1){                                // grouped by who asked it
    const used=new Set;
    for(const g of G){const x=a.filter(d=>d.w[0]==g[0]&&!used.has(d));if(!x.length)continue;
      h+=`<h2 class="by">${g[1]}${en(' '+g[2])}</h2>`;for(const d of x){used.add(d);order.push(d.id);h+=row(d,i++,!v.y)}}
  }else for(const d of b){order.push(d.id);h+=row(d,i++,!v.y)}
  list=order;
  const t=v.cat?[cat[v.cat][2],cat[v.cat][3]]:[grp[v.grp][1],grp[v.grp][2]];
  const chips=G.length>1?`<div class="chips"><button data-f="" aria-pressed="${!v.f}">அனைத்தும் ${a.length}</button>${G.map(g=>`<button data-f="${g[0]}" aria-pressed="${v.f==g[0]}">${g[1]} ${a.filter(d=>d.w.includes(g[0])).length}</button>`).join('')}</div>`:'';
  view.innerHTML=`<div class="scr">${title(t[0],t[1],v.cat,chips)}<div class="wrap">${h}</div></div>`;
},
favs(){
  const f=S.favs.map(i=>byId.get(i)).filter(Boolean);list=f.map(d=>d.id);
  view.innerHTML=`<div class="scr">${title('எனக்குப் பிடித்தவை','My favourites','','',true)}<div class="wrap">${f.length?f.map((d,i)=>row(d,i)).join(''):none('_fav','இன்னும் எதுவும் சேர்க்கவில்லை','ஒரு துஆவைத் திறந்து, கீழே உள்ள இதயத்தைத் தொட்டால் அது இங்கே வரும்.'+(S.en?'<br>Open a dua and tap the heart to keep it here.':''),`<button class="cta press" data-tab="home">துஆக்களைப் பார்க்க</button>`)}</div></div>`;
},
search(v){
  view.innerHTML=`<div class="scr"><div class="head"><div class="sbox">${ic('_search')}<input id="q" type="search" enterkeyhint="search" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="தமிழ், English, العربية" aria-label="தேடல்"><button class="ib" data-clear aria-label="அழி" hidden>${ic('_x')}</button></div></div><div class="wrap" id="res"></div></div>`;
  const q=$('#q');q.value=v.q||'';let t;
  const run=()=>{v.q=q.value;$('[data-clear]').hidden=!q.value;results(q.value)};
  q.oninput=()=>{clearTimeout(t);t=setTimeout(run,70)};q.onkeydown=e=>{if(e.key=='Enter')q.blur()};
  run();if(!v.q&&!v.y)setTimeout(()=>q.focus({preventScroll:true}),380);
},
read(v){reader(v)},
set(){settings()}
};
function sections(all){
  return D.sections.filter(s=>all||s[0]!='feel').map(s=>`<section class="sec"><h2>${s[1]}${en(s[2])}</h2><div class="grid">${D.cats.filter(c=>c[1]==s[0]).map(c=>`<button class="press" data-cat="${c[0]}">${ic(c[0])}<span>${c[2]}${en(c[3])}</span></button>`).join('')}</div></section>`).join('');
}
function title(t,e,icon,extra='',root_){
  return `<div class="head"><div class="bar">${root_&&stack.length==1?'<span style="width:.4rem"></span>':`<button class="ib" data-back aria-label="பின்செல்">${ic('_back')}</button>`}<h1 data-hero>${icon?ic(icon):''}<span>${t}${en(e)}</span></h1></div>${extra}</div>`;
}
const TRY=['கவலை','stress','travel','நோய்','Yunus','mother','sleep','கடன்','rabbana','Bukhari','exam','கோபம்'];
function results(q){
  const r=$('#res');if(!r)return;
  if(!q.trim()){r.innerHTML=`<section class="sec"><h2>இப்படித் தேடலாம்${en('Try one of these')}</h2><div class="moods">${TRY.map(t=>`<button class="press" data-try="${t}">${t}</button>`).join('')}</div></section>`;return}
  const f=findDuas(q);list=f.map(d=>d.id);
  r.innerHTML=f.length?`<p class="by">${count(f.length)}</p>`+f.slice(0,80).map((d,i)=>row(d,i,false)).join(''):none('_search','எதுவும் கிடைக்கவில்லை','வேறு வார்த்தையில் முயலுங்கள். உதாரணம்: பயம், fear, khawf.');
}

/* ---------- the reader ---------- */
let pages=[],at=0,io;
function pageHtml(d,first){
  const who=D.people[d.p],long=d.ar.length>330;
  let k=0;const w=d.ar.split(/(\s+)/),step=Math.min(38,1500/w.length*2);
  const ar=w.map(x=>/^\s*$/.test(x)?x:`<span style="animation-delay:${Math.round(k++*step)}ms">${x}</span>`).join('');
  const say=S.gran&&S.say=='off'?'':S.say;
  const pron=say=='off'||!say?'':`<div class="say"><div class="lbl">உச்சரிப்பு${en(' Pronunciation')}</div>${say!='la'?`<p>${d.tl}</p>`:''}${say!='ta'?`<p class="la" lang="ar-Latn">${d.la}</p>`:''}</div>`;
  const cnt=d.n?`<button class="count" data-count="${d.n}"><span class="ring"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44"/><circle cx="50" cy="50" r="44" stroke-dasharray="276.500" stroke-dashoffset="276.500"/></svg><span class="v">0</span></span><span><b>${d.n} முறை சொல்லுங்கள்</b><br><span class="soft">ஒவ்வொரு முறையும் இங்கே தொடுங்கள்</span>${en(`<br>Say it ${d.n} times, tap each time`)}</span></button>`:'';
  const g=GRADE[d.g],gr=d.gr.length?`<table>${d.gr.map(([n,v])=>`<tr><td>${SCHOLAR[n]||n}${en(' '+n)}</td><td>${gradeTa(v)}${S.en&&!S.gran?`<br><span class="en">${v.replace(/Isnaad/g,'Chain').replace(/Daif/g,'Weak')}</span>`:''}</td></tr>`).join('')}</table>`:'';
  return `<div><h1 data-hero>${d.tt}</h1>${en(d.te)}<p class="who">${who[0]}${en(' '+who[1])}</p>
   <div class="ar ${long?'long':''} ${first&&!calm?'reveal':''}" lang="ar">${ar}</div>${cnt}${pron}
   <div class="lbl">பொருள்${en(' Meaning')}</div><p class="mean">${d.ta}</p>${S.en&&!S.gran?`<p class="mean e" lang="en">${d.en}</p>`:''}
   ${d.nt?`<p class="note">${d.nt}${S.en&&!S.gran?`<br><span class="en">${d.ne}</span>`:''}</p>`:''}
   <div class="src"><h2>ஆதாரம்${en(' Source')}</h2>${badge(d.g)}<p class="s">${d.st}${S.en&&!S.gran?`<br><span class="en">${d.se}</span>`:''}</p><p>${g[2]}${S.en&&!S.gran?`<br><span class="en">${g[3]}</span>`:''}</p>${gr}</div></div>`;
}
function fill(i,first){const p=pages[i];if(p&&!p.firstChild)p.innerHTML=pageHtml(byId.get(list[i]),first)}
function reader(v){
  list=v.ids;at=Math.max(0,v.at||0);
  view.innerHTML=`<div class="reader"><div class="rbar"><button class="ib" data-back aria-label="பின்செல்">${ic('_back')}</button><span class="n"></span><button class="ib" data-type aria-label="எழுத்து அளவு">${ic('_type')}</button></div><div class="prog"><i></i></div>
   <div class="pager">${list.map(()=>'<article class="page"></article>').join('')}</div>
   ${S.gran&&list.length>1?`<div class="step"><button data-step="-1">${ic('_back')}முந்தையது</button><button data-step="1">அடுத்தது${ic('_next')}</button></div>`:''}
   <div class="acts"><button data-fav>${ic('_fav')}<span></span></button><button data-voice>${ic('_play')}<span>பொருள் கேட்க</span></button><button data-share>${ic('_share')}<span>பகிர</span></button></div></div>`;
  const pg=$('.pager');pages=[...pg.children];
  fill(at,true);pg.scrollLeft=at*pg.clientWidth;state();
  requestAnimationFrame(()=>{pg.scrollLeft=at*pg.clientWidth;setTimeout(()=>{fill(at-1);fill(at+1)},300)});
  let t;pg.onscroll=()=>{const i=Math.round(pg.scrollLeft/pg.clientWidth);fill(i);
    if(i!=at){at=i;v.at=i;stopVoice();state();fill(i-1);fill(i+1)}};
  addEventListener('resize',()=>{if(pg.isConnected)pg.scrollLeft=at*pg.clientWidth});
}
function state(){
  const id=list[at],f=S.favs.includes(id),b=$('[data-fav]');
  $('.rbar .n').textContent=list.length>1?`${at+1} / ${list.length}`:'';
  $('.prog i').style.transform=`scaleX(${(at+1)/list.length})`;
  b.classList.toggle('on',f);b.setAttribute('aria-pressed',f);b.lastChild.textContent=f?'பிடித்தது':'பிடிக்கும்';
  document.querySelectorAll('[data-step]').forEach(s=>s.disabled=!pages[at+ +s.dataset.step]);
}
function step(n){const pg=$('.pager');pg.scrollTo({left:(at+n)*pg.clientWidth,behavior:calm?'auto':'smooth'})}

/* ---------- reading the Tamil meaning aloud with the phone's own voice ---------- */
let talking=false;
function paintVoice(){const b=$('[data-voice]');if(b){b.classList.toggle('live',talking);b.innerHTML=ic(talking?'_stop':'_play')+`<span>${talking?'நிறுத்து':'பொருள் கேட்க'}</span>`}}
window.voiceDone=()=>{talking=false;paintVoice()};
window.voiceMissing=()=>{voiceDone();sheet(`<h2>தமிழ்க் குரல் இந்த ஃபோனில் இல்லை</h2><p>கூகுளின் “Speech Recognition & Synthesis” ஆப்பில் தமிழ்க் குரலை ஒருமுறை பதிவிறக்கினால், இணையம் இல்லாமலும் பொருளைக் கேட்கலாம்.</p><p class="en" style="margin-top:.5rem">This phone has no Tamil voice yet. Install it once from the text-to-speech settings.</p><button class="cta press" data-ttsset>குரல் அமைப்பைத் திற</button>`)};
function stopVoice(){if(!talking)return;talking=false;N?N.hush():window.speechSynthesis&&speechSynthesis.cancel();paintVoice()}
function voice(){
  if(talking)return stopVoice();
  const d=byId.get(list[at]),t=(d.tt+'. '+d.ta).replace(/[()“”]/g,' ').replace(/ஸல்/g,'ஸல்லல்லாஹு அலைஹி வஸல்லம்').replace(/ரலி/g,'ரலியல்லாஹு அன்ஹு').replace(/அலை(?= |$)/g,'அலைஹிஸ்ஸலாம்');
  talking=true;paintVoice();
  if(N)return N.speak(t,S.gran?.8:.95);
  if(!window.speechSynthesis)return voiceMissing();
  const u=new SpeechSynthesisUtterance(t);u.lang='ta-IN';u.rate=S.gran?.8:.95;u.onend=voiceDone;speechSynthesis.speak(u);
}
function share(){
  const d=byId.get(list[at]),t=`${d.tt}\n\n${d.ar}\n\n${d.tl}\n\n${d.ta}${S.en?'\n\n'+d.en:''}\n\n${d.st} (${GRADE[d.g][0]})\nமுனாஜாத்`;
  if(N)N.share(t);else if(navigator.share)navigator.share({text:t}).catch(()=>{});else navigator.clipboard&&navigator.clipboard.writeText(t).then(()=>toast('நகலெடுக்கப்பட்டது'));
}

/* ---------- settings ---------- */
const THEMES=[['red','செம்மை','Red mosque'],['dawn','விடியல்','Dawn'],['garden','தோட்டம்','Garden'],['night','இரவு','Night']];
function mini(k){
  const c={red:['#b01e2f','#f3bdb7'],dawn:['#2a56b8','#f7a184'],garden:['#1c7040','#f3cf63'],night:['#4b59b0','#c2caff']}[k];let s='';
  const pt=(r,a)=>[40+r*Math.cos(a),46-r*Math.sin(a)].map(v=>v.toFixed(1)).join(' ');
  for(let i=0;i<9;i++){const a=Math.PI*i/9,b=Math.PI*(i+1)/9;s+=`<path fill="${c[i%2]}" d="M${pt(18,a)}A18 18 0 0 0 ${pt(18,b)}L${pt(28,b)}A28 28 0 0 1 ${pt(28,a)}Z"/>`}
  for(let i=0;i<3;i++)s+=`<path fill="${c[i%2]}" d="M12 ${46+i*8}h10v8h-10zM58 ${46+i*8}h10v8h-10z"/>`;
  return `<svg viewBox="0 0 80 70" style="background:${BG[k]}">${s}</svg>`;
}
const sw=(k,on)=>`role="switch" aria-checked="${on}" data-sw="${k}"`;
const both=(a,b)=>`${a} <span class="en">${b}</span>`;
function settings(){
  view.innerHTML=`<div class="scr">${title('அமைப்பு','Settings','','',true)}<div class="wrap">
  <div class="granbox"><button class="sw" ${sw('gran',S.gran)}><span><h2>${both('பாட்டி முறை','Grandma mode')}</h2><p class="h">பெரிய எழுத்து, பெரிய பொத்தான்கள், எளிய திரை</p></span><span class="tog"></span></button></div>
  <div class="set"><button class="sw" ${sw('en',S.en)}><span><h2>${both('ஆங்கில மொழிபெயர்ப்பு','English translation')}</h2><p class="h">${S.gran?'பாட்டி முறையில் தமிழ் மட்டுமே காட்டப்படும்':'தமிழுடன் ஆங்கிலத்தையும் சேர்த்துக் காட்டும்'}</p></span><span class="tog"></span></button></div>
  <div class="set"><h2>${both('நிறம்','Theme')}</h2><div class="themes">${THEMES.map(t=>`<button class="press" data-theme-set="${t[0]}" aria-pressed="${S.theme==t[0]}">${mini(t[0])}${t[1]}${en(`<br>${t[2]}`)}</button>`).join('')}</div></div>
  <div class="set"><h2>${both('உச்சரிப்பு','Pronunciation')}</h2><div class="opts">${[['ta','தமிழ் எழுத்தில்'],['la','English letters'],['both','இரண்டும்'],['off','வேண்டாம்']].map(o=>`<button class="press" data-say="${o[0]}" aria-pressed="${S.say==o[0]}">${o[1]}</button>`).join('')}</div></div>
  <div class="set"><h2>${both('துஆ எழுத்து அளவு','Text size')}</h2>${sizer()}</div>
  <div class="set"><h2>${both('ஆதாரத் தரம்','How authentic is it?')}</h2><p class="h">ஒவ்வொரு துஆவிலும் இந்த அடையாளங்களில் ஒன்று இருக்கும்.</p>${Object.entries(GRADE).map(([k,g])=>`<div class="gl"><span class="badge b-${k}">${g[0]}</span><span>${g[2]}${en(`<br>${g[3]}`)}</span></div>`).join('')}</div>
  <div class="set"><h2>${both('உச்சரிப்பைப் பற்றி','About the pronunciation')}</h2><p class="h">தமிழ் எழுத்துகள் அரபு ஒலிகளை முழுமையாகக் காட்ட முடியாது. உதாரணமாக ஸ, ஹ, த ஆகியவை பல அரபு எழுத்துகளைக் குறிக்கும். முடிந்தவரை அரபியைப் பார்த்து ஓதுங்கள்; சரியாக ஓதத் தெரிந்தவரிடம் ஒருமுறை கேட்டுக்கொள்ளுங்கள்.</p></div>
  ${N&&N.newest?`<div class="set"><h2>${both('புதிய பதிப்பு','Updates')}</h2><p class="h">${newer()?`பதிப்பு ${newer()} வந்துள்ளது. பதிவிறக்கிய பிறகு “நிறுவு” (Install) என்பதை அழுத்துங்கள்.`:'புதிய பதிப்பு வந்தால் ஆப் தானாகவே சொல்லும். இதற்கு மட்டுமே இணையம் தேவை.'}</p><div class="opts">${newer()?updBtn(newer()):`<button class="press" data-seek>இப்போது பார்${en(' Check now')}</button>`}</div><p id="said" role="status">${said}</p></div>`:''}
  <p class="foot">முனாஜாத் ${N?N.version():''}<br>${D.duas.length} துஆக்கள். துஆக்களைப் படிக்க இணையம் தேவையில்லை.<br>NOUSWAKE</p></div></div>`;
}
const sizer=()=>`<div class="size"><button class="ib press" data-size="-1" aria-label="சிறியதாக்கு">${ic('_minus')}</button><span class="demo">رَبِّ زِدْنِي عِلْمًا</span><button class="ib press" data-size="1" aria-label="பெரியதாக்கு">${ic('_plus')}</button></div>`;

/* ---------- small things ---------- */
let tt;function toast(m){const t=$('#toast');t.textContent=m;t.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>t.classList.remove('on'),2200)}
function sheet(h){const s=$('#sheet');s.innerHTML=`<div role="dialog" aria-modal="true">${h}</div>`;s.hidden=false}
function shut(){$('#sheet').hidden=true}
const buzz=n=>N?N.buzz(n):navigator.vibrate&&navigator.vibrate(n);
function petals(){
  if(calm)return;const b=$('#petals');b.innerHTML='';let h='';
  for(let i=0;i<26;i++){const z=1+Math.random()*1.3;                 // jasmine flowers
    h+=`<svg viewBox="-20 -20 40 40" style="left:${Math.random()*96}%;width:${z}rem;--dx:${(Math.random()*12-6).toFixed(1)}rem;--r:${Math.round(Math.random()*720-360)}deg;animation-duration:${(3+Math.random()*2.5).toFixed(2)}s;animation-delay:${(Math.random()*1.3).toFixed(2)}s">${[0,72,144,216,288].map(a=>`<ellipse transform="rotate(${a})" cy="-10" rx="5.500" ry="9" fill="#fff" stroke="#e8d9b8" stroke-width=".7"/>`).join('')}<circle r="3.200" fill="#f4c54a"/></svg>`}
  b.innerHTML=h;setTimeout(()=>b.innerHTML='',7000);
}
function setGran(on){
  S.gran=on;save();
  const f=()=>{look();stack=[stack[0]];stack[0].y=0;view.innerHTML='';SCREENS[cur().k](cur());tabs.classList.remove('off');paintTabs()};
  root.classList.remove('back');root.classList.add('fade');
  document.startViewTransition&&!calm?document.startViewTransition(f):f();
  if(on){petals();toast('பாட்டிக்கு அன்புடன்')}else toast('வழக்கமான முறை');buzz(20);
}
function again(){const y=view.querySelector('.scr')?.scrollTop;SCREENS[cur().k](cur());const s=view.querySelector('.scr');if(s)s.scrollTop=y}

document.addEventListener('click',e=>{
  if(e.target.id=='sheet')return shut();
  const b=e.target.closest('button');if(!b)return;const d=b.dataset,has=k=>k in d;
  if(has('back'))back();
  else if(has('tab')){keep();const same=stack.length==1&&stack[0].k==d.tab;if(same){view.querySelector('.scr')?.scrollTo({top:0,behavior:'smooth'});return}stack=[{k:d.tab}];show('fade')}
  else if(has('cat'))go({k:'list',cat:d.cat},b);
  else if(has('grp'))go({k:'list',grp:d.grp},b);
  else if(has('dua'))go({k:'read',ids:[...list],at:list.indexOf(d.dua)},b.querySelector('h3'));
  else if(d.go=='now')go({k:'read',ids:nowList(),at:0});
  else if(d.go=='all')go({k:'all'},b);
  else if(has('f')){const x=view.querySelector('.chips').scrollLeft;cur().f=d.f;cur().y=0;SCREENS.list(cur());view.querySelector('.chips').scrollLeft=x}
  else if(has('try')){const q=$('#q');q.value=d.try;q.oninput()}
  else if(has('clear')){const q=$('#q');q.value='';q.oninput();q.focus()}
  else if(has('gran'))setGran(!S.gran);
  else if(has('hello')){S.met=true;S.gran=d.hello=='1';save();look();stack=[{k:'home'}];show('fade');if(S.gran)petals()}
  else if(d.sw=='gran')setGran(!S.gran);
  else if(d.sw=='en'){S.en=!S.en;save();again()}
  else if(has('themeSet')){S.theme=d.themeSet;save();look();again()}
  else if(has('say')){S.say=d.say;save();again()}
  else if(has('size')){S.sz=Math.min(1.7,Math.max(.8,+(S.sz+.1*d.size).toFixed(2)));save();look()}
  else if(has('type'))sheet(`<h2>துஆ எழுத்து அளவு${en(' Text size')}</h2>${sizer()}`);
  else if(has('fav')){const id=list[at],i=S.favs.indexOf(id);i<0?S.favs.unshift(id):S.favs.splice(i,1);save();state();b.classList.remove('beat');void b.offsetWidth;b.classList.add('beat');buzz(15);toast(i<0?'பிடித்தவையில் சேர்க்கப்பட்டது':'பிடித்தவையிலிருந்து நீக்கப்பட்டது')}
  else if(has('voice'))voice();
  else if(has('share'))share();
  else if(has('step'))step(+d.step);
  else if(has('getnew')){if(N)N.getNew(d.getnew)}
  else if(has('later')){S.upd={...S.upd,later:Date.now()+3*DAY};save();again()}
  else if(has('seek'))seek(true);
  else if(has('ttsset')){shut();N&&N.voices()}
  else if(has('count')){
    const n=+d.count,v=b.querySelector('.v');let c=+v.textContent;c=c>=n?0:c+1;v.textContent=c;
    b.querySelector('circle+circle').style.strokeDashoffset=276.5*(1-c/n);b.classList.toggle('done',c==n);buzz(c==n?60:12);
    if(c==n){toast('முடிந்தது. அல்லாஹ் ஏற்றுக்கொள்வானாக');}
  }
});
{const f=document.createElement('div');f.style.cssText='display:flex;flex-direction:column;row-gap:1px;position:absolute';f.innerHTML='<i></i><i></i>';document.body.append(f);root.classList.toggle('nogap',f.scrollHeight!=1);f.remove()}
window.insets=(t,b)=>{root.style.setProperty('--top',t+'px');root.style.setProperty('--bot',b+'px')};
look();
if(!S.met)stack=[{k:'hello'}];
{const v=cur();SCREENS[v.k](v);tabs.classList.toggle('off',v.k=='hello');paintTabs()}
seek();document.addEventListener('visibilitychange',()=>document.hidden||seek());
