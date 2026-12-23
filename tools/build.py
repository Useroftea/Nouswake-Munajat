"""Builds app/src/main/assets/data.js from content/*.py and the downloaded source texts.
Set MUNAJAT_SOURCES to a folder holding the files listed in docs/Sources.md.
Stops if any quote cannot be found in its source."""
import json,os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[ROOT,os.path.dirname(os.path.abspath(__file__))]
from content import quran,hadith1,hadith2,books,meta
from translit import clean,run
SRC=os.environ.get('MUNAJAT_SOURCES','/home/claude/data')
MARK=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]')
def nmap(t):
    out=[];ix=[]
    for i,c in enumerate(t):
        if MARK.match(c): continue
        c={'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي'}.get(c,c)
        if not('\u0621'<=c<='\u064a'): c=' '
        if c==' ' and(not out or out[-1]==' '): continue
        out.append(c);ix.append(i)
    return ''.join(out),ix
norm=lambda t:nmap(t)[0].strip()
def cut(t,a,b):
    n,ix=nmap(t);n=' '+n+' ';ix=[0]+ix+[len(t)]
    a=norm(a);b=norm(b)
    i=n.find(' '+a)
    if i<0: return None
    i+=1
    j=n.find(b+' ',i+len(a)-len(b) if a.endswith(b) or a==b else i)
    if j<0: return None
    e=ix[j+len(b)-1]+1
    while e<len(t) and MARK.match(t[e]): e+=1
    return t[ix[i]:e]
Qtext={(v['chapter'],v['verse']):v['text'] for v in json.load(open(f'{SRC}/ara-quransimple.json'))['quran']}
H={}
def hadith(c,n):
    if c not in H: H[c]={h['hadithnumber']:h for h in json.load(open(f'{SRC}/ara-{c}.json'))['hadiths']}
    return H[c][n]
BOOK={}
def book(f):
    if f not in BOOK:
        t=open(f'{SRC}/books/{f}.txt',encoding='utf8',errors='replace').read()
        t=re.sub(r'PageV\d+P\d+|ms\d+|\[ص: ?\d+\]|~~|[|#]',' ',t)
        BOOK[f]=norm(t)
    return BOOK[f]
COLL=dict(bukhari=('ஸஹீஹுல் புகாரீ','Sahih al-Bukhari'),muslim=('ஸஹீஹ் முஸ்லிம்','Sahih Muslim'),abudawud=('ஸுனன் அபூதாவூத்','Sunan Abi Dawud'),tirmidhi=('ஜாமிஉத் திர்மிதீ','Jami‘ at-Tirmidhi'),nasai=('ஸுனன் நஸாயீ','Sunan an-Nasa’i'),ibnmajah=('ஸுனன் இப்னு மாஜா','Sunan Ibn Majah'))
SCH=['Al-Albani','Zubair Ali Zai','Shuaib Al Arnaut','Bashar Awad Maarouf']
# narrators' side remarks that sit inside a quoted dua
ASIDE=[r'ـ?\s*أَوْ قَالَ (فِي )?عَاجِلِ أَمْرِي وَآجِلِهِ\s*ـ?']
def level(g):
    d={k:('w' if re.search('Daif|Munkar|Mawdu',v) else 's' if 'Sahih' in v else 'h') for k,v in g}
    al=d.get('Al-Albani');rest=[v for k,v in d.items() if k!='Al-Albani']
    if al=='w': return 'differ' if any(v!='w' for v in rest) else 'weak'
    if 'w' in rest: return 'differ'
    return 'hasan' if al=='h' else 'sahih'
SURA={x['chapter']:x for x in json.load(open(f'{SRC}/chapters.json'))}
# misprints in the downloaded texts, checked against the printed wording
FIXES={'truth_night':[('يَخْتَلِفُونَ اهْدِنِي','يَخْتَلِفُونَ، اهْدِنِي')],'sajda_face':[('أَسْلَمْتُ سَجَدَ','أَسْلَمْتُ، سَجَدَ'),('وَبَصَرَهُ تَبَارَكَ','وَبَصَرَهُ، تَبَارَكَ')],'bed_debt':[('وَالْفُرْقَانِ أَعُوذُ','وَالْفُرْقَانِ، أَعُوذُ'),('دُونَكَ شَيْءٌ اقْضِ','دُونَكَ شَيْءٌ، اقْضِ')],
 'ulfa':[('الرَّحِيمُ وَاجْعَلْنَا','الرَّحِيمُ، وَاجْعَلْنَا')],'hunger':[('الضَّجِيعُ وَأَعُوذُ','الضَّجِيعُ، وَأَعُوذُ')],'sincere':[('بِاللَّهِ لَا إِلَهَ','بِاللَّهِ، لَا إِلَهَ'),('الْحَسَنُ لَا إِلَهَ','الْحَسَنُ، لَا إِلَهَ')],'leaders':[('فَاشْقُقْ عَلَيْهِ وَمَنْ','فَاشْقُقْ عَلَيْهِ، وَمَنْ')],
 'safa':[('كَلِّ شَيْءٍ','كُلِّ شَيْءٍ')],'qubur':[('وَلَكُمْ الْعَافِيَةَ','وَلَكُمُ الْعَافِيَةَ')],'sleep_fed':[('مُئْوِيَ','مُؤْوِيَ')],
 'allahrabbi':[('اللَّهُ اللَّهُ','اللَّهُ، اللَّهُ')],'jibril':[('حَاسِدٍ اللَّهُ','حَاسِدٍ، اللَّهُ')]}
