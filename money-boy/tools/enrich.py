import json,os,time,urllib.request,urllib.error,urllib.parse,zlib,io,re,sys
from PIL import Image
A=json.load(open('albums.json'))
C=json.load(open('enrich.json')) if os.path.exists('enrich.json') else {'tracks':{},'caa':{}}
UA={'User-Agent':'DeutschrapArchiv/1.0 (fan archive)'}
def get(u,ua=True,sl=1.3):
    for k in range(6):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA if ua else {}),timeout=30)); time.sleep(sl); return r
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(5*(k+1))
        except Exception as e: time.sleep(5*(k+1))
for a in A:
    if a['tracks'] or not a.get('mb') or a['mb'] in C['tracks']: continue
    b=get('https://musicbrainz.org/ws/2/release?'+urllib.parse.urlencode({'release-group':a['mb'],'inc':'recordings+artist-credits+labels','limit':5,'fmt':'json'}))
    tl=[];lab=''
    if b and b.get('releases'):
        rel=max(b['releases'],key=lambda r:sum(len(m.get('tracks',[])) for m in r.get('media',[])))
        lab=(rel.get('label-info') or [{}])[0].get('label',{}).get('name','') if rel.get('label-info') else ''
        for di,m in enumerate(rel.get('media',[])):
            for t in m.get('tracks',[]):
                ac=t.get('artist-credit') or []
                fs=[c['name'] for c in ac if c['name'].lower() not in ('money boy','why sl know plug')]
                tl.append({'t':t['title'],'n':t.get('position',0),'d':di+1,'ms':t.get('length') or 0,'f':fs})
    C['tracks'][a['mb']]={'tracks':tl,'label':lab}
    json.dump(C,open('enrich.json','w'))
print('mb tracklists',len(C['tracks']))
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
op=urllib.request.build_opener(NR)
os.makedirs('out/covers',exist_ok=True)
n=0
for a in A:
    cid=9000000000000+zlib.crc32(a['id'].encode()); p=f'out/covers/{cid}.jpg'
    if os.path.exists(p): continue
    urls=[]
    if a.get('_dzc'): urls.append(a['_dzc'])
    if a.get('_itc'): urls.append(a['_itc'].replace('100x100bb','300x300bb'))
    if a.get('mb'):
        if a['mb'] not in C['caa']:
            try: op.open(urllib.request.Request(f"https://coverartarchive.org/release-group/{a['mb']}",headers=UA),timeout=30); C['caa'][a['mb']]=None
            except urllib.error.HTTPError as e:
                m=re.search(r'mbid-([0-9a-f-]{36})',e.headers.get('Location') or '')
                C['caa'][a['mb']]=m.group(1) if m else None
            except Exception: pass
        if C['caa'].get(a['mb']): urls.append(f"https://archive.org/services/img/mbid-{C['caa'][a['mb']]}")
    for u in urls:
        try:
            raw=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
            im=Image.open(io.BytesIO(raw)).convert('RGB'); w,h=im.size; m=min(w,h)
            im.crop(((w-m)//2,(h-m)//2,(w-m)//2+m,(h-m)//2+m)).resize((240,240),Image.LANCZOS).save(p,quality=85); n+=1; break
        except Exception as e: print('x',u[:80],e,file=sys.stderr)
json.dump(C,open('enrich.json','w'))
print('covers new',n,'total',len(os.listdir('out/covers')))
