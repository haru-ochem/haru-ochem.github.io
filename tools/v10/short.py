import sys;sys.path.insert(0,'/tmp')
from ql import *
R={};W={}
for f in('short1.txt','short2.txt'):
    for l in open('/home/claude/v10/'+f):
        l=l.rstrip('\n')
        if not l:continue
        a,b,c=l.split('|')
        if '!' in a:i,w=a.split('!',1);W.setdefault(i,[]).append((w,b,c))
        else:R[a]=(b,c)
left=[];used=set()
for t in range(1,47):
    h,L=load(t)
    for o in L:
        i=o['id']
        if o['t']!='choice':continue
        if i in R:o['o'][o['a']][0:2]=list(R[i]);used.add(i)
        for w,b,c in W.get(i,[]):
            x=[x for x in o['o'] if x[0]==w]
            if not x:print('없음',i,w);continue
            x[0][0:2]=[b,c];used.add(i+w)
        if len({x[0] for x in o['o']})<len(o['o']):print('겹침',i,[x[0] for x in o['o']])
    save(t,h,L)
print(len(used),[i for i in R if i not in used])
