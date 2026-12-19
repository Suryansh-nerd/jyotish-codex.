import json,os,re,csv,collections
rows={r['identifier']:r for r in json.load(open('catalog.json'))}
out=[]
wordre=re.compile(r"[A-Za-z]{3,}")
for i,r in rows.items():
    p=f"corpus/{i}.txt"
    if not os.path.exists(p): continue
    t=open(p,errors='ignore').read()
    toks=t.split(); n=len(toks)
    if n<2000: continue
    good=sum(1 for w in toks[:20000] if wordre.fullmatch(w.strip('.,;:()"\'')))/max(1,min(n,20000))
    dev=sum(1 for c in t[:200000] if '\u0900'<=c<='\u097f')/max(1,len(t[:200000]))
    tl=(str(r.get('title',''))).lower()
    topic=[k for k,ks in {'parashari':['parashara','bphs','hora sastra','hora shastra'],'jaimini':['jaimini'],'kp':['krishnamurti','kp ','k.p.'],'lalkitab':['lal kitab','lalkitab'],'nadi':['nadi'],'tajika':['tajik','tajak','varshaphal'],'prasna':['prasna','prashna'],'muhurta':['muhurt'],'numerology':['numerolog'],'western':['tetrabib','horoscope','natal','zodiac']}.items() if any(x in tl for x in ks)]
    out.append(dict(id=i,title=str(r.get('title',''))[:90],words=n,ocr_ascii=round(good,2),devanagari=round(dev,2),downloads=r.get('downloads'),topic=','.join(topic)))
out.sort(key=lambda x:-int(x['downloads'] or 0))
w=csv.DictWriter(open('ranking.csv','w'),fieldnames=out[0].keys());w.writeheader();w.writerows(out)
print(len(out),'readable books;', sum(1 for x in out if x['devanagari']>0.3),'mostly Devanagari;',sum(1 for x in out if x['ocr_ascii']<0.5 and x['devanagari']<0.3),'poor OCR')
c=collections.Counter(t for x in out for t in x['topic'].split(',') if t);print(c)
