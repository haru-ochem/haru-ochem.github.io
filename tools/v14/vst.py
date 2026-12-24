from vp import F
from vrx import *
def mir(s):return s.replace('@@','#1').replace('@','@@').replace('#1','@')
def isme(s):return cn(s,True)==cn(mir(s),True)
def geo(s):
    m=M(s)
    for b in m.GetBonds():
        if b.GetBondTypeAsDouble()==2 and not b.GetIsAromatic():
            if b.IsInRing():
                return 'Z'
            t=str(b.GetStereo())
            if 'Z' in t or 'E' in t[6:]:return t[-1]
    return '?'
b=0
for o in F['synanti']:
    s,r=o['rx'];g=geo(s);anti='Br2' in r or 'Cl2' in r or 'mCPBA' in r
    ex='rac' if (g=='Z')==anti else 'meso'
    a=o['o'][o['a']][0]
    if a[0]=='§':got='meso' if isme(a[1:]) else 'rac'
    else:got='meso' if 'meso' in a else 'rac' if 'racemic' in a else a
    if got!=ex:b+=1;print(o['id'],s,g,r,'기대',ex,'답',got)
print('synanti',len(F['synanti']),'어긋남',b)
# SN2 뒤집힘: 자리만 바꾼 것(배치 유지)과 거울상
NU={'NaCN':'C#N','NaN3':'N=[N+]=[N-]','NaSCH3':'SC','CH3CO2Na':'OC(C)=O'}
b=0
for o in F['inv']:
    s,r=o['rx'];nu=NU[r.split(',')[0]]
    if s.endswith('Br'):k=s[:-2]+nu
    else:k=s.replace('(Br)','('+nu+')')
    # 유지된 모양 → 뒤집기
    inv=mir(k) if len(re.findall('@+',k))==1 else None
    if inv is None:
        m=M(k);c=[a.GetIdx() for a in m.GetAtoms() if a.GetChiralTag()!=Chem.ChiralType.CHI_UNSPECIFIED]
        x=[i for i in c if any(n.GetIdx() in [q[0] for q in m.GetSubstructMatches(OP('[$([CX2]#N),$(N=[N+]),$(S[CH3]),$(OC(C)=O)]'))] for n in m.GetAtomWithIdx(i).GetNeighbors())]
        assert len(x)==1,(s,k,x);m.GetAtomWithIdx(x[0]).InvertChirality();inv=Chem.MolToSmiles(m)
    a=o['o'][o['a']][0][1:]
    if cn(inv,True)!=cn(a,True) or any(cn(p[0][1:],True)==cn(inv,True) for i,p in enumerate(o['o']) if i!=o['a'] and p[0][0]=='§'):b+=1;print(o['id'],s,r,a,inv)
print('inv',len(F['inv']),'어긋남',b)
b=0
for o in F['antip'][:8]:
    m=M(o['rx'][0]);h=Chem.AddHs(m);AllChem.EmbedMolecule(h,randomSeed=7);AllChem.MMFFOptimizeMolecule(h)
    # cis/trans: 고리 평균면에서 Br과 alkyl의 방향
    import numpy as np
    X=h.GetConformer().GetPositions();r=list(m.GetRingInfo().AtomRings()[0]);c=X[r].mean(0);_,_,v=np.linalg.svd(X[r]-c);n=v[2]
    br=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='Br'][0]
    al=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and a.GetIdx() not in r and any(x.GetIdx() in r for x in a.GetNeighbors())][0]
    def side(i):
        p=[x.GetIdx() for x in h.GetAtomWithIdx(i).GetNeighbors() if x.GetIdx() in r][0];H=[x.GetIdx() for x in h.GetAtomWithIdx(p).GetNeighbors() if x.GetSymbol()=='H'][0];return np.dot(X[i]-X[H],n)>0
    cis=side(br)==side(al);a=o['o'][o['a']][0][1:];tri='C1=C' in a or 'C1=CC' in a
    z=M(a);t=max(nC(z,i)-1+nC(z,j)-1 for i,j in alk(z))
    if (t==3)!=cis:b+=1;print(o['id'],o['rx'][0],'cis' if cis else 'trans',a)
print('antip 어긋남',b)
