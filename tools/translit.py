"""Turns fully vowelled Arabic into a readable pronunciation in Latin and Tamil letters."""
import re
FA,DA,KA,FAN,DAN,KAN,SH,SU,DG='\u064e','\u064f','\u0650','\u064b','\u064c','\u064d','\u0651','\u0652','\u0670'
MARKS=set([FA,DA,KA,FAN,DAN,KAN,SH,SU,DG])
SALLA='ﷺ'
LAT=dict(zip('بتثجحخدذرزسشصضطظعغفقكلمنهوي',['b','t','th','j','ḥ','kh','d','dh','r','z','s','sh','ṣ','ḍ','ṭ','ẓ','‘','gh','f','q','k','l','m','n','h','w','y']))
LAT.update({c:'’' for c in 'أإءؤئآ'});LAT['ة']='t'
TAM=dict(zip('بتثجحخدذرزسشصضطظغفقكلمنهوي',['ப','த','ஸ','ஜ','ஹ','க','த','த','ர','ஸ','ஸ','ஷ','ஸ','ள','த','ள','க','ஃப','க','க','ல','ம','ன','ஹ','வ','ய']));TAM['ة']='த'
# words whose long "a" is not written in ordinary spelling
FIX=[(r'اللَّه',"اللَّ\u0670ه"),(r'لِلَّه',"لِلَّ\u0670ه"),(r'إِلَه','إِلَ\u0670ه'),(r'\bهَذ','هَ\u0670ذ'),(r'هَؤُلاَ','هَ\u0670ؤُلَا'),(r'ذَلِك','ذَ\u0670لِك'),
 (r'السَّمَوَات','السَّمَ\u0670وَات'),(r'الرَّحْمَن','الرَّحْمَ\u0670ن'),(r'ثَلاَث','ثَلَاث'),(r'لَكِن','لَ\u0670كِن')]
FIX=[(re.sub('([\u064b-\u0650])'+SH,SH+r'\1',a),re.sub('([\u064b-\u0650])'+SH,SH+r'\1',b)) for a,b in FIX]
ROOTW=re.compile('^(وعد(ه|ته|ت|ك|تنا|تهم)?|وجه(ي|ك|ه)?|ولي(ي|ها|نا|ا)?|وهن|وحده|وعثاء|وسعت?|والي?ت?|والدي|ولده?|وارث|وضعت|ولجنا|وقب|ودايعه|ودائعه|ورثة|وهو)$')
def clean(t):
    t=re.sub('[\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff\u0640]','',t)
    t=re.sub(r'صلى الله عليه وسلم',SALLA,t)
    t=re.sub(r'صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ',SALLA,t)
    t=t.replace('ٱ','ا').replace('\u06e1',SU)
    t=re.sub(r'["{}()\[\]‏ـ]','',t)
    t=re.sub(SH+'?([\u064b-\u0650\u0670])'+SH,SH+r'\1',t)
    t=re.sub('([\u064b-\u0650])'+SH,SH+r'\1',t)
    t=re.sub('ا'+SH+FA,SH+FA+'ا',t);t=re.sub('لا'+FA,'ل'+FA+'ا',t)            # laa written with the mark on alif
    t=re.sub('ا'+FAN,FAN+'ا',t)
    t=re.sub('ى(?=['+''.join(MARKS-{DG})+'])','ي',t)                             # alayya, shay', hayy
    t=re.sub(r'\s+',' ',t);t=re.sub(r' ([،.؛])',r'\1',t);t=re.sub(r'([،.؛])[،.؛ ]+',r'\1 ',t)
    return t.strip(' ،.؛-ـ')
def letters(w):
    out=[]
    for c in w:
        if c in MARKS:
            if out: out[-1][1]+=c
        elif '\u0621'<=c<='\u064a': out.append([c,''])
    return out
