# 구조 → IUPAC 이름. 규칙을 차례대로 견주어 가장 앞서는 하나를 고름
from rdkit import Chem,RDLogger
import itertools,re
RDLogger.DisableLog('rdApp.*')
ST=['','meth','eth','prop','but','pent','hex','hept','oct','non','dec','undec','dodec']
MUL={1:'',2:'di',3:'tri',4:'tetra',5:'penta',6:'hexa'}
def cs(s):return Chem.MolToSmiles(Chem.MolFromSmiles(s))
FR={cs(k):v for k,v in {'*C':'methyl','*CC':'ethyl','*CCC':'propyl','*CCCC':'butyl','*C(C)(C)C':'tert-butyl','*C(C)C':'(propan-2-yl)','*F':'fluoro','*Cl':'chloro','*Br':'bromo','*I':'iodo','*O':'hydroxy','*N':'amino','*OC':'methoxy','*OCC':'ethoxy','*OCCC':'propoxy','*[N+](=O)[O-]':'nitro','*c1ccccc1':'phenyl','*C1CC1':'cyclopropyl','*C1CCC1':'cyclobutyl','*C1CCCC1':'cyclopentyl','*C1CCCCC1':'cyclohexyl','*=O':'oxo','*Oc1ccccc1':'phenoxy'}.items()}
skey=lambda n:re.sub(r'^\(|^tert-','',n)
def frag(m,a,b):
    """a(모체)에서 b로 난 가지"""
    seen={b};st=[b]
    while st:
        i=st.pop()
        for n in m.GetAtomWithIdx(i).GetNeighbors():
            j=n.GetIdx()
            if j==a and i==b:continue
            if j==a:return None,seen
            if j not in seen:seen.add(j);st.append(j)
    e=Chem.RWMol(m);e.GetAtomWithIdx(a).SetAtomicNum(0);e.GetAtomWithIdx(a).SetFormalCharge(0);e.GetAtomWithIdx(a).SetNoImplicit(True);e.GetAtomWithIdx(a).SetNumExplicitHs(0);e.GetAtomWithIdx(a).SetIsAromatic(False)
    keep=seen|{a}
    for i in sorted(range(m.GetNumAtoms()),reverse=True):
        if i not in keep:e.RemoveAtom(i)
    for x in e.GetBonds():
        if x.GetBeginAtom().GetAtomicNum()==0 or x.GetEndAtom().GetAtomicNum()==0:
            if x.GetIsAromatic():x.SetIsAromatic(False);x.SetBondType(Chem.BondType.SINGLE)
    try:s=Chem.CanonSmiles(Chem.MolToSmiles(e))
    except Exception:s=None
    return FR.get(s),seen
D=Chem.BondType.DOUBLE;T=Chem.BondType.TRIPLE
def cls(m):
    """탄소마다 작용기. 되돌림: {종류: [(탄소, 딸린 원자들)]}"""
    G={}
    for c in m.GetAtoms():
        if c.GetSymbol()!='C':continue
        nb=[(b.GetOtherAtom(c),b.GetBondType()) for b in c.GetBonds()]
        dO=[a for a,t in nb if a.GetSymbol()=='O' and t==D];nN=[a for a,t in nb if a.GetSymbol()=='N' and t==T]
        sg=lambda e,h:[a for a,t in nb if a.GetSymbol()==e and t==Chem.BondType.SINGLE and a.GetTotalNumHs()>=h and a.GetDegree()==1]
        i=c.GetIdx();cc=sum(a.GetSymbol()=='C' for a,_ in nb)
        if nN:G.setdefault('nitrile',[]).append((i,{nN[0].GetIdx()}));continue
        if dO:
            o=dO[0].GetIdx();oh=sg('O',1);nh=sg('N',2);x=[a for a,t in nb if a.GetSymbol() in('Cl','Br')]
            if oh:G.setdefault('acid',[]).append((i,{o,oh[0].GetIdx()}))
            elif x:G.setdefault('acyl'+x[0].GetSymbol(),[]).append((i,{o,x[0].GetIdx()}))
            elif nh:G.setdefault('amide',[]).append((i,{o,nh[0].GetIdx()}))
            elif len(nb)==1+cc and cc<2:G.setdefault('al',[]).append((i,{o}))
            elif len(nb)==1+cc:G.setdefault('one',[]).append((i,{o}))
            else:return None
            continue
        for e,h,k in(('O',1,'ol'),('S',1,'thiol'),('N',2,'amine')):
            for a in sg(e,h):G.setdefault(k,[]).append((i,{a.GetIdx()}))
    return G
