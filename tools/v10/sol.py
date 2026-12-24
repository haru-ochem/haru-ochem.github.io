import sys;sys.path.insert(0,'/tmp')
from ql import *
D={}
for l in open('/home/claude/v10/sol.txt'):
    a=l.rstrip('\n').split('|');D[a[0]]=a[1:]
n=0
for t in range(1,47):
    h,L=load(t)
    for o in L:
        s=json.dumps(o,ensure_ascii=False).replace('옥세테인','oxetane').replace('benzoic acidsodium','sodium benzoate')
        if s!=json.dumps(o,ensure_ascii=False):o.clear();o.update(json.loads(s))
        if o['id'] in D and o['t']!='essay':
            d=D[o['id']];o['k']=d[0];o['e']=d[1:]+[d[0]];n+=1
    save(t,h,L)
print(n,len(D))
