import json,zlib,re,unicodedata,math,collections
A=json.load(open('albums.json')); C=json.load(open('enrich.json'))
SKIP={'hip hop','rap','german hip hop','hip-hop','deutschrap','pop','austrian hip hop'}
def gname(n): return ' '.join(w.capitalize() for w in n.split(' '))
for a in A:
    if not a['tracks'] and a.get('mb') in C['tracks']:
        a['tracks']=C['tracks'][a['mb']]['tracks']; a['label']=a['label'] or C['tracks'][a['mb']]['label']
        a['guests']=list(dict.fromkeys(n for t in a['tracks'] for n in t['f']))
    a['_cid']=9000000000000+zlib.crc32(a['id'].encode())
    g=['Cloud Rap']
    for x in [gname(n) for n in a.pop('_mbg',[]) if n not in SKIP]+['Trap','Swag Rap','Comedy Rap']:
        if x not in g: g.append(x)
    a['genres']=g[:5]
    if a.get('chart'): a['note']=(a['note']+' ').strip()
    for k in ('_dzc','_itc'): a.pop(k,None)
    if a['src']!='itunes': a['note']=(a['note']+'. ' if a['note'] else '')+('Kostenloses Mixtape, nicht bei Streamingdiensten.' if a['type']=='Mixtape' else 'Nicht bei Streamingdiensten gefunden.')
AR={}
def ar(n):
    if n not in AR:
        slug=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.lower()).encode('ascii','ignore').decode()).strip('-') or 'x'
        AR[n]={'name':n,'slug':slug,'land':'AT' if n in ('Money Boy','Why SL Know Plug') else '','main':[],'feats':[],'prod':[],'apple':'https://music.apple.com/at/artist/1390390189' if n=='Money Boy' else ''}
    return AR[n]
for a in A:
    for n in a['artists']: ar(n)['main'].append(a['id'])
    for t in a['tracks']:
        for n in t['f']: ar(n)['feats'].append({'id':a['id'],'t':t['t']})
for x in AR.values():
    c=unicodedata.normalize('NFKD',x['name'][0].upper()).encode('ascii','ignore').decode()[:1] or '#'
    x['letter']=c if c.isalpha() else '0-9'
json.dump({'albums':A,'artists':list(AR.values())},open('built.json','w'),ensure_ascii=False)
print(len(A),len(AR),sum(len(a['tracks']) for a in A))
