# 이름과 구조식이 맞는지 OPSIN으로 맞춰 보기
import pickle,re,sys
from py2opsin import py2opsin
from rdkit import Chem,RDLogger
RDLogger.DisableLog('rdApp.*')
def can(s,st=True):
    m=Chem.MolFromSmiles(s) if s else None
    return Chem.MolToSmiles(m,isomericSmiles=st) if m else None
Q=pickle.load(open('/tmp/Q.pkl','rb'))
P=[]
for t in Q:
    for o in Q[t]:
        if o.get('os'):
            for (en,ko,w),s in zip(o['o'],o['os']):
                if s:P.append((o['id'],en,s))
def clean(n):
    n=re.sub(r'\s*\((?:major|minor|racemic|[^()]*(?:kJ|alkene|°|sub|%|=|only)[^()]*)\)','',n)
    n=re.sub(r'^(A |An |The |Racemic |racemic |Pure |\(±\)-)','',n).split(',  ')[0]
    n=re.sub(r'\s\([^()]*\)$','',n)
    return n.strip(' .')
N=[clean(p[1]) for p in P]
R=py2opsin([n if n else 'x' for n in N],output_format='SMILES')
bad=un=0
for (i,en,s),n,r in zip(P,N,R):
    if not r:un+=1;continue
    a,b=can(r),can(s)
    if a!=b:
        c=can(r,False)==can(s,False)
        if c and not re.search(r'\d[RS]|\(R\)|\(S\)|cis|trans|\(E\)|\(Z\)',n):continue
        bad+=1;print(i,'|',en,'|',s,'|',r,'| 입체만' if c else '')
print(len(P),'견줌',len(P)-un,'이름 못 읽음',un,'어긋남',bad)