ORD=['acid','acylCl','acylBr','amide','nitrile','al','one','ol','thiol','amine']
def pg(m):
    G=cls(m)
    if G is None:return None
    K=[k for k in ORD if k in G]
    if not K:return '',[]
    top=K[0]
    if any(k in('acid','acylCl','acylBr','amide','nitrile') for k in K[1:]) or 'thiol' in K[1:]:return None
    if top not in('one','ol','amine','thiol','al','acid','nitrile','amide','acylCl','acylBr'):return None
    return top,G[top]
def cite(subs,iso,omit=False):
    """[(자리, 이름)] → 앞붙이 글"""
    g={}
    for l,n in subs:g.setdefault(('isopropyl' if iso and n=='(propan-2-yl)' else n),[]).append(l)
    if any(n=='(propan-2-yl)' and len(v)>1 for n,v in g.items()):return None
    out='';ks=sorted(g,key=skey)
    for n in ks:
        v=sorted(g[n],key=lambda x:(0,0) if x=='N' else (1,x));t=MUL[len(v)]+n
        t=t if omit else ','.join(map(str,v))+'-'+t
        out+=('-' if out and (not omit or n[0]=='(') and out[-1]!='-' else '')+t
    if len(ks)==1 and omit and ks[0]=='(propan-2-yl)':pass
    return out
def order(subs):return [l for _,l in sorted((skey(n),l) for l,n in subs)]
def suffix(top,locs,n,unsat,short,cyc):
    en,yn=unsat;stem=('cyclo' if cyc else '')+ST[n];s=stem
    L=lambda v:','.join(map(str,v))
    if en and yn:return None
    if en or yn:
        v=en or yn;w='en' if en else 'yn'
        noloc=short and len(v)==1 and v==[1] and (n<=2 or n==3 and not top or cyc and not top)
        noloc=noloc or n==2
        s+=('a' if len(v)>1 else '')+('' if noloc else f"-{L(v)}-")+MUL[len(v)]+w
    else:s+='an'
    k=len(locs)
    if not top:return s+'e'
    if cyc and top in('acid','amide','nitrile','al','acylCl','acylBr'):
        if k>1:return None
        return s+'e'+{'acid':'carboxylic acid','amide':'carboxamide','nitrile':'carbonitrile','al':'carbaldehyde','acylCl':'carbonyl chloride','acylBr':'carbonyl bromide'}[top]
    if top in('acid','al','amide','nitrile','acylCl','acylBr'):
        w={'acid':'oic acid','al':'al','amide':'amide','nitrile':'nitrile','acylCl':'oyl chloride','acylBr':'oyl bromide'}[top]
        if k==1:return s+('e' if top=='nitrile' else '')+w
        if k==2:return s+'e'+{'acid':'dioic acid','al':'dial','amide':'diamide','nitrile':'dinitrile','acylCl':'dioyl dichloride','acylBr':'dioyl dibromide'}[top]
        return None
    w={'one':'one','ol':'ol','thiol':'thiol','amine':'amine'}[top];e='e' if k>1 or top=='thiol' else ''
    drop=short and k==1 and not(en or yn) and (n<=2 or cyc)
    return s+e+('' if drop else f"-{L(locs)}-")+MUL[k]+w
def paths(m,ok):
    out=[]
    def go(p):
        out.append(p)
        for a in m.GetAtomWithIdx(p[-1]).GetNeighbors():
            i=a.GetIdx()
            if i in ok and i not in p:go(p+[i])
    for i in ok:go([i])
    return out
def bonds(m,p,cyc=False):
    en=[];yn=[]
    E=list(zip(p,p[1:]))+([(p[-1],p[0])] if cyc else [])
    for i,(a,b) in enumerate(E):
        t=m.GetBondBetweenAtoms(a,b).GetBondType()
        if t==D:en.append(i+1)
        if t==T:yn.append(i+1)
    return en,yn
def subsof(m,p,skip):
    """모체 밖의 가지들. 모르는 가지가 있으면 None"""
    out=[]
    for i,a in enumerate(p):
        for b in m.GetAtomWithIdx(a).GetNeighbors():
            j=b.GetIdx()
            if j in p or j in skip:continue
            n,_=frag(m,a,j)
            if n is None:return None
            out.append((i+1,n))
    return out
def finish(m,p,top,G,cyc):
    n=len(p);S=set(p);locs=sorted(p.index(c)+1 for c,_ in G if c in S) if not(cyc and top in('acid','amide','nitrile','al','acylCl','acylBr')) else [1]
    skip={x for c,z in G if c in S for x in z}
    if cyc and top in('acid','amide','nitrile','al','acylCl','acylBr'):skip={G[0][0]}
    sb=subsof(m,p,skip)
    if sb is None:return None
    U=bonds(m,p,cyc);R=[]
    for iso in(False,True):
        for short in(True,False):
            omit=short and (n==1 or n==2 and not cyc and (len(sb)==1 and not top and not U[0]+U[1] or len(sb)==1 and not top or top in('acid','al','nitrile','amide','acylCl','acylBr')) or cyc and not top and not U[0] and len(sb)==1 or cyc and n==3 and False)
            if not short and n==1:continue
            a=cite(sb,iso,omit);z=suffix(top,locs,n,U,short,cyc)
            if a is None or z is None:continue
            r=a+z
            if r not in R:R.append(r)
    return R
