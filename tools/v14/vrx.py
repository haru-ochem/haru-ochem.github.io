# 변형 문제의 답을 반응 규칙으로 따로 계산해 맞춰 봄 (만들 때 쓴 도구와 따로 새로 짬)
from vlib import *
from rdkit import Chem,RDLogger
from rdkit.Chem import AllChem
import collections,itertools
RDLogger.DisableLog('rdApp.*')
def M(s):
    m=Chem.MolFromSmiles(s)
    if m is None:raise ValueError(s)
    return m
def cn(s,st=False):
    m=M(s) if isinstance(s,str) else s
    m=Chem.RemoveHs(m);return Chem.MolToSmiles(m,isomericSmiles=st)
C_={}
OP=Chem.MolFromSmarts
def app(sma,s):
    """가능한 생성물(원자 대응까지) 집합"""
    r=C_.get(sma) or C_.setdefault(sma,AllChem.ReactionFromSmarts(sma))
    S=[M(x) for x in (s if isinstance(s,(list,tuple)) else [s])]
    out=set()
    for p in r.RunReactants(tuple(S)):
        try:
            y=[]
            for m in p:Chem.SanitizeMol(m);y.append(cn(m))
            out.add('.'.join(sorted('.'.join(y).split('.'))))
        except Exception:pass
    return out
def rep(sma,s,mx=8):
    """더 반응할 곳이 없을 때까지"""
    cur={cn(s)};done=set()
    for _ in range(mx):
        n=set()
        for c in cur:
            y=set()
            for part in [c]:y|=app(sma,part)
            if y:n|=y
            else:done.add(c)
        if not n:break
        cur=n
    return done
big=lambda s:max(s.split('.'),key=lambda x:(M(x).GetNumHeavyAtoms(),len(x)))
def org(S):return {big(x) for x in S}
def nC(m,i):return sum(a.GetAtomicNum()==6 for a in m.GetAtomWithIdx(i).GetNeighbors())
def alk(m):return [(a,b) for a,b in m.GetSubstructMatches(Chem.MolFromSmarts('[C;!a]=[C;!a]'))]
def addHX(s,nu,anti=False,both=False,nu2=None):
    """C=C에 H와 Nu. 치환기가 많은 쪽에 Nu(anti면 적은 쪽)"""
    m=M(s);out=set()
    for a,b in alk(m):
        da,db=nC(m,a),nC(m,b)
        # conjugated aryl: benzylic 우선
        ar=lambda i:any(x.GetIsAromatic() for x in m.GetAtomWithIdx(i).GetNeighbors())
        ka,kb=(ar(a),da),(ar(b),db)
        for x,y,k,l in((a,b,ka,kb),(b,a,kb,ka)):
            if (k>=l) if not anti else (k<=l) :
                w=Chem.RWMol(m);w.GetBondBetweenAtoms(x,y).SetBondType(Chem.BondType.SINGLE)
                f=M(nu);q=Chem.RWMol(Chem.CombineMols(w,f));q.AddBond(x,m.GetNumAtoms(),Chem.BondType.SINGLE)
                if nu2:
                    q=Chem.RWMol(Chem.CombineMols(q,M(nu2)));q.AddBond(y,m.GetNumAtoms()+f.GetNumAtoms(),Chem.BondType.SINGLE)
                Chem.SanitizeMol(q);out.add(cn(q))
    return out
def elim(s,lg,mode):
    m=M(s);out={}
    for c,x in m.GetSubstructMatches(Chem.MolFromSmarts(f'[CX4][{lg}]')):
        for n in m.GetAtomWithIdx(c).GetNeighbors():
            if n.GetAtomicNum()==6 and n.GetHybridization()==Chem.HybridizationType.SP3 and n.GetTotalNumHs():
                w=Chem.RWMol(m);w.GetBondBetweenAtoms(c,n.GetIdx()).SetBondType(Chem.BondType.DOUBLE);w.RemoveAtom(x);Chem.SanitizeMol(w)
                p=cn(w);a=alk(M(p));z=M(p)
                sub=max(nC(z,i)-1+nC(z,j)-1+ (2 if any(y.GetIsAromatic() for k in(i,j) for y in z.GetAtomWithIdx(k).GetNeighbors()) else 0) for i,j in a)
                out[p]=sub
    if not out:return set()
    v=(max if mode=='z' else min)(out.values());return {p for p,k in out.items() if k==v}
