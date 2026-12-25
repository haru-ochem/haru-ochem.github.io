import re,json,collections
from names import S
from py2opsin import py2opsin
from rdkit import Chem,RDLogger
RDLogger.DisableLog('rdApp.*')
rows=[];names=[]
for k,t,d,tp,L in S:
    for l in L.strip().split('\n'):
        a=l.strip().split('|');rows.append((k,a));names+=a
U=sorted(set(names));R=dict(zip(U,py2opsin(U)))
can=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s)) if s else None
fix={}
bad=0;seen=collections.defaultdict(list);out=[]
for k,a in rows:
    c=[can(R[x]) for x in a]
    base=next((x for x in c if x),None)
    f=lambda s:re.sub(r'[\\/@]','',s) if s else s
    for x,y in zip(a,c):
        if y is None: print('못 풂',k,x)
        elif (y!=base): print('다름',k,x,y,'<>',base);bad+=1
    seen[base].append((k,a[0]));out.append((k,a,base))
print('겹침',[v for s,v in seen.items() if len(v)>1])
print(len(out),bad);json.dump(out,open('out.json','w'),ensure_ascii=False)
