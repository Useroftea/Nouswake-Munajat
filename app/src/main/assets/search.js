// Forgiving search over Tamil, English, Arabic, pronunciation, people, categories and sources.
(function(){
const D=window.MUNAJAT;
const strip=s=>s.normalize('NFD').replace(/[\u0300-\u036f\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]/g,'').normalize('NFC')
 .toLowerCase().replace(/[‘’'`´ʿʾ-]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/ؤ/g,'و').replace(/ئ/g,'ي');
// spellings people type: rabbanaa, Allahumma/allahuma, dua/duaa, hasbunallah
const loose=s=>s.replace(/aa+/g,'a').replace(/ee|ii|iy(?=[^a-z]|$)/g,'i').replace(/oo|uu/g,'u').replace(/([a-z])\1/g,'$1').replace(/dh|zh/g,'d').replace(/th/g,'t').replace(/ph/g,'f').replace(/q/g,'k').replace(/w/g,'v');
const words=s=>s.split(/[^\p{L}\p{M}\p{N}]+/u).filter(Boolean);
const STOP=new Set('a an the for of to in on and or dua duas duaa prayer when my me i is are with துஆ'.split(' '));
const cat=Object.fromEntries(D.cats.map(c=>[c[0],c]));
const IX=D.duas.map(d=>{
 const p=D.people[d.p],F=[[9,d.tt+' '+d.te],[7,p[0]+' '+p[1]+' '+d.w.map(g=>{const x=D.groups.find(y=>y[0]==g);return x[1]+' '+x[2]}).join(' ')],
  [6,d.c.map(c=>cat[c][2]+' '+cat[c][3]+' '+cat[c][4]).join(' ')],[6,d.se+' '+d.st],[5,d.la+' '+d.tl],[4,d.ar],[3,d.en+' '+d.ta],[1,d.ne+' '+d.nt]];
 return F.map(([w,t])=>{const s=strip(t);return[w,words(s).map(x=>[x,loose(x)]),loose(s).replace(/[^\p{L}\p{M}\p{N}]/gu,'')]})});
const near=(a,b)=>{ // letters wrong, missing or swapped: one, or two in long words
 const lim=a.length>6?2:1;if(Math.abs(a.length-b.length)>lim)return false;
 let p=[],q=Array.from({length:b.length+1},(_,i)=>i),o;
 for(let i=1;i<=a.length;i++){o=p;p=q;q=[i];for(let j=1;j<=b.length;j++){
  q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]!=b[j-1]));
  if(i>1&&j>1&&a[i-1]==b[j-2]&&a[i-2]==b[j-1])q[j]=Math.min(q[j],o[j-2]+1)}}
 return q[b.length]<=lim};
window.findDuas=q=>{
 const s=strip(q.trim());let T=words(s);const K=T.filter(t=>!STOP.has(t));if(K.length)T=K;if(!T.length)return[];
 const joined=loose(s).replace(/[^\p{L}\p{M}\p{N}]/gu,'');
 const run=(fuzzy,part)=>IX.map((F,i)=>{let sum=0,miss=0;
  for(const t of T){const l=loose(t),st=l.length>4?l.replace(/(ing|ed|es|s)$/,''):l;let b=0;
   for(const[w,W]of F)for(const[x,y]of W){let k=0;
    if(x==t)k=3;else if(y==l)k=2.6;else if(t.length>1&&(x.startsWith(t)||y.startsWith(l)))k=2;else if(st.length>3&&y.startsWith(st))k=1.6;
    else if(t.length>3&&y.includes(l))k=1;else if(fuzzy&&l.length>3&&near(l,y))k=.8;
    if(k*w>b)b=k*w}
   if(!b&&(!part||++miss>T.length/2)){sum=0;break}sum+=b}
  if(joined.length>5)for(const[w,,J]of F)if(w>3&&J.includes(joined))sum+=w*4;
  return[sum,i]}).filter(x=>x[0]).sort((a,b)=>b[0]-a[0]||a[1]-b[1]).map(x=>D.duas[x[1]]);
 let r=run(false);if(!r.length)r=run(true);return r.length||T.length<2?r:run(true,true)};
})();
