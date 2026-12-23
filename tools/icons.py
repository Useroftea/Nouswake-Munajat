"""Collects the Lucide icons (ISC licence) the app uses into one small file."""
import re,sys,os
SRC=sys.argv[1]
M=dict(anxiety='waves',sadness='cloud-rain',fear='eye',anger='flame',lonely='user-round',hardship='mountain',patience='hourglass',repent='undo-2',gratitude='smile',envy='heart-crack',lazy='battery-low',
morning='sunrise',evening='sunset',sleep='bed',wake='alarm-clock',food='utensils',home='house',clothes='shirt',toilet='toilet',travel='car',people='users-round',rain='cloud-sun-rain',wudu='droplets',night='moon-star',fasting='soup',salawat='flower-2',
parents='hand-heart',children='baby',marriage='gem',sick='thermometer',pain='bandage',oldage='glasses',loss='leaf',rizq='wheat',debt='hand-coins',work='briefcase',knowledge='book-open',decision='signpost',oppression='scale',protection='shield-check',trust='anchor',heart='heart-pulse',guidance='compass',deeds='star',goodend='tree-palm',jannah='door-open',all='layers',
_home='house',_search='search',_fav='heart',_set='sliders-horizontal',_back='chevron-left',_next='chevron-right',_play='volume-2',_stop='square',_share='share-2',_x='x',_check='check',_book='book-marked',_type='a-large-small',_plus='plus',_minus='minus')
OWN=dict(prayer='<path d="M5 21V10a7 7 0 0 1 14 0v11z"/><path d="M9 21v-9a3 3 0 0 1 6 0v9"/>',
mosque='<path d="M4 21v-8h16v8"/><path d="M6 13c0-4 6-5 6-9 0 4 6 5 6 9"/><path d="M10 21v-3a2 2 0 0 1 4 0v3"/><path d="M3 21h18"/>',
hajj='<path d="M4 7l8-3 8 3v11l-8 3-8-3z"/><path d="M4 10l8 3 8-3"/><path d="M12 13v8"/>',
afterprayer='<circle cx="12" cy="4" r="1.6"/><circle cx="17" cy="6.5" r="1.6"/><circle cx="19" cy="11.5" r="1.6"/><circle cx="16.5" cy="16" r="1.6"/><circle cx="7.500" cy="16" r="1.6"/><circle cx="5" cy="11.500" r="1.6"/><circle cx="7" cy="6.500" r="1.6"/><path d="M12 17v5M10 20l2 2 2-2"/>')
out={}
for k,f in M.items():
    s=open(f'{SRC}/{f}.svg').read()
    out[k]=re.sub(r'\s+',' ',re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1)).strip()
out.update(OWN)
import json
open('app/src/main/assets/icons.js','w').write('window.ICONS='+json.dumps(out,separators=(',',':'))+';\n')
print(len(out),'icons')
