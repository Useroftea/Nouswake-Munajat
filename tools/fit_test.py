"""Opens every screen at several phone widths, normal and grandma mode, and reports text that is cut off or runs off the screen.
Usage: python3 tools/fit_test.py [folder for pictures]"""
import sys,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1] if len(sys.argv)>1 else None
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT+'/app/src/main/assets'))
threading.Thread(target=srv.serve_forever,daemon=True).start()
CHECK=r"""()=>{const bad=new Set(),W=innerWidth;
const skip=e=>e.closest('.niches,.chips,svg,[hidden],.a');       // rows that scroll sideways, and the one-line Arabic preview
const page=document.querySelector('.pager')?document.querySelector('.pager').getBoundingClientRect().left:0;
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
while(w.nextNode()){const n=w.currentNode,e=n.parentElement;if(!n.data.trim()||!e.offsetParent&&getComputedStyle(e).position!='fixed'||skip(e)||e.closest('script,style,#petals,#toast,#tabs.off'))continue;
  const pg=e.closest('.page');if(pg&&Math.abs(pg.getBoundingClientRect().left)>5)continue;
  const g=document.createRange();g.selectNodeContents(n);
  for(const m of n.data.matchAll(/[^\s]+/g)){g.setStart(n,m.index);g.setEnd(n,m.index+m[0].length);const R=[...g.getClientRects()].filter(r=>r.width>1);if(R.length>1&&R[R.length-1].top>R[0].top+8&&!/[-\/–]/.test(m[0]))(window.split=window.split||{})[m[0]]=1}
  g.selectNodeContents(n);
  for(const r of g.getClientRects()){if(r.width&&(r.right>W+1||r.left<-1)){bad.add('off screen: '+(e.className||e.tagName)+' "'+n.data.trim().slice(0,30)+'"');break}
    for(let p=e;p&&p.id!='view'&&!p.classList.contains('scr')&&!p.classList.contains('page');p=p.parentElement){const s=getComputedStyle(p);
      if(s.overflowX!='visible'||s.overflowY!='visible'){const b=p.getBoundingClientRect();if(r.right>b.right+2||r.left<b.left-2||r.bottom>b.bottom+6||r.top<b.top-6){bad.add('cut off in '+(p.className||p.tagName)+': "'+n.data.trim().slice(0,30)+'"')}}}}
}
const T=[...document.querySelectorAll('#tabs button span:last-child')].map(e=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()});
for(let i=1;i<T.length;i++)if(T[i].left&&T[i].left<T[i-1].right+1)bad.add('tab labels touch: '+i);
return[...bad]}"""
SCREENS=[('hello',"stack=[{k:'hello'}]"),('home',"stack=[{k:'home'}]"),('all',"stack=[{k:'all'}]"),('search',"stack=[{k:'search'}]"),('favs',"S.favs=['zidni','ulfa'];stack=[{k:'favs'}]"),('no-favs',"S.favs=[];stack=[{k:'favs'}]"),('settings',"stack=[{k:'set'}]")]
fail=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    for w in(320,360,393):
        for mode in('normal','english','grandma'):
            c=b.new_context(viewport=dict(width=w,height=780),device_scale_factor=1.25,is_mobile=True,has_touch=True,reduced_motion='reduce');g=c.new_page()
            g.add_init_script("window.Native=new Proxy({version:()=>'1.0.0',newest:()=>{}},{get:(t,k)=>t[k]||(()=>{})});if(!localStorage.munajat)localStorage.munajat=JSON.stringify({met:true,gran:%s,en:%s,upd:{day:Date.now(),v:'9.9.9',later:0}})"%(str(mode=='grandma').lower(),str(mode=='english').lower()))
            g.goto(f'http://127.0.0.1:{srv.server_port}/index.html');g.wait_for_timeout(500);g.evaluate('document.fonts.ready')
            def look(name):
                global fail
                g.wait_for_timeout(60);r=g.evaluate(CHECK)
                if r: fail+=len(r);print(w,mode,name,*r[:5],sep='\n    ' if len(r)>1 else ' | ')
            for n,js in SCREENS:
                g.evaluate(js+";SCREENS[cur().k](cur());tabs.classList.toggle('off',cur().k=='hello');paintTabs()");look(n)
                if OUT and w==360 and mode=='grandma': g.evaluate("(()=>{const s=document.querySelector('.scr');if(s)s.style.height='auto'})()");g.screenshot(path=f'{OUT}/fit-{n}.png')
            for k,i in g.evaluate("Object.entries(NOW).flatMap(([k,x])=>x[0].map(i=>[k,i]))"):       # every dua the home arch can show
                g.evaluate("([k,i])=>{window.nowList=()=>[i];window.period=()=>k;stack=[{k:'home'}];SCREENS.home()}",[k,i]);look('arch '+k+' '+i)
                r=g.evaluate("(()=>{const m=document.querySelector('.hero').getBoundingClientRect(),a=m.width<480?.17:.2,o=[];for(const e of document.querySelectorAll('.hero .in>*')){const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect();if(b.width&&(b.left<m.left+m.width*a||b.right>m.right-m.width*a||b.top<m.top+m.height*.2||b.bottom>m.bottom+1))o.push(e.tagName+' '+Math.round(b.left)+'-'+Math.round(b.right)+' '+Math.round(b.top-m.top)+'-'+Math.round(b.bottom-m.top)+' of '+Math.round(m.width)+'x'+Math.round(m.height))}return o})()")
                if r: fail+=len(r);print(w,mode,'arch, touches the stones:',i,*r)
            g.evaluate("said='இணைய இணைப்பு கிடைக்கவில்லை. இணையத்தை இயக்கிவிட்டு மீண்டும் முயலுங்கள்.';S.upd.v='';again()");look('settings, no connection');g.evaluate("S.upd.v='9.9.9'")
            for k in g.evaluate("D.cats.map(c=>c[0])"): g.evaluate("k=>{stack=[{k:'home'},{k:'list',cat:k}];SCREENS.list(cur())}",k);look('list '+k)
            for k in g.evaluate("D.groups.map(c=>c[0])"): g.evaluate("k=>{stack=[{k:'home'},{k:'list',grp:k}];SCREENS.list(cur())}",k);look('list '+k)
            for sz in(1,1.7):                                      # every dua, at normal and largest text
                g.evaluate("z=>{S.sz=z;look();tabs.classList.add('off')}",sz)
                r=g.evaluate("ck=>{const f=eval(ck),out=[];for(const d of D.duas){stack=[{k:'home'},{k:'read',ids:[d.id],at:0}];SCREENS.read(cur());const r=f();if(r.length)out.push(d.id+' '+r.join('; '))}return out}",CHECK)
                sp=g.evaluate('(()=>{const k=Object.keys(window.split||{});window.split={};return k})()');sp and print(w,mode,'text size',sz,'-',len(sp),'long words broken over two lines, such as',*sp[:6])
                if r: fail+=len(r);print(w,mode,'reader',sz,len(r),'duas:',*r[:6],sep='\n    ')
            g.evaluate("sheet(`<h2>துஆ எழுத்து அளவு${en(' Text size')}</h2>${sizer()}`)");look('text size sheet');g.evaluate('shut();voiceMissing()');look('voice sheet')
            c.close()
    b.close()
print('PROBLEMS' if fail else 'everything fits',fail or '');sys.exit(bool(fail))