SN2='[CX4:1][Cl,Br,I]>>[C:1]%s'
def deg(m,i):return nC(m,i)
def sn2(nu):
    def f(s):
        return org(app(SN2%nu,s))
    return f
def acetyl(r):return lambda s:app('[CX2H1:1]#[CX2:2]>>[C:1](%s)#[C:2]'%r,s)
OXI1='[CH2;X4:1][OX2H:2]>>[C:1]=[O:2]';OXI2='[CX4;H1:1]([#6:3])([#6:4])[OX2H:2]>>[C:1]([#6:3])([#6:4])=[O:2]';OXA='[CX3H1:1]=[O:2]>>[C:1](O)=[O:2]'
def oxid(s,acid):
    S={cn(s)}
    for r in (['[CH2X4:1]([#6:3])[OX2H:2]>>[C:1]([#6:3])=[O:2]',OXI2]+(['[CX3H1:1]([#6:3])=[O:2]>>[C:1]([#6:3])(O)=[O:2]'] if acid else [])):
        n=set()
        for x in S:n|=rep(r,x)
        S=n
    return S
def seq(*fs):
    def g(s):
        S={cn(s)}
        for f in fs:
            n=set()
            for x in S:n|=(f(x) if callable(f) else rep(f,x))
            S=n
        return org(S)
    return g
NAL='[C;!$(C(=O)[OX2,N,Cl]);!$([C]=[O].[OX2]):1]'
KET='[CX3;$([CX3]([#6,#1])=O),$([CX3H1](=O)),$([CX3H2](=O));!$([CX3](=O)[OX2,OX1-,N,Cl,Br,S]):1]=[OX1:2]'
def grig(R):return lambda s:rep(KET+'>>[C:1](%s)[O:2]'%R,s)
EPO='[CX4:1]1[OX2:3][CX4:2]1'
def epox(s,base):
    m=M(s);out=set()
    for a,o,b in m.GetSubstructMatches(Chem.MolFromSmarts('[CX4]1[OX2][CX4]1')):
        da,db=nC(m,a),nC(m,b)
        for x,y,k,l in((a,b,da,db),(b,a,db,da)):
            if (k<=l) if base else (k>=l):
                w=Chem.RWMol(m);w.RemoveBond(x,o);n=w.AddAtom(Chem.Atom(8));c=w.AddAtom(Chem.Atom(6));w.AddBond(x,n,Chem.BondType.SINGLE);w.AddBond(n,c,Chem.BondType.SINGLE);Chem.SanitizeMol(w);out.add(cn(w))
    return out
def enolate(s,E,mode):
    """α 탄소에 E. mode k: 덜 치환된 쪽, t: 더 치환된 쪽"""
    m=M(s);c=[]
    for a,_,__ in m.GetSubstructMatches(OP('[CX4;!H0][$([CX3]=[OX1]),$([CX2]#N)]=,#[OX1,NX1]')):c.append((nC(m,a),a))
    if not c:return set()
    v=(min if mode=='k' else max)(x[0] for x in c);out=set()
    for d,a in c:
        if d==v:
            w=Chem.RWMol(Chem.CombineMols(m,M(E)));w.AddBond(a,m.GetNumAtoms(),Chem.BondType.SINGLE);Chem.SanitizeMol(w);out.add(cn(w))
    return out
def semi(s,z):
    m=M(s);w=Chem.RWMol(m)
    for a,b in m.GetSubstructMatches(OP('[CX2]#[CX2]')):
        w.GetBondBetweenAtoms(a,b).SetBondType(Chem.BondType.DOUBLE)
    Chem.SanitizeMol(w);Chem.AssignStereochemistry(w,cleanIt=True,force=True,flagPossibleStereoCenters=True)
    for b in w.GetBonds():
        if b.GetBondTypeAsDouble()==2 and not b.IsInRing():
            u,v=b.GetBeginAtom(),b.GetEndAtom();N=[x.GetIdx() for x in u.GetNeighbors() if x.GetIdx()!=v.GetIdx()];L=[x.GetIdx() for x in v.GetNeighbors() if x.GetIdx()!=u.GetIdx()]
            if N and L:b.SetStereoAtoms(N[0],L[0]);b.SetStereo(Chem.BondStereo.STEREOCIS if z=='Z' else Chem.BondStereo.STEREOTRANS)
    return {Chem.MolToSmiles(w)}
