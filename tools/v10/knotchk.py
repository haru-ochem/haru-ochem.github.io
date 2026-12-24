import re,json
from rdkit import Chem
s=open('/home/claude/app/ref.js').read();xy=open('/home/claude/app/xy.js').read()
k=re.search(r'KNOT=`(.*?)`',s,re.S)[1].replace('\\\\','\\');need=[]
for l in k.split('\n'):
    a=l.split('|');assert len(a)==9,l
    L=[len(x.split('~')[0]) for x in a[5:8]]
    if L[0]>1.2*max(L[1:]):print('길다',a[1],L,a[5].split('~')[0])
    for q in (a[2],a[4]):
        if not Chem.MolFromSmiles(q):print('나쁨',q)
        if json.dumps(q)+':' not in xy:need.append(q)
print(need)
if need:open('extra.smi','a').write('\n'.join(need)+'\n')
