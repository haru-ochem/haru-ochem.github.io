from vp import F
from vrx import *
VE={'C':4,'N':5,'O':6,'F':7,'Cl':7,'Br':7,'I':7,'S':6,'P':5,'B':3,'H':1,'Al':3}
import warnings,sys;warnings.filterwarnings('ignore')
from py2opsin import py2opsin
P=[]
for k in('name','nameback','namef','namer','bzname','acname','subname'):
    for o in F[k]:
        A=[x[0] for x in o['o']]
        if o.get('m') and not A[0].startswith('§') and not o['q'].startswith('What is the common name of the group'):
            for i,n in enumerate(A):P.append((o['id'],n,o['m'],i==o['a']))
        m=re.search(r'(?:Which structure is|structure of) (.+?)\?',o['q'])
        if m and A[0].startswith('§'):
            for i,s in enumerate(A):P.append((o['id'],m[1],s[1:],i==o['a']))
R=py2opsin([re.sub(r'^an? ','',p[1]) for p in P],output_format='SMILES')
bad=un=0
for p,r in zip(P,R):
    if not r:
        un+=1
        if p[3]:print('못 읽음',p[:3])
        continue
    same=cn(r)==cn(p[2])
    if same!=p[3]:bad+=1;print('X',p,r)
print('이름',len(P),'못 읽음',un,'어긋남',bad)
b=0
for o in F['fc']:
    v=re.match(r'(\w+) has (\d) (bonds?|lone pairs?) and a formal charge of (\S+)\. How many (bonds|lone pairs)',o['q'])
    if v:
        V=VE[v[1]];n=int(v[2]);c=int(v[4].replace('−','-'));e=(V-c-n)/2 if v[5]=='lone pairs' else V-c-2*n
        if e!=o['a']:b+=1;print(o['q'],o['a'],e)
print('fc 거꾸로 어긋남',b)