def bzox(s):
    m=M(s);w=Chem.RWMol(m);rm=set();ad=[]
    for c,a in m.GetSubstructMatches(OP('c[CX4;!H0]')):
        st=[a];see={c,a}
        while st:
            x=st.pop();rm.add(x)
            for n in m.GetAtomWithIdx(x).GetNeighbors():
                if n.GetIdx() not in see:see.add(n.GetIdx());st.append(n.GetIdx())
        ad.append(c)
    for c in ad:
        f=w.AddAtom(Chem.Atom(6));o=w.AddAtom(Chem.Atom(8));h=w.AddAtom(Chem.Atom(8));w.AddBond(c,f,Chem.BondType.SINGLE);w.AddBond(f,o,Chem.BondType.DOUBLE);w.AddBond(f,h,Chem.BondType.SINGLE)
    for i in sorted(rm,reverse=True):w.RemoveAtom(i)
    Chem.SanitizeMol(w);return {cn(w)}
def halocleave(s):return org(app('[CH3][CX3:1](=[O:2])[#6:3]>>O[C:1](=[O:2])[#6:3]',s))
OZ='[C:1]=[C:2]>>([C:1]=O.[C:2]=O)'
def cleave(s,hard):
    S=rep(OZ,s)
    if hard:
        T=set()
        for x in S:
            y=[]
            for p in x.split('.'):
                q=sorted(rep('[CX3H1:1](=[O:2])[#6:3]>>[C:1](O)(=[O:2])[#6:3]',p))[0]
                if p=='C=O':continue
                y.append(q)
            T.add('.'.join(sorted(y)))
        S=T
    return S
def alkyne(s,f):
    m=M(s);out=set()
    for a,b in m.GetSubstructMatches(Chem.MolFromSmarts('[CX2]#[CX2]')):
        ha,hb=m.GetAtomWithIdx(a).GetTotalNumHs(),m.GetAtomWithIdx(b).GetTotalNumHs()
        for x,y,h,k in((a,b,ha,hb),(b,a,hb,ha)):
            if f=='hg' and h<=k or f=='hb' and h>=k:
                w=Chem.RWMol(m);w.GetBondBetweenAtoms(x,y).SetBondType(Chem.BondType.SINGLE);o=w.AddAtom(Chem.Atom(8));w.AddBond(x,o,Chem.BondType.DOUBLE);Chem.SanitizeMol(w);out.add(cn(w))
            if f=='hbr2' and h<=k:
                w=Chem.RWMol(m);w.GetBondBetweenAtoms(x,y).SetBondType(Chem.BondType.SINGLE)
                for _ in range(2):o=w.AddAtom(Chem.Atom(35));w.AddBond(x,o,Chem.BondType.SINGLE)
                Chem.SanitizeMol(w);out.add(cn(w))
    return out
def allylBr(s):
    m=M(s);P=Chem.MolFromSmarts('[CX4;!H0;$([CX4]c),$([CX4][CX3]=[CX3])]');out=set()
    for (a,) in m.GetSubstructMatches(P):
        w=Chem.RWMol(m);b=w.AddAtom(Chem.Atom(35));w.AddBond(a,b,Chem.BondType.SINGLE);Chem.SanitizeMol(w);out.add(cn(w))
    return out
def tertBr(s):
    m=M(s);L=[(nC(m,a.GetIdx()),a.GetIdx()) for a in m.GetAtoms() if a.GetAtomicNum()==6 and not a.GetIsAromatic() and a.GetTotalNumHs()];v=max(L)[0];out=set()
    for d,a in L:
        if d==v:
            w=Chem.RWMol(m);b=w.AddAtom(Chem.Atom(35));w.AddBond(a,b,Chem.BondType.SINGLE);Chem.SanitizeMol(w);out.add(cn(w))
    return out
