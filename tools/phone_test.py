"""Installs the APK on a connected phone or emulator, taps through it and saves pictures.
Usage: python3 tools/phone_test.py app.apk folder [release.apk]"""
import subprocess,sys,time,re,os
APK,OUT=sys.argv[1:3];OWN=sys.argv[3] if len(sys.argv)>3 else None;os.makedirs(OUT,exist_ok=True)
PK='io.nouswake.munajat'
def adb(*a,**k): return subprocess.run(['adb',*a],capture_output=True,timeout=420,**k).stdout
def pic(n): time.sleep(2);open(f'{OUT}/{n}.png','wb').write(adb('exec-out','screencap','-p'))
def dump():
    adb('shell','uiautomator','dump','/sdcard/u.xml');return adb('exec-out','cat','/sdcard/u.xml').decode('utf8','replace')
def tap(text,tries=8):
    for _ in range(tries):
        page=dump()
        if "isn't responding" in page and text!='Wait' and text!='Close app': tap('Close app',2);continue   # an emulator helper, not this app
        for m in re.finditer(r'<node[^>]*?(?:text|content-desc)="([^"]*)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',page):
            t,a,b,c,d=m.groups();a,b,c,d=map(int,(a,b,c,d))
            if text in t and c>a and d>b: adb('shell','input','tap',str((a+c)//2),str((b+d)//2));time.sleep(1.5);return
        time.sleep(2)
    open(f'{OUT}/stuck.xml','w').write(dump());pic('stuck');raise SystemExit(f'could not find {text}')
print(adb('install','-r',APK).decode());adb('logcat','-c');time.sleep(20)
adb('shell','am','start','-W','-n',PK+'/.MainActivity');time.sleep(8);'isn' in dump() and tap('Close app',1) if "isn't responding" in dump() else None;pic('1-hello')
tap('எனக்காக')
# the debug copy looks at another project's releases, so this proves the check works over a real connection
for k in range(30):
    if 'புதிய பதிப்பு வந்துள்ளது' in dump(): break
    if k%10==9: adb('shell','input','keyevent','3');time.sleep(3);adb('shell','am','start','-W','-n',PK+'/.MainActivity')   # reopening asks again, for emulators that get online late
    time.sleep(2)
else: pic('no-update-card');raise SystemExit('the new version card did not appear')
pic('2-new-version');tap('பின்னர்');pic('2-home')
tap('கவலை, மனஅழுத்தம்');pic('3-list')
tap('அல்லாஹ்வே எனக்குப்');pic('4-reader')
tap('பிடிக்கும்');adb('shell','input','swipe','900','1000','150','1000','180');pic('5-swiped')
adb('shell','input','keyevent','4');time.sleep(1);adb('shell','input','keyevent','4');time.sleep(1);pic('6-back-home')
tap('பாட்டி');pic('7-grandma')
adb('shell','am','force-stop',PK);adb('shell','am','start','-W','-n',PK+'/.MainActivity');time.sleep(5)
tap('பிடித்தவை');pic('8-favourites-after-restart')
for _ in range(10):
    s=dump()
    if 'அல்லாஹ்வே எனக்குப்' in s: break
    time.sleep(2)
else: raise SystemExit('favourite was lost')
tap('அல்லாஹ்வே எனக்குப்');tap('பொருள் கேட்க');pic('9-listen')
s=dump();print('listen:','reading aloud' if 'நிறுத்து' in s else 'asks for a Tamil voice' if 'தமிழ்க் குரல்' in s else 'finished or silent')
log=adb('logcat','-d').decode('utf8','replace')
open(f'{OUT}/log.txt','w').write('\n'.join(l for l in log.splitlines() if 'chromium' in l or 'AndroidRuntime' in l or 'munajat' in l))
assert not re.search(r'FATAL EXCEPTION[^\n]*\n[^\n]*Process: '+re.escape(PK),log),'the app crashed'   # only this app, not the test tools
bad=[l for l in log.splitlines() if 'Uncaught' in l and 'chromium' in l];assert not bad,bad
assert adb('shell','pidof',PK).strip(),'the app is not running'
if OWN:   # the release copy asks the app's own repository: whatever it answers, it must not blame the connection
    adb('uninstall',PK);print(adb('install',OWN).decode());adb('shell','am','start','-W','-n',PK+'/.MainActivity');time.sleep(6)
    tap('எனக்காக');tap('அமைப்பு')
    for _ in range(9): adb('shell','input','swipe','500','1500','500','500','250');time.sleep(.6)
    time.sleep(1)
    if re.search(r'text="இப்போது பார்[^>]*bounds="\[0,0\]\[0,0\]"',dump()):   # some emulators report no positions after a scroll
        w,h=map(int,re.search(r'(\d+)x(\d+)',adb('shell','wm','size').decode()).groups());adb('shell','input','tap',str(int(w*.23)),str(int(h*.657)))
    else: tap('இப்போது பார்')
    time.sleep(10);s=dump();pic('10-update-check')
    if 'பார்க்கிறது' in s: time.sleep(15);s=dump()
    k=[w for w in ('எதுவும் இல்லை','உங்களிடம் புதிய பதிப்பே','பதிவிறக்கு') if w in s];print('own repository says:',k);assert k,'the update check gave no proper answer'
print('works on the phone')
