import sys,re;sys.path.insert(0,'/tmp')
from ql import *
a=int(sys.argv[1]);b=int(sys.argv[2]);n=0
for t in range(a,b):
    for o in load(t)[1]:
        if o['t']!='choice' or o['o'][0][0][:1]=='§':continue
        L=[len(x[0]) for x in o['o']];r=L[o['a']];w=max(l for i,l in enumerate(L) if i!=o['a'])
        if r>w*1.3 and r-w>=6:
            n+=1;print(o['id'],'?',o['q'][:80],'\n O',o['o'][o['a']][0],'\n x',' / '.join(x[0] for i,x in enumerate(o['o']) if i!=o['a']))
print(n)