OPS=['[CH3,CH2,CH1,CH0;X4;!$(C(F)(F)F);!$(C[N+])]','[OX2]','[NX3;!$(N(=O)=O);!$([N+])]','[Cl,Br,I,F]','c']
def direct(s):
    """치환기로 이끄는 자리. 돌려주는 값: (허용되는 자리 집합, 덜 막힌 자리만)"""
    m=M(s);ring=[r for r in m.GetRingInfo().AtomRings() if all(m.GetAtomWithIdx(i).GetIsAromatic() for i in r) and len(r)==6]
    best={}
    for r in ring:
        subs=[]
        for k,i in enumerate(r):
            for n in m.GetAtomWithIdx(i).GetNeighbors():
                if n.GetIdx() in r:continue
                j=n.GetIdx();z=n.GetAtomicNum()
                if n.GetIsAromatic():t=('op',2)
                elif z==6:
                    acc=any(b.GetBondTypeAsDouble()>1.5 and b.GetOtherAtom(n).GetAtomicNum() in(7,8) for b in n.GetBonds()) or sum(x.GetAtomicNum()==9 for x in n.GetNeighbors())==3
                    t=('m',0) if acc else ('op',2)
                elif z==7:
                    if n.GetFormalCharge()>0 or any(b.GetBondTypeAsDouble()>1.5 for b in n.GetBonds()):t=('m',0)
                    elif any(any(b.GetBondTypeAsDouble()>1.5 and b.GetOtherAtom(x).GetAtomicNum()==8 for b in x.GetBonds()) for x in n.GetNeighbors() if x.GetIdx()!=i):t=('op',3)
                    else:t=('op',4)
                elif z==8:t=('op',3) if any(any(b.GetBondTypeAsDouble()>1.5 for b in x.GetBonds()) and x.GetAtomicNum()==6 and not x.GetIsAromatic() for x in n.GetNeighbors() if x.GetIdx()!=i) else ('op',4)
                elif z==16:t=('m',0) if any(b.GetBondTypeAsDouble()>1.5 for b in n.GetBonds()) else ('op',3)
                else:t=('op',1)
                subs.append((k,t))
        top=max((t[1] for _,t in subs),default=0);S=collections.Counter()
        for k,t in subs:
            if t[1]<top:continue
            for d in((1,5,3) if t[0]=='op' else (2,4)):S[(k+d)%6]+=1
        F=[k for k in range(6) if m.GetAtomWithIdx(r[k]).GetTotalNumHs()]
        mx=max((S[k] for k in F),default=0);G=[k for k in F if S[k]==mx and mx]
        if not subs:G=F
        occ={k for k,_ in subs}
        cr=lambda k:((k+1)%6 in occ)+((k-1)%6 in occ)
        if G:
            c0=min(cr(k) for k in G);best[tuple(r)]=(top,[r[k] for k in G],[r[k] for k in G if cr(k)==c0])
    if not best:return [],[]
    t=max(v[0] for v in best.values());A=[];B=[]
    for v in best.values():
        if v[0]==t:A+=v[1];B+=v[2]
    return A,B
def eas(E,s):
    m=M(s);out=set()
    for a in direct(s)[1]:
        f=M(E);w=Chem.RWMol(Chem.CombineMols(m,f));w.AddBond(a,m.GetNumAtoms(),Chem.BondType.SINGLE);Chem.SanitizeMol(w);out.add(cn(w))
    return out
NO2='[N+](=O)[O-]';SO3='S(=O)(=O)O'
def aldol(s,cond):
    m=M(s);out=set();P=OP('[CX4;!H0][CX3](=[OX1])')
    parts=s.split('.');D=parts;A=parts
    for d in D:
        md=M(d)
        for a in A:
            if cond=='c' and not (d!=a):continue
            ma=M(a)
            for x,c1,o1 in md.GetSubstructMatches(P):
                for c2,o2 in ma.GetSubstructMatches(OP('[$([CX3H1]),$([CX3](=O)([#6])[#6])]=[OX1]')):
                    n=md.GetNumAtoms();w=Chem.RWMol(Chem.CombineMols(md,ma));w.AddBond(x,n+c2,Chem.BondType.SINGLE);w.GetBondBetweenAtoms(n+c2,n+o2).SetBondType(Chem.BondType.SINGLE)
                    if cond!='a':
                        if md.GetAtomWithIdx(x).GetTotalNumHs()<2:continue
                        w.RemoveBond(n+c2,n+o2);w.GetBondBetweenAtoms(x,n+c2).SetBondType(Chem.BondType.DOUBLE)
                    try:Chem.SanitizeMol(w);out.add(big(cn(w)))
                    except Exception:pass
    return out