def syl(w,first,pause):
    """list of (consonant or '', vowel) ; consonant '^' marks a glottal start"""
    L=letters(w);S=[];n=len(L);i=0;wasl=False;hy=0
    def mk(j): return L[j][1] if j<n else ''
    def ch(j): return L[j][0] if j<n else ''
    while i<n:
        c,m=L[i]
        if i==0 and c=='ا':
            if ch(1)=='ل': v='a'
            elif ch(1)=='ب' and ch(2)=='ن': v='i'
            elif KA in m: v='i'
            else: v='u' if DA in mk(2) and w not in() else 'i'
            if FA in m: v='a'
            if first: S.append(('ا',v))
            else: wasl=True
            i+=1
            if ch(i)=='ل' and mk(i)=='' and SH in mk(i+1): i+=1   # assimilated article or the name of Allah
            continue
        if c=='ا':
            # hamzat wasl after a one-letter prefix
            if i==1 and (SU in mk(2) or (ch(2)=='ل' and mk(2)=='') or (L[0][0] in 'وف' and SH in mk(2))):
                i+=1
                if ch(i)=='ل' and mk(i) in('',SU):
                    if mk(i)=='' and SH in mk(i+1): i+=1
                    if ch(i)!='ل' or SH not in mk(i): hy=2
                continue
            if S and S[-1][1]=='a': S[-1]=(S[-1][0],'ā')
            i+=1;continue
        if c=='ى':
            if S and S[-1][1]=='a': S[-1]=(S[-1][0],'ā')
            i+=1;continue
        if c=='آ': S.append(('ء','ā'));i+=1;continue
        if c=='ل' and i>0 and i==1 and L[0][0]=='ل' and m=='' and ch(2) and SH in mk(2): i+=1;continue  # li + al + sun letter
        if c=='و' and m in('',SU) and S and S[-1][1]=='u': S[-1]=(S[-1][0],'ū');i+=1;continue
        if c=='ي' and m in('',SU) and S and S[-1][1]=='i': S[-1]=(S[-1][0],'ī');i+=1;continue
        if SH in m: S.append((c,''))
        v=''
        for a,b in((FA,'a'),(DA,'u'),(KA,'i'),(FAN,'an'),(DAN,'un'),(KAN,'in')):
            if a in m: v=b
        if DG in m: v={'i':'ī','u':'ū'}.get(v,'ā')
        S.append((c,v));i+=1
    if pause and S:
        c,v=S[-1]
        if c=='ة': S[-1]=('ه','')
        elif v=='an': S[-1]=(c,'ā')
        elif v=='a' and c=='ي' and len(S)>1 and S[-2]==(c,''): pass
        elif v in('a','u','i','un','in'):
            S[-1]=(c,'')
            if c=='ي' and len(S)>1 and S[-2][1]=='i': S.pop();S[-1]=(S[-1][0],'ī')
    # split tanween
    R=[]
    for c,v in S:
        if v in('an','in','un'): R+= [(c,v[0]),('ن','')]
        else: R.append((c,v))
    if ''.join(x[0] for x in L)=='أنا': R=[('ء','a'),('ن','a')]
    if hy and len(R)>hy: R.insert(hy,('-',''))
    return R,wasl
def lat(S):
    o=''
    for k,(c,v) in enumerate(S):
        if c=='ا': o+=v;continue
        if c=='-': o+='-';continue
        x=LAT[c]
        if x=='’' and k==0: x=''
        if c in 'وي' and v=='' : x={'و':'w','ي':'y'}[c]
        o+=x+v
    return o
SIGN={'a':'','ā':'ா','i':'ி','ī':'ீ','u':'ு','ū':'ூ','':'்','ai':'ை'}
IND={'a':'அ','ā':'ஆ','i':'இ','ī':'ஈ','u':'உ','ū':'ஊ','ai':'ஐ','':'ஃ'}
def tam(S):
    S=[x for x in S if x[0]!='-'];T=[];k=0
    if len(S)>1 and S[-1]==S[-2] and S[-1][1]=='': S.pop()   # no doubled letter at a stop
    while k<len(S):
        c,v=S[k]
        if v=='a' and k+1<len(S) and S[k+1]==('ي','') and not(k+2<len(S) and S[k+2][0]=='ي'):
            T.append((c,'ai'));k+=2;continue
        T.append((c,v));k+=1
    o=''
    for k,(c,v) in enumerate(T):
        if c in 'اعأإءؤئآ':
            if v=='' and k==len(T)-1: o+='' if c!='ع' else 'ஃ'
            else: o+=IND[v]
        else:
            b=TAM[c]
            if c=='ن' and k==0: b='ந'
            o+=b+SIGN[v]
    return o
