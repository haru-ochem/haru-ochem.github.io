import re
from rdkit import Chem
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
from rdkit.Chem import AddHs
bad=0;out=[]
for l in open('spec.txt').read().strip().split('\n'):
    p=l.split('|');u,c,g,ir,H,C,D,h,e=p;m=Chem.MolFromSmiles(g);f=CalcMolFormula(m)
    hh=[(float(a),int(b),k) for a,b,k in (x.split(',') for x in H.split(';'))];cc=[int(x) for x in C.split(',')]
    nH=sum(x[1] for x in hh);tot=sum(a.GetTotalNumHs() for a in m.GetAtoms())
    M=AddHs(m);R=list(Chem.CanonicalRankAtoms(M,breakTies=False));cl={}
    for a in M.GetAtoms():
        if a.GetSymbol()=='H':cl.setdefault(R[a.GetNeighbors()[0].GetIdx()],[]).append(a.GetNeighbors()[0])
    nc=len({R[a.GetIdx()] for a in M.GetAtoms() if a.GetSymbol()=='C'})
    # 예상 신호: 같은 탄소의 H끼리, 이웃 수
    ex=[]
    for r,L in cl.items():
        a=L[0];n=len(L)
        if a.GetSymbol()!='C':ex.append((n,'br s'));continue
        if a.GetIsAromatic():ex.append((n,'ar'));continue
        nb=[x for x in a.GetNeighbors() if x.GetSymbol()=='C'];k=sum(sum(y.GetSymbol()=='H' for y in x.GetNeighbors()) for x in nb if R[x.GetIdx()]!=r)
        same=any(R[x.GetIdx()]==r for x in nb);kinds=len({R[x.GetIdx()] for x in nb if any(y.GetSymbol()=='H' for y in x.GetNeighbors())})
        ex.append((n,{0:'s',1:'d',2:'t',3:'q',4:'quintet',6:'septet'}.get(k,'m') if kinds<2 and not same else 'm'))
    got=sorted((n,k) for _,n,k in hh if not re.match('1[C]?$','x'))
    left=list(ex);msg=[]
    for d,n,k in hh:
        if d>=6.5 and d<8.6 and any(x[1]=='ar' for x in ex):continue
        q=[x for x in left if x[0]==n and (x[1]==k or k in('m',) or x[1]=='m')]
        if q:left.remove(q[0])
        else:msg.append((d,n,k))
    left=[x for x in left if x[1]!='ar']
    if nH!=tot or msg or left or not(nc-1<=len(cc)<=nc+1 and (len(cc)==nc or len(set(cc))<len(cc) or True)) or len(cc)!=nc:print('살펴볼 것',g,f,'H',nH,tot,'신호',msg,left,'C',len(cc),nc)
    if D:
        for d in D.split(';'):
            s=re.match(r'(.+?)=([^=]*[가-힣][^=]*|.*[가-힣].*)$',d)
    out.append((u,g,f))
print(len(out))