def wittig(R):return lambda s:rep(KET+'>>[C:1]=%s'%R,s)
AC='[CX3:1](=[OX1:2])'
RXN={
'sn2cn':sn2('C#N'),'sn2oh':sn2('OC'),'sn2n3':sn2('N=[N+]=[N-]'),'sn2s':sn2('SC'),'sn1':sn2('OC'),
'e2z':lambda s:elim(s,'Cl,Br,I','z'),'e2h':lambda s:elim(s,'Cl,Br,I','h'),'dehyd':lambda s:elim(s,'OX2H','z'),
'hbr':lambda s:addHX(s,'Br'),'hbrr':lambda s:addHX(s,'Br',True),'br2':lambda s:addHX(s,'Br',nu2='Br'),
'hyd':lambda s:addHX(s,'O'),'oxym':lambda s:addHX(s,'O'),'hydb':lambda s:addHX(s,'O',True),'alkoxy':lambda s:addHX(s,'OC'),'halohy':lambda s:addHX(s,'O',nu2='Br'),
'h2':lambda s:rep('[C;!a:1]=[C;!a:2]>>[C:1][C:2]',s),'epox':lambda s:rep('[C;!a:1]=[C;!a:2]>>[C:1]1[C:2]O1',s),'diol':lambda s:rep('[C;!a:1]=[C;!a:2]>>[C:1](O)[C:2]O',s),'simm':lambda s:rep('[C;!a:1]=[C;!a:2]>>[C:1]1[C:2]C1',s),
'ozone':lambda s:cleave(s,0),'kmno4':lambda s:cleave(s,1),
'hgalk':lambda s:alkyne(s,'hg'),'hbalk':lambda s:alkyne(s,'hb'),'hbr2':lambda s:alkyne(s,'hbr2'),
'lind':lambda s:semi(s,'Z'),'dissm':lambda s:semi(s,'E'),
'acetme':acetyl('C'),'acetet':acetyl('CC'),'acetbn':acetyl('Cc1ccccc1'),
'nbs':allylBr,'radbr':tertBr,
'pbr3':lambda s:rep('[CX4:1][OX2H]>>[C:1]Br',s),'socl2':lambda s:rep('[CX4:1][OX2H]>>[C:1]Cl',s),'tscl':lambda s:rep('[CX4:1][OX2H:2]>>[C:1][O:2]S(=O)(=O)c1ccc(C)cc1',s),
'mgx':lambda s:rep('[#6:1][Br,Cl,I]>>[#6:1][2H]',s),'coup':lambda s:rep('[c,$(C=C):1][Br,I]>>[*:1]c1ccccc1',s),
'pcc':lambda s:oxid(s,0),'cr6':lambda s:oxid(s,1),'ox2':lambda s:oxid(s,1),
'will':lambda s:rep('[OX2H:1][#6:2]>>C[O:1][#6:2]',s),'epob':lambda s:epox(s,1),'epoa':lambda s:epox(s,0),
'grig1':grig('C'),'grig2':grig('CC'),'grig11':grig('c1ccccc1'),
'no2red':lambda s:rep('[N+:1](=O)[O-]>>[N+0:1]',s),'clem':lambda s:rep(KET+'>>[C:1]',s),
'fca0':lambda s:eas('C(C)=O',s),'fca1':lambda s:eas('C(CC)=O',s),'fca2':lambda s:eas('C(=O)c1ccccc1',s),
'bzox':lambda s:bzox(s),
'nabh':lambda s:rep(KET+'>>[C:1][O:2]',s),
'lahe':lambda s:rep('[CX3:1](=[O:2])[OX2:4][#6:3]>>([C:1][O:2].[O:4][#6:3])',s),'aclah':lambda s:rep('[CX3:1](=[O:2])[OX2H]>>[C:1][O:2]',s),
'dibal':lambda s:rep('[CX3:1](=[O:2])[OX2][#6:3]>>[C:1]=[O:2]',s),'esgr':lambda s:rep('[CX3:1](=[O:2])[OX2][#6:3]>>[C:1](C)(C)[O:2]',s),
'acgr':lambda s:rep('[#6:1][Br,Cl,I]>>[#6:1]C(=O)O',s),
'nihyd':lambda s:rep('[CX2:1]#[NX1]>>[C:1](=O)O',s),'nilah':lambda s:rep('[CX2:1]#[NX1:2]>>[C:1][N:2]',s),'nigr':lambda s:rep('[CX2:1]#[NX1]>>[C:1](=O)C',s),
'cyan':lambda s:rep(KET+'>>[C:1](C#N)[O:2]',s),'hydra':lambda s:rep(KET+'>>[C:1](O)[O:2]',s),
'acetal':lambda s:rep(KET+'>>[C:1]1OCC[O:2]1',s),'deac':lambda s:rep('[CX4:1]([OX2][#6])[OX2][#6]>>[C:1]=O',s),
'imine0':lambda s:rep(KET+'>>[C:1]=NC',s),'imine1':lambda s:rep(KET+'>>[C:1]=Nc1ccccc1',s),
'wk':lambda s:rep(KET+'>>[C:1]',s),
'wit0':wittig('C'),'wit1':wittig('CC'),
'gil':lambda s:app('[C:1]=[C:2][C:3]=[O:4]>>C[C:1][C:2][C:3]=[O:4]',s),'meli':lambda s:app('[C:1]=[C:2][C:3]=[O:4]>>[C:1]=[C:2][C:3](C)[O:4]',s),
'fis':lambda s:rep('[CX3:1](=[O:2])[OX2H:3]>>[C:1](=[O:2])[O:3]C',s),'acsoc':lambda s:rep('[CX3:1](=[O:2])[OX2H]>>[C:1](=[O:2])Cl',s),
'clam':lambda s:rep('[CX3:1](=[O:2])Cl>>[C:1](=[O:2])N(C)C',s),'cles':lambda s:rep('[CX3:1](=[O:2])Cl>>[C:1](=[O:2])OCC',s),
'sap':lambda s:rep('[CX3:1](=[O:2])[OX2:4][#6:3]>>([C:1](=[O:2])O.[O:4][#6:3])',s),'amlah':lambda s:rep('[CX3:1](=O)[NX3:2]>>[C:1][N:2]',s),
'abr':lambda s:enolate(s,'Br','t'),'halof':halocleave,'lda':lambda s:enolate(s,'C','k'),
'aldol0':lambda s:aldol(s,'a'),'aldol1':lambda s:aldol(s,'d'),'caldol':lambda s:{x for x in aldol(s+'.O=Cc1ccccc1','c')},
'redam':lambda s:rep(KET+'>>[C:1]NC',s),'hofr':lambda s:rep('[#6:3][CX3](=O)[NX3H2:2]>>[#6:3][N:2]',s),
'gab':lambda s:rep('[CX4:1][Br,Cl,I]>>[C:1]N',s),'azam':lambda s:rep('[CX4:1][Br,Cl,I]>>[C:1]N',s),'cnam':lambda s:rep('[CX4:1][Br,Cl,I]>>[C:1]CN',s),
}
for k,r in enumerate(['Br','C#N','[H]','O','I','Cl']):
    RXN[f'sand{k}']=(lambda r:lambda s:rep('[c:1][NX3H2]>>[c:1]'+('' if r=='[H]' else r),s))(r)
