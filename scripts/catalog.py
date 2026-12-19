import json,urllib.request,urllib.parse
q='mediatype:texts AND (subject:(jyotish OR jyotisha OR "vedic astrology" OR astrology) OR title:(jyotish* OR jataka OR parashara OR "vedic astrology")) AND -access-restricted-item:true'
rows=[];page=1
while True:
    p=urllib.parse.urlencode({'q':q,'fl[]':['identifier','title','creator','date','language','downloads','item_size'],'rows':1000,'page':page,'output':'json','sort[]':'downloads desc'},doseq=True)
    d=json.load(urllib.request.urlopen("https://archive.org/advancedsearch.php?"+p,timeout=90))['response']
    rows+=d['docs']; print(page,len(rows),d['numFound'],flush=True)
    if len(rows)>=d['numFound'] or not d['docs']:break
    page+=1
json.dump(rows,open('catalog.json','w'))
