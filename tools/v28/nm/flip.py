# E/Z 짝: 이중결합 하나짜리의 반대 모양
import json
from rdkit import Chem
D=json.load(open('nm.json'));F={}
for x in D['ez']:
    m=Chem.MolFromSmiles(x[0]);B=[b for b in m.GetBonds() if b.GetStereo()!=Chem.BondStereo.STEREONONE]
    if len(B)!=1: continue
    B[0].SetStereo({Chem.BondStereo.STEREOE:Chem.BondStereo.STEREOZ,Chem.BondStereo.STEREOZ:Chem.BondStereo.STEREOE}[B[0].GetStereo()])
    n=x[1].replace('(E)','(@)').replace('(Z)','(E)').replace('(@)','(Z)')
    s=Chem.MolToSmiles(m); m2=Chem.MolFromSmiles(s);Chem.Kekulize(m2,True);s=Chem.MolToSmiles(m2,kekuleSmiles=True)
    MF={'maleic acid':'fumaric acid','fumaric acid':'maleic acid','dimethyl maleate':'dimethyl fumarate','dimethyl fumarate':'dimethyl maleate'};n=MF.get(x[1],n)
    F[x[1]]=[s,n]
from py2opsin import py2opsin
R=py2opsin([v[1] for v in F.values()]);bad=[(v,r) for v,r in zip(F.values(),R) if Chem.CanonSmiles(v[0])!=Chem.CanonSmiles(r)]
have={Chem.CanonSmiles(x[0]):x[0] for x in D['ez']}
for v in F.values(): v[0]=have.get(Chem.CanonSmiles(v[0]),v[0])
json.dump(F,open('flip.json','w'));print(len(F),len(D['ez']),bad)