for k,E in enumerate(['Br',NO2,'Cl',SO3]):
    for a in 'pm':RXN[f'eas{a}{k}']=(lambda E:lambda s:eas(E,s))(E)
def snar(nu):
    def f(s):
        m=M(s);out=set()
        for a,x in m.GetSubstructMatches(OP('c[F,Cl]')):
            r=[r for r in m.GetRingInfo().AtomRings() if a in r][0];k=r.index(a)
            if any(any(n.GetIdx() not in r and (n.GetFormalCharge()>0 or any(b.GetBondTypeAsDouble()==3 for b in n.GetBonds())) for n in m.GetAtomWithIdx(r[(k+d)%6]).GetNeighbors()) for d in(1,3,5)):
                f0=M(nu);w=Chem.RWMol(Chem.CombineMols(m,f0));w.AddBond(a,m.GetNumAtoms(),Chem.BondType.SINGLE);w.RemoveAtom(x);Chem.SanitizeMol(w);out.add(cn(w))
        return out
    return f
RXN['snar0']=snar('OC');RXN['snar1']=snar('NC');RXN['snar2']=snar('O')
def enam(s):
    m=M(s);out={}
    for a,c,o in m.GetSubstructMatches(OP('[CX4;!H0][CX3]=[OX1]')):
        w=Chem.RWMol(Chem.CombineMols(m,M('N1CCCC1')));w.GetBondBetweenAtoms(a,c).SetBondType(Chem.BondType.DOUBLE);w.AddBond(c,m.GetNumAtoms(),Chem.BondType.SINGLE);w.RemoveAtom(o);Chem.SanitizeMol(w);out[cn(w)]=nC(m,a)
    return {k for k,v in out.items() if v==min(out.values())}
