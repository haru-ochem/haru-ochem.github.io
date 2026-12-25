from rdkit import Chem
def rel(m):
    # 고리의 두 중심이 같은 면인지: 2차원 좌표의 쐐기로 셈
    from rdkit.Chem import rdDepictor
    m=Chem.Mol(m);rdDepictor.Compute2DCoords(m);Chem.WedgeMolBonds(m,m.GetConformer());R=[]
    ri=m.GetRingInfo()
    for a in m.GetAtoms():
        if not a.IsInRing() or not a.HasProp('_ChiralityPossible') and a.GetChiralTag()==0:continue
        if a.GetChiralTag()==0:continue
        s=None
        for b in a.GetBonds():
            if b.GetBeginAtomIdx()!=a.GetIdx() or b.GetBondDir()==0:continue
            z=1 if b.GetBondDir()==Chem.BondDir.BEGINWEDGE else -1
            s=-z if b.IsInRing() else z
        R.append(s)
    return 'cis' if R[0]==R[1] else 'trans'
n=0
for l in open('ster.txt').read().strip().split('\n'):
    u,c,s,q,ko,g,al,lab,h,e=l.split('|');m=Chem.MolFromSmiles(g)
    from rdkit.Chem import rdCIPLabeler
    rdCIPLabeler.AssignCIPLabels(m)
    L=''.join(sorted(a.GetProp('_CIPCode') for a in m.GetAtoms() if a.HasProp('_CIPCode') ))+''.join(sorted(b.GetProp('_CIPCode') for b in m.GetBonds() if b.HasProp('_CIPCode')))
    got=rel(m) if lab in('cis','trans') else L
    if lab in('cis','trans') and got!=lab or lab not in('cis','trans') and sorted(got)!=sorted(lab):print('어긋남',q,g,lab,got,L)
    if al:
        a=Chem.MolFromSmiles(al);
        inv=Chem.MolToSmiles(Chem.MolFromSmiles(g.replace('@@','&').replace('@','@@').replace('&','@')));assert Chem.MolToSmiles(a)==inv!=Chem.MolToSmiles(m),(q,)
    n+=1
print(n)