def chain(m,mcm=False):
    q=pg(m)
    if not q:return None
    top,G=q;ok=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and not a.IsInRing()]
    if not ok:return None
    GC={c for c,_ in G}
    if top and not GC<=set(ok):return None
    allm=sum(1 for b in m.GetBonds() if b.GetBondType() in(D,T) and b.GetBeginAtom().GetSymbol()=='C'==b.GetEndAtom().GetSymbol() and not b.IsInRing())
    best=None
    for p in paths(m,ok):
        S=set(p);np=sum(1 for c,_ in G if c in S);en,yn=bonds(m,p);nm=len(en)+len(yn)
        skip={x for c,z in G if c in S for x in z};sb=subsof(m,p,skip)
        ns=sum(1 for a in p for b in m.GetAtomWithIdx(a).GetNeighbors() if b.GetIdx() not in S and b.GetIdx() not in skip)
        pl=sorted(p.index(c)+1 for c,_ in G if c in S)
        k=[-np,-len(p),-nm];w=[pl,sorted(en+yn),en]
        sl=sorted(l for l,_ in sb) if sb is not None else [99]
        k+=([-ns] if mcm else [])+w+([] if mcm else [-ns])+[sl,order(sb) if sb is not None else []]
        if best is None or k<best[0]:best=(k,p,sb,nm)
    k,p,sb,nm=best
    if sb is None or nm!=allm or -k[0]!=len(G) or len(p)>12:return None
    return finish(m,p,top,G,False)
def ring(m):
    """탄소 고리 하나가 모체"""
    q=pg(m)
    if not q:return None
    top,G=q;R=m.GetRingInfo().AtomRings()
    R=[r for r in R if all(m.GetAtomWithIdx(i).GetSymbol()=='C' and not m.GetAtomWithIdx(i).GetIsAromatic() for i in r)]
    if len(R)!=1:return None
    r=R[0];n=len(r);ct=top in('acid','amide','nitrile','al','acylCl','acylBr')
    if any(b.GetBondType() in(D,T) and not b.IsInRing() and b.GetBeginAtom().GetSymbol()=='C'==b.GetEndAtom().GetSymbol() for b in m.GetBonds()):return None
    if ct:
        if len(G)>1 or not any(a.GetIdx() in r for a in m.GetAtomWithIdx(G[0][0]).GetNeighbors()):return None
    elif any(c not in r for c,_ in G):return None
    best=None
    for s in range(n):
        for o in(r[s:]+r[:s],(r[s:]+r[:s])[:1]+tuple(reversed((r[s:]+r[:s])[1:]))):
            p=list(o);S=set(p)
            if ct:pl=[next(i+1 for i,a in enumerate(p) if m.GetBondBetweenAtoms(a,G[0][0]))];skip={G[0][0]}
            else:pl=sorted(p.index(c)+1 for c,_ in G);skip={x for _,z in G for x in z}
            en,yn=bonds(m,p,True);sb=subsof(m,p,skip)
            if sb is None:return None
            for _,x in sb:
                if x in('butyl','tert-butyl') and n<4 or x in('propyl','(propan-2-yl)') and n<3 or x in('phenyl','cyclohexyl','cyclopentyl'):return None
            k=[pl,en+yn,sorted(l for l,_ in sb),order(sb)]
            if best is None or k<best[0]:best=(k,p)
    k,p=best
    if ct and k[0]!=[1]:return None
    return finish(m,p,top,G,True)
def names(smi):
    m=Chem.MolFromSmiles(smi);Chem.Kekulize(m)if not any(a.GetIsAromatic() for a in m.GetAtoms()) else 0
    if any(a.IsInRing() and not a.GetIsAromatic() for a in m.GetAtoms()):
        r=ring(m)
        if r:return r
    a=chain(m);b=chain(m,True)
    return a if a and b and a[0]==b[0] else None
if __name__=='__main__':
    import json
    D0=json.load(open('nm.json'));ok=no=0
    for k in D0:
        for x in D0[k]:
            if k in('ez','benz1','benz2','het','ester','ether'):continue
            r=names(x[0])
            if not r:no+=1;print('범위 밖',k,x[1],end='; ');continue
            if x[1]==r[0]:ok+=1
            elif x[1] in r or r[0] in x[2]:ok+=1
            else:print('\n다름',k,x[1],x[2],r)
    print('\n같음',ok,'범위 밖',no)
