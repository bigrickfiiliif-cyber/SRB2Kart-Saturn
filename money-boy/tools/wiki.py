import re,json
t=open('wiki_clean.txt').read()
def clean(s):
    s=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',s)
    s=s.replace("''",'').replace('<br />','; ').replace('<br/>','; ')
    s=re.sub(r'<small>(.*?)</small>',r'\1',s); s=re.sub(r'<[^>]+>','',s)
    return s.replace('&nbsp;',' ').strip()
def section(name):
    i=t.index(name); j=t.find('\n==',i+len(name)); return t[i:j if j>0 else None]
out=[]
for sec,typ in (('=== Studioalben ===','Album'),('=== Kompilationen ===','Kompilation'),('=== Mixtapes ===','Mixtape'),('=== EPs ===','EP')):
    s=section(sec); year=None
    for row in s.split('|-')[1:]:
        cells=[c for c in row.strip().split('\n') if c.startswith('|') and not c.startswith('|}')]
        if not cells: continue
        vals=[]
        for c in cells:
            c=c[1:]
            if '|' in c and re.match(r'\s*(rowspan|style)',c): c=c.split('|',1)[1]
            vals.append(c.strip())
        if re.fullmatch(r'\d{4}',vals[0]): year=int(vals[0]); vals=vals[1:]
        if not vals or not year: continue
        raw=vals[0]; m=re.match(r'(.*?)<br />\s*<small>(.*?)</small>(.*)',raw)
        title=clean(m.group(1)) if m else clean(raw); label=''
        if m:
            sm=clean(m.group(2))
            if 'umbenannt' in sm: title=title+' / '+clean(m.group(3))
            else: label=sm
        note=clean(vals[1]) if len(vals)>1 else ''
        out.append(dict(title=title,year=year,type=typ,label=label,note=note))
s=section('== Singles ==')
m=re.search(r'Jahr = (\d{4}).*?Titel = (.*?)\n.*?POS_AT = (\d+).*?WO_AT = (\d+).*?Anmerkung = (.*?)\n',s,re.S)
if m: out.append(dict(title=clean(m.group(2)),year=int(m.group(1)),type='Single',label='Sony Music Entertainment Austria',note=f'Chartplatzierung Österreich: Platz {m.group(3)}, {m.group(4)} Wochen. '+clean(m.group(5)).split(';')[0],chart=int(m.group(3))))
for m in re.finditer(r"^\* (\d{4}): ''(.+?)''(?: \((.*)\))?\s*$",s,re.M):
    extra=clean(m.group(3) or '')
    out.append(dict(title=clean(m.group(2)),year=int(m.group(1)),type='Single',label='',note=extra))
json.dump(out,open('wiki.json','w'),ensure_ascii=False,indent=0)
import collections;print(len(out),collections.Counter(x['type'] for x in out))
print(out[:3],out[-3:])
