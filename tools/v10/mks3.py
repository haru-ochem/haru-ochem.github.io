# 모든 구조식의 입체 좌표 → s3/0..39.js. RDKit ETKDG로 세우고 MMFF94로 다듬음(안 되면 UFF)
import json,sys,os,re
from multiprocessing import Pool
from rdkit import Chem,RDLogger
from rdkit.Chem import AllChem
import numpy as np
RDLogger.DisableLog('rdApp.*')
N=40
def hsh(s):
    h=0
    for c in s:h=(h*31+ord(c))&0xffffffff
    return h%N
def one(s):
    try:
        z=s.replace('~2','').lstrip('~!')
        m=Chem.MolFromSmiles(z)
        if m is None or m.GetNumHeavyAtoms()>34 or m.GetNumHeavyAtoms()<1:return s,None
        h=Chem.AddHs(m);n=1 if m.GetNumHeavyAtoms()<4 else 6
        ids=list(AllChem.EmbedMultipleConfs(h,n,randomSeed=11));
        if not ids:ids=list(AllChem.EmbedMultipleConfs(h,n,randomSeed=11,useRandomCoords=True))
        if not ids:ids=list(AllChem.EmbedMultipleConfs(h,12,randomSeed=11,useRandomCoords=True,useBasicKnowledge=False,useExpTorsionAnglePrefs=False)) # 큰 고리 속 삼중결합
        if not ids:return s,None
        how='M'
        if AllChem.MMFFHasAllMoleculeParams(h):r=AllChem.MMFFOptimizeMoleculeConfs(h,maxIters=2000)
        elif AllChem.UFFHasAllMoleculeParams(h):r=AllChem.UFFOptimizeMoleculeConfs(h,maxIters=2000);how='U'
        else:return s,None
        k=min(range(len(r)),key=lambda i:r[i][1]);X=h.GetConformer(ids[k]).GetPositions();X=X-X.mean(0)
        H=[a.GetIdx() for a in h.GetAtoms() if a.GetAtomicNum()>1 or a.GetIsotope()];Y=X[H] if len(H)>2 else X
        _,_,v=np.linalg.svd(Y-Y.mean(0),full_matrices=True)
        if np.linalg.det(v)<0:v=np.diag([1,1,-1])@v
        X=X@v.T;Chem.Kekulize(h,clearAromaticFlags=False)
        ar=Chem.AddHs(m)
        e=' '.join(('D' if a.GetIsotope()==2 and a.GetAtomicNum()==1 else a.GetSymbol())+('+' if a.GetFormalCharge()>0 else '-' if a.GetFormalCharge()<0 else '') for a in h.GetAtoms())
        b=' '.join(f"{x.GetBeginAtomIdx()}{'~' if x.GetIsAromatic() and x.GetBeginAtom().GetIsAromatic() else {1:'-',2:'=',3:'#'}[int(x.GetBondTypeAsDouble())]}{x.GetEndAtomIdx()}" for x in ar.GetBonds())
        un=int(any(c[1]=='?' for c in Chem.FindMolChiralCenters(m,includeUnassigned=True,useLegacyImplementation=False)))
        return s,'|'.join([e,','.join(str(int(round(q*100))) for q in X.ravel()),b]+(['?'] if un else []))
    except Exception as x:return s,None
if __name__=='__main__':
    L=json.load(open('all_smi.json'));L=[x for x in L if '.' not in x and '[H]' not in x];B=[{} for _ in range(N)];bad=[]
    with Pool(4) as p:
        for s,r in p.imap_unordered(one,L,chunksize=20):
            if r:B[hsh(s)][s]=r
            else:bad.append(s)
    os.makedirs('/home/claude/app/s3',exist_ok=True)
    for i,b in enumerate(B):open(f'/home/claude/app/s3/{i}.js','w').write('Object.assign(window.S3??={},'+json.dumps(dict(sorted(b.items())),separators=(',',':'))+');\n')
    print(len(L),'못 만듦',len(bad),bad[:40])
