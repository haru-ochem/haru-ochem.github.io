import json,re,warnings;warnings.filterwarnings('ignore')
from py2opsin import py2opsin
from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
from namer import names
N,S=json.load(open('harv.json'));L=[n for n,_ in N];P=py2opsin(L)
flat=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s),isomericSmiles=False)
D={}
def ok(m):
    return m and m.GetNumHeavyAtoms()<=14 and 1<=sum(a.GetSymbol()=='C' for a in m.GetAtoms()) and Chem.GetFormalCharge(m)==0 and not any(a.GetNumRadicalElectrons() or a.GetIsotope() for a in m.GetAtoms()) and len(Chem.GetMolFrags(m))==1 and all(a.GetSymbol() in('C','N','O','S','F','Cl','Br','I') for a in m.GetAtoms()) and not any(a.GetFormalCharge() and not a.IsInRing() and not(a.GetSymbol()=='N' and a.GetDegree()==3 or a.GetSymbol()=='O' and any(x.GetFormalCharge()==1 for x in a.GetNeighbors())) for a in m.GetAtoms())
for (n,b),s in zip(N,P):
    m=Chem.MolFromSmiles(s) if s else None
    if ok(m):D.setdefault(flat(s),{'n':set(),'b':0});D[flat(s)]['n'].add(n);D[flat(s)]['b']=max(D[flat(s)]['b'],b)
for s,b in S:
    m=Chem.MolFromSmiles(s)
    if ok(m):D.setdefault(flat(s),{'n':set(),'b':0});D[flat(s)]['b']=max(D[flat(s)]['b'],b)
nm0=json.load(open('nm0.json'));new=json.load(open('new.json'));mk=nm0
have={flat(x[0]) for k in mk for x in mk[k]}
R=[(k,v) for k,v in D.items() if k not in have]
print(len(D),'이미',len(D)-len(R))
A=[(k,v,names(k)) for k,v in R]
json.dump([[k,sorted(v['n']),v['b'],n] for k,v,n in A],open('hv.json','w'),ensure_ascii=False)
B=[x for x in A if x[1]['b']==2]
print('원서 문제에 나온 것',len(B),'namer',sum(1 for x in B if x[2]),'이름 있음',sum(1 for x in B if x[1]['n']))
