import json,re,zlib,collections,unicodedata
from common import norm
R=json.load(open('raw.json')); W=json.load(open('wiki.json'))
ALI={'bravestarrpart2':'bravestarr2','cachmoneygeld':'cashmoneygeld','aussendienst':'aussendiest'}
def nt(s):
    s=re.sub(r'\s*-\s*(Single|EP)$','',s,flags=re.I)
    s=re.sub(r'\s*[\(\[](feat|ft|prod|with|mit)[^\)\]]*[\)\]]','',s,flags=re.I)
    s=re.sub(r'\s*\((Extended Version|Explicit|Deluxe[^)]*)\)','',s,flags=re.I)
    k=norm(s.replace('$','s')); return ALI.get(k,k)
def feats(title):
    m=re.search(r'[\(\[](?:feat\.?|ft\.?|featuring|mit|with)\s+([^\)\]]+)[\)\]]',title,re.I)
    if not m: return []
    return [x.strip() for x in re.split(r'\s*(?:,|&| x | und | and )\s*',m.group(1)) if x.strip()]
SELF={'money boy','why sl know plug','ysl know plug','moneyboy'}
dz=[]
for a in R['dz']['albums']:
    f=R['dz']['full'].get(str(a['id'])) or {}
    tr=[{'t':re.sub(r'\s*[\(\[](feat|ft)[^\)\]]*[\)\]]','',x['title'],flags=re.I),'n':i+1,'d':1,'ms':x['duration']*1000,'f':[n for n in feats(x['title'])+([x['artist']['name']] if x['artist']['name'].lower() not in SELF else []) if n.lower() not in SELF]} for i,x in enumerate((f.get('tracks') or {}).get('data',[]))]
    dz.append(dict(k=nt(a['title']),title=re.sub(r'\s*-\s*(Single|EP)$','',a['title']),date=a.get('release_date',''),rt=a['record_type'],cover=a.get('cover_big') or a.get('cover_medium'),fans=f.get('fans',0),id=a['id'],label=f.get('label',''),tracks=tr,artist=(f.get('artist') or {}).get('name','Money Boy')))
it=[]
for a in R['it']['albums']:
    tl=sorted(R['it']['tracks'].get(str(a['collectionId']),[]),key=lambda x:(x.get('discNumber',1),x.get('trackNumber',0)))
    tr=[{'t':re.sub(r'\s*[\(\[](feat|ft)[^\)\]]*[\)\]]','',x['trackName'],flags=re.I),'n':x.get('trackNumber',0),'d':x.get('discNumber',1),'ms':x.get('trackTimeMillis',0),'f':[n for n in feats(x['trackName']) if n.lower() not in SELF]} for x in tl]
    it.append(dict(k=nt(a['collectionName']),title=re.sub(r'\s*-\s*(Single|EP)$','',a['collectionName']),date=a.get('releaseDate','')[:10],tc=a.get('trackCount',0),art=a.get('artworkUrl100'),url=a['collectionViewUrl'].split('?')[0],tracks=tr,artist=a['artistName'],single=a['collectionName'].endswith('- Single'),ep=a['collectionName'].endswith('- EP')))
mb=[]
for g in R['mb']['rgs']:
    sec=g.get('secondary-types',[])
    typ='Mixtape' if 'Mixtape/Street' in sec and g.get('primary-type')=='Album' else 'Kompilation' if 'Compilation' in sec else {'Album':'Album','EP':'EP','Single':'Single'}.get(g.get('primary-type'),'Album')
    r=g.get('rating') or {}
    mb.append(dict(k=nt(g['title']),title=g['title'],date=g.get('first-release-date',''),typ=typ,rg=g['id'],genres=[x['name'] for x in sorted(g.get('genres',[]),key=lambda x:-x.get('count',0))],r=[r['value'],r['votes-count']] if r.get('votes-count') else None))
used={'dz':set(),'it':set(),'mb':set()}
def find(lst,key,src,k,year=None,typ=None):
    c=[(i,x) for i,x in enumerate(lst) if x['k']==k and i not in used[src]]
    if not c: return None
    if year: c.sort(key=lambda ix:abs(int((ix[1]['date'] or '0')[:4] or 0)-year))
    used[src].add(c[0][0]); return c[0][1]
albums=[]
def mk(title,year,typ,label='',note='',chart=None,wiki=False):
    k=nt(title.split(' / ')[0])
    alt=nt(title.split(' / ')[1]) if ' / ' in title else None
    d=find(dz,'k','dz',k,year) or (alt and find(dz,'k','dz',alt,year))
    i=find(it,'k','it',k,year) or (alt and find(it,'k','it',alt,year))
    m=find(mb,'k','mb',k,year) or (alt and find(mb,'k','mb',alt,year))
    k2=nt(re.sub(r'\s*\(.*?\)','',title))
    if k2!=k:
        d=d or find(dz,'k','dz',k2,year); i=i or find(it,'k','it',k2,year); m=m or find(mb,'k','mb',k2,year)
    return dict(title=title,year=year,type=typ,label=label,note=note,chart=chart,wiki=wiki,dz=d,it=i,mb=m)
