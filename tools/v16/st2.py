import sys;from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
def cl(s):
    m=Chem.MolFromSmiles(s);from rdkit.Chem import rdCIPLabeler;rdCIPLabeler.AssignCIPLabels(m)
    return [(a.GetIdx(),a.GetSymbol(),a.GetProp('_CIPCode')) for a in m.GetAtoms() if a.HasProp('_CIPCode')]
def ct(s):
    """고리 위 두 중심의 가지가 같은 쪽인지(3D)"""
    from rdkit.Chem import AllChem;import numpy as np
    m=Chem.AddHs(Chem.MolFromSmiles(s));AllChem.EmbedMolecule(m,randomSeed=7);p=m.GetConformer().GetPositions()
    out=[]
    for r in m.GetRingInfo().AtomRings():
        c=p[list(r)].mean(0);n=np.linalg.svd(p[list(r)]-c)[2][2]
        z=[]
        for i in r:
            a=m.GetAtomWithIdx(i)
            for b in a.GetNeighbors():
                if b.GetIdx() not in r and b.GetSymbol()!='H' and a.GetHybridization().name=='SP3':
                    hs=[x.GetIdx() for x in a.GetNeighbors() if x.GetSymbol()=='H' and not x.GetIsotope()]
                    z.append((i,b.GetSymbol(),'+' if ((p[b.GetIdx()]-(p[hs[0]] if hs else p[i]))@n)>0 else '-'))
        out.append(z)
    return out
for l in sys.stdin:
    l=l.strip()
    if l:
        s,*t=l.split(None,1);print(t,cl(s),ct(s))