def polish(t,id=''):
    t=clean(t)
    t=re.sub('(^|[ وف]|وَ|فَ)لأ',lambda m:m.group(1)+'لِأ',t)
    # a pause mark before each new “Allahumma” and after “qadir”
    t=re.sub(r'([^ ،]+) (?=اللّ?َ?ّ?هُمّ?َ?ّ?)',lambda m:m.group(1)+(' ' if re.search('سُبْحَانَك|بِاسْمِك|لَب',m.group(1)) else '، '),t)
    t=re.sub('قَدِيرٌ (?=[ال])','قَدِيرٌ، ',t)
    for a,b in FIXES.get(id,[]):
        a,b=clean(a),clean(b)
        assert a in t,(id,a,t); t=t.replace(a,b)
    assert '\ufffd' not in t,('damaged text',id)
    return re.sub(r' ?\. ','، ',t)
out=[];bad=[];ids=set()
for r in quran.R+hadith1.R+hadith2.R+books.R:
    g=[];note=''
    if r['id'] in ids: bad.append(('duplicate',r['id']))
    ids.add(r['id'])
    if r['kind']=='quran':
        c,v=r['ref'].split(':');v=v.split('-');a,b=int(v[0]),int(v[-1]);c=int(c)
        num=lambda i:str(i).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
        t=' '.join(Qtext[c,i].replace('۞','').strip()+(' \u06dd'+num(i) if i<b else '') for i in range(a,b+1))
        ar=cut(t,r['a'],r['b'])
        if not ar: bad.append((r['id'],t));continue
        ar=re.sub(' ?[\u06d6-\u06dc]$','',ar).strip()
        sp=re.sub('\u06dd[٠-٩]*','.',re.sub(' ?[\u06d6-\u06dc]','،',ar))
        if c>111:
            w4=ar.split(' ',4);ar=' '.join(w4[:4])+'\n'+w4[4];w4=sp.split(' ',4);sp=' '.join(w4[:4])+' . '+w4[4]
        s=SURA[c];ref=f'{c}:{a}'+(f'-{b}' if b!=a else '')
        src=(f'திருக்குர்ஆன் {ref}',f'Qur’an {ref} ({s["en"]})');lev='quran';show=ar
    elif r['kind']=='hadith':
        c,n=r['ref'].split(':');h=hadith(c,int(n))
        t=h['text']
        for p in ASIDE: t=re.sub(p,' ',t)
        ar=cut(t,r['a'],r['b'])
        if not ar: bad.append((r['id'],norm(h['text'])[-500:]));continue
        num=int(float(h.get('arabicnumber') or {2232:963}.get(int(n),0))) if c=='muslim' else int(n)
        src=(f'{COLL[c][0]} {num}',f'{COLL[c][1]} {num}')
        if c in('bukhari','muslim'): lev='sahih'
        else:
            g=[[k,x['grade']] for k in SCH for x in h['grades'] if x['name']==k];lev=level(g)
        ar=show=sp=polish(ar,r['id'])
    else:
        if norm(r['ar'].replace('ﷺ','')) not in book(r['book']):
            bad.append((r['id'],norm(r['ar'])));continue
        ar=show=sp=polish(r['ar'],r['id']);src=(r['st'],r['se']);lev=r['level'];g=r['gr']
    la,tm=run(clean(sp))
    for f in('ta','en','tt','te'):
        if not r[f]: bad.append((r['id'],'missing '+f))
    if r['person'] not in meta.PEOPLE: bad.append((r['id'],'person '+r['person']))
    for k in r['cats']:
        if k not in[x[0] for x in meta.CATS]: bad.append((r['id'],'category '+k))
    out.append(dict(id=r['id'],ar=show,la=la,tl=tm,ta=r['ta'],en=r['en'],tt=r['tt'],te=r['te'],nt=r['nt'],ne=r['ne'],w=r['who'],p=r['person'],c=r['cats'],st=src[0],se=src[1],g=lev,gr=[[k.replace('Shuaib Al Arnaut','Shu‘ayb al-Arna’ut').replace('Bashar Awad Maarouf','Bashshar Awwad'),v] for k,v in g],n=r['rep']))
if bad:
    for b in bad: print('PROBLEM',*b)
    sys.exit(1)
data=dict(duas=out,people=meta.PEOPLE,groups=meta.GROUPS,sections=meta.SECTIONS,cats=meta.CATS)
p=f'{ROOT}/app/src/main/assets';os.makedirs(p,exist_ok=True)
open(f'{p}/data.js','w').write('window.MUNAJAT='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
from collections import Counter
print(len(out),'duas',dict(Counter(x['g'] for x in out)))
print('groups',dict(Counter(k for x in out for k in x['w'])))
print('categories',dict(Counter(k for x in out for k in x['c'])))
