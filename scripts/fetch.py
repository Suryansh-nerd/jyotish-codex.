import json,urllib.request,urllib.parse,os,sys,time
from concurrent.futures import ThreadPoolExecutor
rows=json.load(open('catalog.json'))
seen=set();ids=[]
for r in rows:
    if r['identifier'] not in seen: seen.add(r['identifier']);ids.append(r['identifier'])
log=open('fetch.log','a')
def work(i):
    out=f"corpus/{i}.txt"
    if os.path.exists(out): return 'have'
    try:
        d=json.load(urllib.request.urlopen(f"https://archive.org/metadata/{urllib.parse.quote(i)}",timeout=40))
        fs=[f for f in d.get('files',[]) if f['name'].endswith('_djvu.txt')]
        if not fs: return 'notext'
        f=max(fs,key=lambda x:int(x.get('size',0) or 0))
        if int(f.get('size',0) or 0)>40_000_000: return 'toobig'
        data=urllib.request.urlopen(f"https://archive.org/download/{urllib.parse.quote(i)}/{urllib.parse.quote(f['name'])}",timeout=120).read()
        open(out,'wb').write(data);return 'ok'
    except Exception as e:
        return 'err'
n=0
with ThreadPoolExecutor(8) as ex:
    for i,res in zip(ids,ex.map(work,ids)):
        n+=1;log.write(f"{i}\t{res}\n")
        if n%50==0:log.flush();print(n,flush=True)
print('done',flush=True)
