"""Drives the offline screens in Chromium with a phone-sized window. Usage: python3 tools/ui_test.py [folder for pictures]"""
import sys,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1] if len(sys.argv)>1 else None
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT+'/app/src/main/assets'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/index.html'
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    c=b.new_context(viewport=dict(width=393,height=851),device_scale_factor=1.5,has_touch=True,is_mobile=True);g=c.new_page()
    g.on('pageerror',lambda e:errs.append(str(e)));g.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    n=[0]
    def pic(name):
        if OUT: g.wait_for_timeout(1500);g.screenshot(path=f'{OUT}/{n[0]:02d}-{name}.png');n[0]+=1
    def wide(): 
        w=g.evaluate("(()=>{const o=[];document.querySelectorAll('#view *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>innerWidth+2&&!e.closest('.niches,.chips,.pager,svg,.a'))o.push(e.className+':'+Math.round(r.right))});return o.slice(0,4)})()")
        assert not w,('runs off the screen',w)
    g.goto(URL);pic('hello')
    g.click('[data-hello="0"]');g.wait_for_timeout(700);pic('home');wide()
    g.evaluate("document.querySelector('.scr').scrollTo(0,760)");pic('home-lower')
    g.evaluate("document.querySelector('.scr').scrollTo(0,0)")
    g.click('[data-cat=anxiety]');g.wait_for_timeout(700);pic('worry');wide()
    g.click('[data-f=nisa]');g.wait_for_timeout(300);assert g.locator('.row').count()>1
    g.click('[data-f=""]');g.click('.row >> nth=1');g.wait_for_timeout(700);pic('reader');wide()
    g.click('[data-fav]');g.wait_for_timeout(200)
    g.evaluate("document.querySelector('.page:nth-child(2)').scrollTo(0,9999)");pic('reader-source')
    g.evaluate("(()=>{const p=document.querySelector('.pager');p.scrollLeft=p.clientWidth*2})()");g.wait_for_timeout(500)
    assert g.inner_text('.rbar .n').startswith('3 /'),g.inner_text('.rbar .n')
    assert g.evaluate('munajatBack()') is True;g.wait_for_timeout(500);assert g.locator('.row').count()>5
    g.click('[data-tab=favs]');g.wait_for_timeout(600);assert g.locator('.row').count()==1;pic('favourites')
    g.click('#tabs [data-tab=search]');g.wait_for_timeout(700)
    want={'stress':'hamm','travel':'riding','Yunus':'yunus','jonah':'yunus','hasbunallah':'hasbuna','rabbi zidni ilma':'zidni','கடன்':'debt','கவலை':'hamm','bukhari 6306':'sayyid','ஃபாத்திமா':'fatima','grandma':'oldage','aytul kursi':'kursi','ayatul kursi':'kursi','رب زدني':'zidni','istikhara':'istikhara','exam':'ilm','anxeity':'hamm','mother':'parents','shafii':'shafii_dead','toilet':'toilet_in','kavalai':'hamm','laylatul qadr':'afuw','umm salamah':'ummsalama','allahumma inni as aluka ilman':'ilm','sick':'shifa'}
    for q,w in want.items():
        r=g.evaluate("q=>findDuas(q).map(d=>d.id)",q);k=r.index(w) if w in r else -1
        print(f'{q:32} {len(r):3} results, {w} at {k}');assert k>=0,(q,r[:5])
    g.fill('#q','stress');g.wait_for_timeout(300);pic('search')
    g.fill('#q','zzzzqq');g.wait_for_timeout(300);assert g.locator('.none').count()==1
    g.click('#tabs [data-tab=set]');g.wait_for_timeout(600);pic('settings');wide()
    g.click('[data-sw=en]');g.wait_for_timeout(200);pic('settings-english')
    for t in ['dawn','garden','night']:
        g.click(f'[data-theme-set={t}]');g.wait_for_timeout(200);g.click('#tabs [data-tab=home]');g.wait_for_timeout(700);pic('home-'+t);wide();g.click('#tabs [data-tab=set]');g.wait_for_timeout(500)
    g.click('#tabs [data-tab=home]');g.wait_for_timeout(600);g.click('.niche >> nth=2');g.wait_for_timeout(600);g.click('.row >> nth=2');g.wait_for_timeout(700);pic('reader-night-english');g.evaluate('munajatBack()');g.wait_for_timeout(500)
    g.click('#tabs [data-tab=set]');g.wait_for_timeout(500);g.click('[data-theme-set=red]');g.wait_for_timeout(200)
    g.click('[data-sw=gran]');g.wait_for_timeout(900);pic('grandma-on')
    g.click('#tabs [data-tab=home]');g.wait_for_timeout(700);pic('grandma-home');wide()
    g.evaluate("document.querySelector('.scr').scrollTo(0,560)");pic('grandma-home-lower')
    g.click('.tiles [data-cat=pain]');g.wait_for_timeout(700);pic('grandma-list');wide();g.click('[data-dua=pain]');g.wait_for_timeout(700)
    for i in range(7): g.click('.page [data-count]') if g.locator('.page [data-count]').count()==1 else g.locator('.page [data-count]').first.click()
    pic('grandma-reader');wide();g.click('[data-step="1"]');g.wait_for_timeout(800)
    # every dua must draw without error
    bad=g.evaluate("D.duas.filter(d=>{const h=pageHtml(d);return /undefined|NaN/.test(h)}).map(d=>d.id)");assert not bad,bad
    # saved choices survive a restart
    g.reload();g.wait_for_timeout(600);assert g.evaluate("S.gran&&S.favs.length==1")
    # new versions, with a stand-in for the Android side
    def phone(newest,start='{}'):
        c=b.new_context(viewport=dict(width=393,height=851),device_scale_factor=1.5,has_touch=True,is_mobile=True);g=c.new_page()
        g.on('pageerror',lambda e:errs.append(str(e)))
        g.add_init_script("window.asks=0;window.got='';window.Native=new Proxy({version:()=>'1.9.0',newest:()=>{asks++;setTimeout(()=>newestIs('%s'),50)},getNew:v=>{got=v}},{get:(t,k)=>t[k]||(()=>{})});if(!localStorage.munajat)localStorage.munajat=JSON.stringify(%s)"%(newest,start))
        g.goto(URL);g.wait_for_timeout(900);return g
    g=phone('1.10.0','{met:true}');assert g.locator('.upd').count()==1;pic('new-version');wide()
    g.click('[data-getnew]');assert g.evaluate('got')=='1.10.0'
    g.reload();g.wait_for_timeout(900);assert g.evaluate('asks')==0 and g.locator('.upd').count()==1   # asks once a day, still tells
    g.click('[data-later]');assert g.locator('.upd').count()==0
    g.click('#tabs [data-tab=set]');g.wait_for_timeout(700);g.locator('[data-getnew]').scroll_into_view_if_needed();pic('new-version-settings');wide()
    g=phone('1.10.0','{met:true,gran:true}');assert g.locator('.upd').count()==1;pic('new-version-grandma');wide()
    g=phone('1.9.0','{met:true}');assert g.locator('.upd').count()==0
    g.click('#tabs [data-tab=set]');g.wait_for_timeout(700);g.click('[data-seek]');g.wait_for_timeout(400);assert 'உங்களிடம்' in g.inner_text('#said');pic('up-to-date')
    for reply,words,day in [('','இணைய இணைப்பு',False),('busy','முடியவில்லை',False),('none','எதுவும் இல்லை',True)]:   # each answer has its own message
        g=phone(reply,'{met:true}');assert g.locator('.upd').count()==0 and bool(g.evaluate('S.upd.day'))==day
        g.click('#tabs [data-tab=set]');g.wait_for_timeout(700);g.click('[data-seek]');g.wait_for_timeout(400);assert words in g.inner_text('#said'),(reply,g.inner_text('#said'));wide()
    g=phone('none','{met:true,favs:["zidni"]}');assert g.locator('.upd').count()==0 and g.evaluate('S.favs.length')==1
    b.close()
assert not errs,errs
print('all screens fine')