RXN['enam']=enam
def hbreth(s):
    return rep('[CX4:1][OX2:2][#6:3]>>[C:1]Br.[O:2][#6:3]',s) | rep('[CX4:1][OX2:2][#6:3]>>[C:1]Br.[O:2][#6:3]',s)
def hbreth(s):
    S={cn(s)};S={y for x in S for y in rep('[CX4:1][OX2;!H1:2][#6:3]>>([C:1]Br.[O:2][#6:3])',x)}
    return {y for x in S for y in rep('[CX4:1][OX2H]>>[C:1]Br',x)}
RXN['hbreth']=hbreth
def bv(s):
    m=M(s);best={}
    R=lambda i:(lambda a:3 if a.GetIsAromatic() else {0:5,1:4,2:2,3:1}.get(a.GetTotalNumHs(),1))(m.GetAtomWithIdx(i))
    for c,o in m.GetSubstructMatches(OP('[CX3;!$(C[OX2])]=[OX1]')):
        N=[x.GetIdx() for x in m.GetAtomWithIdx(c).GetNeighbors() if x.GetIdx()!=o]
        for n in N:
            w=Chem.RWMol(m);w.RemoveBond(c,n);z=w.AddAtom(Chem.Atom(8));w.AddBond(c,z,Chem.BondType.SINGLE);w.AddBond(z,n,Chem.BondType.SINGLE);Chem.SanitizeMol(w);best[cn(w)]=R(n)
    return {k for k,v in best.items() if v==max(best.values())} if best else set()
RXN['bv']=bv
def claisen(s):
    out=set()
    for p in app('[CX4;!H0:1][C:2](=[O:3])[O:4].[C:5](=[O:6])[OX2][#6:7]>>[C:1]([C:5]=[O:6])[C:2](=[O:3])[O:4]',[s,s]):out.add(big(p))
    return out
RXN['claisen']=claisen
cz=lambda s,k:cn(s,k in('lind','dissm'))
if __name__=='__main__':
    V,_=loadv();F={k:V[t][k] for t in V for k in V[t]}
    tot=bad=0;miss=[]
    for k,L in F.items():
        if k not in RXN:
            if any(o.get('rx') for o in L):miss.append(k)
            continue
        n=b=0;ex=[]
        for o in L:
            rx=o.get('rx');P=[x[0][1:] if x[0].startswith('§') else x[0] for x in (o.get('o') or [])]
            try:
                if o['t']=='draw':
                    st,pr=o['f'],o['g'];oth=[p[0] for p in o.get('p') or []];Y=RXN[k](st);good=cz(pr,k) in Y and not any(cz(x,k) in Y for x in oth)
                elif not rx:continue
                elif rx[0]=='?':
                    good=cz(rx[2],k) in RXN[k](P[o['a']]) and not any(cz(rx[2],k) in RXN[k](p) for i,p in enumerate(P) if i!=o['a'])
                    Y=[RXN[k](p) for p in P]
                elif rx[1]=='?':Y=RXN[k](rx[0]);good=cz(rx[2],k) in Y
                elif len(rx)==2:Y=RXN[k](rx[0]);good=cz(P[o['a']],k) in Y and not any(cz(p,k) in Y for i,p in enumerate(P) if i!=o['a'])
                else:continue
            except Exception as e:good=False;Y=repr(e)[:90]
            n+=1
            if not good:b+=1;ex.append((o['id'],rx or [o.get('f'),o.get('x'),o.get('g')],P[o['a']] if P else '',str(Y)[:200]))
        tot+=n;bad+=b
        if b:print(k,n,'어긋남',b);[print('   ',x) for x in ex[:4]]
    print('맞춰 본 것',tot,'어긋남',bad,'규칙 없는 묶음',miss)