def split_wa(w):
    L=letters(w)
    if len(L)>2 and L[0][0]=='و' and L[0][1]==FA and L[1][0]!='ا':
        if ROOTW.match(''.join(x[0] for x in L)) and not(L[1][0]=='ه' and L[1][1]==DA): return [w]
        return ['و'+FA,w[2:]]
    return [w]
def run(text):
    t=text
    for a,b in FIX: t=re.sub(a,b,t)
    lo=[];to=[]
    P=re.split(r'([،.؛])',t)
    for q,ph in enumerate(P):
        stop=q+1>=len(P) or P[q+1]=='.' or not ''.join(P[q+1:]).strip()
        if ph in '،.؛' and ph:
            if lo: lo[-1]+=',' if ph!='.' else '.'; to[-1]+=',' if ph!='.' else '.'
            continue
        ws=[x for w in ph.split() for x in split_wa(w)]
        first=True
        for j,w in enumerate(ws):
            if SALLA in w: lo.append(SALLA);to.append(SALLA);first=True;continue
            if not letters(w): continue
            S,wasl=syl(w,first,j==len(ws)-1 and stop)
            if wasl and lo:
                L=letters(w); art=L[1][0]=='ل' and L[1][1] in('',SU) and not(L[2][0]=='ل' and DG in L[2][1])
                # shorten a long vowel, or add the helping vowel, before joining
                for O,short in((lo,{'ā':'a','ī':'i','ū':'u'}),(to,{'ா':'','ீ':'ி','ூ':'ு','ஆ':'அ'})):
                    p=O[-1]
                    if p[-1] in short: O[-1]=p[:-1]+short[p[-1]]
                pl=prevS[-1]
                if pl[1]=='':
                    lo[-1]+='i'; to[-1]=to[-1][:-1]+'ி' if to[-1].endswith('்') else to[-1]
                c0=S[0]
                lo[-1]+=lat([('ب','a'),c0])[2:] ; to[-1]+=tam([('ب','a'),c0])[1:] if c0[1]=='' else ''
                if c0[1]=='': S=S[1:]
                else: lo[-1]=lo[-1][:-len(lat([('ب','a'),c0])[2:])]
                sep=S[0:1] and True
                x,y=lat([('ب','')]+S)[1:],tam([('ب','')]+S)[2:]
                if art: lo[-1]+='-'+x; to.append(tam(S))
                else: lo[-1]+=x; to[-1]+=tam([('ب','')]+S)[2:]
            else:
                lo.append(lat(S));to.append(tam(S))
            prevS=S;first=False
    return ' '.join(lo).replace('-’','-'),' '.join(to)
if __name__=='__main__':
    for s in ['بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ، الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ، مَالِكِ يَوْمِ الدِّينِ، إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ، اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ، غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ وَلَا الضَّالِّينَ',
      'رَبِّ اغْفِرْ لِي وَلِوَالِدَيَّ','اللَّهُمَّ إِنِّي ظَلَمْتُ نَفْسِي ظُلْمًا كَثِيرًا، وَلاَ يَغْفِرُ الذُّنُوبَ إِلاَّ أَنْتَ، فَاغْفِرْ لِي مَغْفِرَةً مِنْ عِنْدِكَ، وَارْحَمْنِي، إِنَّكَ أَنْتَ الْغَفُورُ الرَّحِيمُ','لاَ حَوْلَ وَلاَ قُوَّةَ إِلاَّ بِاللَّهِ','رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ','بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا','قُلْ هُوَ اللَّهُ أَحَدٌ، اللَّهُ الصَّمَدُ','يَا حَىُّ يَا قَيُّومُ','أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَزَنِ','رَبِّ اشْرَحْ لِي صَدْرِي','رَبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا']:
        print(*run(clean(s)),sep='\n');print()
