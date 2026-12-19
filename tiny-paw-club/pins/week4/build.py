import json,sys,re,datetime,os,zipfile
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); sys.dont_write_bytecode=True
from pins_data import P
W=4; START=datetime.date(2026,12,28); T=['9:00 AM','12:00 PM','5:00 PM','8:00 PM']
for i,p in enumerate(P):
    p['name']=f"pc-w{W}-{i+1:02d}-{p['file']}"; p['date']=START+datetime.timedelta(days=i//4); p['time']=T[i%4]
    k=p['keyword'].lower()
    assert p['title'].lower().startswith(k),p['title']
    assert len(p['title'])<100 and len(p['desc'])<500,(p['name'],len(p['desc']))
    assert k in re.split(r'[.!?] ',p['desc'])[0].lower() and k in p['alt'].lower(),p['name']
    h=re.findall(r'#\w+',p['desc']); assert len(h)==5 and h[0]=='#'+k.replace(' ',''),(p['name'],h)
    assert 'Save' in p['desc']
json.dump([dict(p['pin'],file=p['name']) for p in P],open(here+'/spec.json','w'),ensure_ascii=False,indent=1)
print('ok',max(len(p['desc']) for p in P))
