import json,time,urllib.request,urllib.parse,os,sys
UA={'User-Agent':'DeutschrapArchiv/1.0 (fan archive)'}
def get(u,ua=False,sl=0.15):
    for k in range(6):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA if ua else {}),timeout=30)); time.sleep(sl)
            if isinstance(d,dict) and d.get('error') and d['error'].get('code')==4: time.sleep(5); continue
            return d
        except Exception as e: print('ERR',e,u[:80],file=sys.stderr); time.sleep(4*(k+1))
R=json.load(open('raw.json')) if os.path.exists('raw.json') else {}
# Deezer
if 'dz' not in R:
    al=[];u='https://api.deezer.com/artist/1041350/albums?limit=100'
    while u:
        d=get(u); al+=d['data']; u=d.get('next')
    R['dz']={'albums':al,'full':{}}
    R['dzartist']=get('https://api.deezer.com/artist/1041350')
for a in R['dz']['albums']:
    k=str(a['id'])
    if k in R['dz']['full']: continue
    R['dz']['full'][k]=get(f'https://api.deezer.com/album/{k}')
json.dump(R,open('raw.json','w'))
print('deezer',len(R['dz']['albums']))
# iTunes
if 'it' not in R:
    res=get('https://itunes.apple.com/lookup?id=1390390189&entity=album&limit=200&country=at',sl=1.2)['results']
    R['it']={'albums':[x for x in res if x.get('wrapperType')=='collection'],'tracks':{}}
for a in R['it']['albums']:
    k=str(a['collectionId'])
    if k in R['it']['tracks']: continue
    r=get(f'https://itunes.apple.com/lookup?id={k}&entity=song&country=at',sl=1.2)
    R['it']['tracks'][k]=[x for x in (r or {}).get('results',[]) if x.get('wrapperType')=='track']
    json.dump(R,open('raw.json','w'))
print('itunes',len(R['it']['albums']))
# MusicBrainz release groups (fresh, all types, with genres+ratings)
if 'mb' not in R:
    rgs=[];off=0
    while True:
        b=get('https://musicbrainz.org/ws/2/release-group?'+urllib.parse.urlencode({'artist':'eb989393-cd48-445f-9540-8bf0674a2507','limit':100,'offset':off,'inc':'artist-credits+genres+ratings','fmt':'json'}),True,1.3)
        rgs+=b['release-groups']; off+=100
        if off>=b['release-group-count']: break
    R['mb']={'rgs':rgs,'rel':{}}
    json.dump(R,open('raw.json','w'))
print('mb',len(R['mb']['rgs']))
