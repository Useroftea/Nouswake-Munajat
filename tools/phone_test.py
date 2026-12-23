"""Installs the APK on a connected phone or emulator, taps through it and saves pictures.
Usage: python3 tools/phone_test.py app.apk folder"""
import subprocess,sys,time,re,os
APK,OUT=sys.argv[1:3];os.makedirs(OUT,exist_ok=True)
PK='io.nouswake.munajat'
def adb(*a,**k): return subprocess.run(['adb',*a],capture_output=True,timeout=420,**k).stdout
def pic(n): time.sleep(2);open(f'{OUT}/{n}.png','wb').write(adb('exec-out','screencap','-p'))
def dump():
    adb('shell','uiautomator','dump','/sdcard/u.xml');return adb('exec-out','cat','/sdcard/u.xml').decode('utf8','replace')
def tap(text,tries=8):
    for _ in range(tries):
        for m in re.finditer(r'<node[^>]*?(?:text|content-desc)="([^"]*)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',dump()):
            t,a,b,c,d=m.groups();a,b,c,d=map(int,(a,b,c,d))
            if text in t and c>a and d>b: adb('shell','input','tap',str((a+c)//2),str((b+d)//2));time.sleep(1.5);return
        time.sleep(2)
    pic('stuck');raise SystemExit(f'could not find {text}')
print(adb('install','-r',APK).decode());adb('logcat','-c')
adb('shell','am','start','-W','-n',PK+'/.MainActivity');time.sleep(8);pic('1-hello')
tap('எனக்காக');pic('2-home')
tap('கவலை, மனஅழுத்தம்');pic('3-list')
tap('அல்லாஹ்வே எனக்குப்');pic('4-reader')
tap('பிடிக்கும்');adb('shell','input','swipe','900','1000','150','1000','180');pic('5-swiped')
adb('shell','input','keyevent','4');time.sleep(1);adb('shell','input','keyevent','4');time.sleep(1);pic('6-back-home')
tap('பாட்டி');pic('7-grandma')
adb('shell','am','force-stop',PK);adb('shell','am','start','-W','-n',PK+'/.MainActivity');time.sleep(5)
tap('பிடித்தவை');pic('8-favourites-after-restart')
s=dump();assert 'அல்லாஹ்வே எனக்குப்' in s,'favourite was lost'
log=adb('logcat','-d').decode('utf8','replace')
open(f'{OUT}/log.txt','w').write('\n'.join(l for l in log.splitlines() if 'chromium' in l or 'AndroidRuntime' in l or 'munajat' in l))
assert 'FATAL EXCEPTION' not in log,'the app crashed'
bad=[l for l in log.splitlines() if 'Uncaught' in l and 'chromium' in l];assert not bad,bad
assert adb('shell','pidof',PK).strip(),'the app is not running'
print('works on the phone')