for w in W: albums.append(mk(w['title'],w['year'],w['type'],w['label'],w['note'],w.get('chart'),True))
# extras not in Wikipedia
for src,lst in (('dz',dz),('it',it),('mb',mb)):
    for i,x in enumerate(lst):
        if i in used[src]: continue
        y=int((x['date'] or '0')[:4] or 0)
        if src=='dz': typ={'single':'Single','ep':'EP','compile':'Kompilation'}.get(x['rt'],'Album' if len(x['tracks'])>=7 else 'EP')
        elif src=='it': typ='Single' if x['single'] else 'EP' if x['ep'] or x['tc']<7 else 'Album'
        else: typ=x['typ']
        used[src].add(i)
        ex=next((r for r in albums if nt(r['title'])==x['k'] and r[src] is None and (r['type']==typ or r['wiki'])),None)
        if ex: ex[src]=x; continue
        if src=='mb' and x['title'] in ('Money red','BADDIE'): continue
        rec=dict(title=x['title'],year=y,type=typ,label='',note='',chart=None,wiki=False,dz=None,it=None,mb=None); rec[src]=x
        if src=='dz':
            j=find(it,'k','it',x['k'],y); rec['it']=j
            m=find(mb,'k','mb',x['k'],y); rec['mb']=m
        elif src=='it':
            m=find(mb,'k','mb',x['k'],y); rec['mb']=m
        albums.append(rec)
out=[]
for a in albums:
    d,i,m=a['dz'],a['it'],a['mb']
    tracks=(d and d['tracks']) or (i and i['tracks']) or []
    artist=(i and i['artist']) or (d and d['artist']) or 'Money Boy'
    disp='Why SL Know Plug' if 'why sl' in artist.lower() or 'Why SL' in a['note'] else 'Money Boy'
    if re.search(r'feat\.[^)]*Money Boy',a['title'],re.I) and artist.lower() not in SELF:
        a['type']='Feature'; disp=artist; a['title']=re.sub(r'\s*\(feat\.[^)]*\)','',a['title'])
    sid=(f"d{d['id']}" if d else f"i{i['url'].rsplit('id',1)[-1]}" if i else f"m{m['rg'][:8]}" if m else 'w'+re.sub(r'[^a-z0-9]+','-',norm(a['title']))+str(a['year']))
    yrs=[a['year']] if a['wiki'] else []
    for x in (d,i,m):
        if x and (x.get('date') or '')[:4].isdigit(): yrs.append(int(x['date'][:4]))
    year=a['year'] if a['wiki'] else min(yrs) if yrs else a['year']
    rec={'id':sid,'title':a['title'],'artist':disp,'artists':[disp] if a['type']!='Feature' else [disp,'Money Boy'],'year':year,'type':a['type'],'land':'AT','label':a['label'] or (d and d['label']) or '',
         'genres':['Cloud Rap','Trap','Comedy Rap'],'producers':[],'guests':list(dict.fromkeys(n for t in tracks for n in t['f'])),'note':a['note'],
         'apple':i['url'] if i else '','src':'itunes' if (i or d) else 'mb','tracks':tracks}
    if m: rec['mb']=m['rg']; rec['_mbg']=m['genres']; rec['r']=m['r']
    if d: rec['dz']=d['id']; rec['fans']=d['fans']; rec['_dzc']=d['cover']
    if i: rec['_itc']=i['art']
    if a['chart']: rec['chart']=a['chart']
    rec['wiki']=a['wiki']
    srcs=[s for s,x in (('Wikipedia',a['wiki']),('Deezer',d),('iTunes',i),('MusicBrainz',m)) if x]
    rec['srcs']=srcs
    out.append(rec)
# drop exact duplicates by id and reissues of a Wikipedia entry
seen=set();res=[]
wk={(nt(r['title']),r['type']) for r in out if r['wiki']}
for r in out:
    if r['id'] in seen: continue
    if not r['wiki'] and (nt(r['title']),r['type']) in wk: continue
    seen.add(r['id']);res.append(r)
json.dump(res,open('albums.json','w'),ensure_ascii=False)
print(len(res),collections.Counter(r['type'] for r in res),collections.Counter(tuple(r['srcs']) for r in res).most_common(8))
print('wiki unmatched',[(r['title'],r['type']) for r in res if r['srcs']==['Wikipedia']][:60])
