from sweep import *
from vlib import *
import sys,collections,difflib
V,X=loadv('/home/claude/app_v13_backup')
Q={};n=0
for t in V:
    for k in V[t]:Q[k]=V[t][k]
import copy;O=copy.deepcopy(Q)
sweep(Q)
ch=collections.Counter();ex={}
for k in Q:
    for a,b in zip(O[k],Q[k]):
        for f in a:
            if a[f]!=b.get(f):
                x,y=json.dumps(a[f],ensure_ascii=False),json.dumps(b.get(f),ensure_ascii=False)
                for tg,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
                    if tg!='equal':ch[(x[max(0,i1-6):i2+4],y[max(0,j1-6):j2+4],f)]+=1
print(sum(ch.values()),len(ch))
for c,m in ch.most_common(int(sys.argv[1]) if len(sys.argv)>1 else 0):print(m,c)
savev(V,X)
