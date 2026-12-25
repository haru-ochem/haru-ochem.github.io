# 단계마다 새 분자 뽑기. 구조를 먼저 만들고 namer로 이름을 붙임
import json,re,itertools,collections
from rdkit import Chem
from namer import names,cs
D0=json.load(open('nm.json')) if not __import__('os').path.exists('nm0.json') else json.load(open('nm0.json'))
have={Chem.MolToSmiles(Chem.MolFromSmiles(x[0]),isomericSmiles=False) for k in D0 for x in D0[k]}
HN={n for k in D0 for x in D0[k] for n in[x[1],*x[2]]}
TG={'chain':2,'branch1':40,'branch2':75,'ring':75,'halide':95,'alkene':92,'ez':50,'alkyne':54,'alcohol':95,'ether':66,'amine':72,'ald':62,'ket':76,'acid':78,'ester':80,'amide':74,'acyl':46,'benz1':38,'benz2':125,'multi':92,'het':66}
def add(s,i,f,o='-'):
    """원자 i에 조각 f 붙이기"""
    m=Chem.RWMol(Chem.MolFromSmiles(s));g=Chem.MolFromSmiles(f);n=m.GetNumAtoms();c=Chem.RWMol(Chem.CombineMols(m,g));c.AddBond(i,n,Chem.BondType.SINGLE if o=='-' else Chem.BondType.DOUBLE)
    try:
        x=c.GetMol();Chem.SanitizeMol(x);return Chem.MolToSmiles(x)
    except Exception:return None
# 가지 달린 alkane 모두(탄소 1~10)
AL={1:{'C'}}
for n in range(2,11):AL[n]={r for s in AL[n-1] for i in range(n-1) if(r:=add(s,i,'C'))}
nH=lambda s:[a.GetIdx() for a in Chem.MolFromSmiles(s).GetAtoms() if a.GetSymbol()=='C' and a.GetTotalNumHs()>0]
def deco(S,F):return {r for s in S for i in nH(s) for f in F if(r:=add(s,i,*(f if isinstance(f,tuple) else (f,))))}
def unsat(S,t):
    out=set()
    for s in S:
        m=Chem.MolFromSmiles(s)
        for b in m.GetBonds():
            if b.GetBondType()!=Chem.BondType.SINGLE or b.GetBeginAtom().GetSymbol()!='C' or b.GetEndAtom().GetSymbol()!='C':continue
            e=Chem.RWMol(m);e.GetBondWithIdx(b.GetIdx()).SetBondType(t)
            try:x=e.GetMol();Chem.SanitizeMol(x);out.add(Chem.MolToSmiles(x))
            except Exception:pass
    # 고리 안의 삼중결합, 이어진 이중결합은 뺌
    return {s for s in out if not Chem.MolFromSmiles(s).HasSubstructMatch(Chem.MolFromSmarts('*=*=*')) and not Chem.MolFromSmiles(s).HasSubstructMatch(Chem.MolFromSmarts('[R]#[R]'))}
Db=Chem.BondType.DOUBLE;Tb=Chem.BondType.TRIPLE
rng=lambda a,b:set().union(*(AL[n] for n in range(a,b+1)))
RG={n:cs('C1'+'C'*(n-1)+'1') for n in range(3,9)}
def ringsub(sizes,k,F=('C','CC')):
    S={RG[n] for n in sizes};T=set(S)
    for _ in range(k):
        S={r for s in S for a in Chem.MolFromSmiles(s).GetAtoms() if a.IsInRing() and a.GetTotalNumHs() for f in F if(r:=add(s,a.GetIdx(),f))};T|=S
    return T
def bad(s):
    m=Chem.MolFromSmiles(s);H=lambda q:m.HasSubstructMatch(Chem.MolFromSmarts(q))
    return H('[CX4]([OH])[OH]') or H('[CX4]([OH])[F,Cl,Br,I,N]') or H('C=C[OH]') or H('C=C[NH2]') or H('[CX4](N)[F,Cl,Br,I]') or H('[CX4](N)N') or H('C#C[F,Cl,Br,I,O,N]') or H('[CX4;R]1[CX4;R]=[CX4;R]1')
P={}
A=[s for s in rng(4,11 if 11 in AL else 10)]
P['chain']=[('C'*11,['undecane']),('C'*12,['dodecane'])]
alk=[(s,names(s)) for s in A];alk+=[(s,names(s)) for s in ('CCCCC(CCCC)CCCC','CCCC(C(C)(C)C)CCCC','CC(C)CCCCCCCC','CCC(C)CCCCCCC','CCCC(C)CCCCCC','CCCCC(C)CCCCC','CCCCCC(C)CCCCC','CCCCC(CC)CCCCC','CCCC(CC)CCCCCC','CCC(CC)CCCCCCC','CCCCC(CCC)CCCCC','CCCC(CCC)CCCCCC','CCCCC(CCCC)CCCCC','CCCC(C(C)C)CCCC','CCCC(C(C)C)CCCCC','CCCCC(C(C)C)CCCC','CCCCC(C(C)C)CCCCC','CCCCC(C(C)(C)C)CCCC','CC(C)CCCCCCCCC','CCC(C)CCCCCCCC','CCCC(C)CCCCCCC','CCCCC(C)CCCCCC','CCCCC(CC)CCCCCC','CCCC(CC)CCCCCCC','CCC(CC)CCCCCCCC','CCCCCC(CC)CCCCC','CCCCCC(CCC)CCCCC','CCCC(C(C)(C)C)CCCCC')]
nsub=lambda n:len(re.findall(r'methyl|(?<!m)ethyl|propyl|butyl|propan-2-yl',n))+sum(len(x) for x in())
alk=[(s,n) for s,n in alk if n]
one=lambda n:len(re.findall(r'\d+',re.sub(r'\(propan-2-yl\)','iPr',n)))==1
P['branch1']=[x for x in alk if one(x[1][0]) and not re.fullmatch('[a-z]+',x[1][0])]
P['branch2']=[x for x in alk if not one(x[1][0]) and len(re.findall(r'\d+',x[1][0]))<=4 and re.search('yl',x[1][0])]
P['ring']=ringsub(range(3,9),2,('C','CC','CCC','C(C)C','C(C)(C)C'))|ringsub((5,6),3)
X=('F','Cl','Br','I')
P['halide']=deco(rng(3,7),X)|deco(deco(rng(2,5),('Cl','Br')),('Cl','Br','F'))|deco(ringsub((4,5,6,7),1),('Cl','Br','I'))
en=unsat(rng(4,8),Db);P['alkene']=en|unsat({s for s in en if len(s)<9},Db)|unsat(ringsub((4,5,6,7,8),2),Db)|{s for s in deco(unsat(rng(3,5),Db),('Cl','Br'))}
P['alkyne']=unsat(rng(5,9),Tb)|unsat({s for s in unsat(rng(6,8),Tb)},Tb)|deco(unsat(rng(4,6),Tb),('Cl','Br'))
P['alcohol']=deco(rng(5,8),('O',))|deco(deco(rng(4,6),('O',)),('O',))|deco(ringsub(range(3,9),2),('O',))
P['ald']={r for s in rng(3,7)|deco(rng(1,5),X[1:3]) for i in nH(s) if(r:=add(s,i,'C=O'))}|deco({r for s in ringsub((3,4,5,6,7),1) for a in Chem.MolFromSmiles(s).GetAtoms() if a.IsInRing() and a.GetTotalNumHs() if(r:=add(s,a.GetIdx(),'C=O'))},())|{r for s in ringsub((3,4,5,6,7),1) for a in Chem.MolFromSmiles(s).GetAtoms() if a.IsInRing() and a.GetTotalNumHs() if(r:=add(s,a.GetIdx(),'C=O'))}|{r for s in unsat(rng(3,6),Db) for i in nH(s) if(r:=add(s,i,'C=O'))}
def ox(S):return {r for s in S for a in Chem.MolFromSmiles(s).GetAtoms() if a.GetSymbol()=='C' and a.GetTotalNumHs()==2 and all(b.GetBondType()==Chem.BondType.SINGLE for b in a.GetBonds()) if(r:=add(s,a.GetIdx(),'O','='))}
P['ket']=ox(rng(5,8)|ringsub(range(4,9),2)|deco(rng(4,5),('Cl','Br'))|unsat(rng(5,7),Db)|unsat(ringsub((5,6,7),1),Db))|ox(ox(rng(5,7)))
def cx(S,f):return {r for s in S for i in nH(s) if(r:=add(s,i,f))}
rc=lambda S,f:{r for s in S for a in Chem.MolFromSmiles(s).GetAtoms() if a.IsInRing() and a.GetTotalNumHs() if(r:=add(s,a.GetIdx(),f))}
P['acid']=cx(rng(3,7)|deco(rng(1,4),X)|unsat(rng(3,6),Db),'C(=O)O')|rc(ringsub((3,4,5,6,7),1),'C(=O)O')|cx(cx(rng(2,6),'C(=O)O'),'C(=O)O')
P['multi']=set()
ket=ox(rng(4,6));P['multi']|=deco(ket,('O','Cl','Br','OC','N'))|cx(deco(rng(1,5),('O','N','OC','c1ccccc1')),'C(=O)O')|cx(ket,'C(=O)O')|deco(deco(rng(2,5),('O',)),('Cl','Br','F','N','OC'))|cx(deco(rng(2,4),('O',)),'C=O')|deco(unsat(rng(4,6),Db),('O',))|deco(unsat(rng(4,6),Tb),('O',))|deco(ox(ringsub((5,6),0)),('O','Cl','Br','N','OC'))|deco(deco(ringsub((5,6),0),('O',)),('Cl','Br','N','OC'))|cx(ket,'C=O')
prim=deco(rng(4,7),('N',))|deco(ringsub((3,4,5,6,7),1),('N',))|deco(deco(rng(3,5),('N',)),('N',));P['amine']=prim
P['amide']=cx(rng(4,6)|deco(rng(1,3),('Cl','Br'))|unsat(rng(3,4),Db),'C(N)=O')|cx(rng(4,7)|deco(rng(1,4),('Cl','Br','O'))|unsat(rng(3,4),Db),'C#N')|rc(ringsub((3,4,5,6),0),'C(N)=O')|rc(ringsub((3,4,5,6),1),'C#N')
P['acyl']=cx(rng(4,6)|deco(rng(1,3),('Cl','Br'))|unsat(rng(3,4),Db),'C(=O)Cl')|cx(rng(2,5),'C(=O)Br')|rc(ringsub((3,4,5,6),0),'C(=O)Cl')
P['ether']=deco(rng(4,7),('OC','OCC','OCCC'))|rc(ringsub((3,4,5,6,7),1),'OC')|rc(ringsub((4,5,6),0),'OCC')|deco(rng(4,7),('S',))|rc(ringsub((4,5,6,7),1),'S')|deco(deco(rng(2,4),('OC','OCC')),('OC',))
OUT={}
flat=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s),isomericSmiles=False)
seen=set(have)
def score(s,n):
    m=Chem.MolFromSmiles(s);return m.GetNumHeavyAtoms()+1.5*len(re.findall(r'\d',n))+.02*len(n)
POOL={}
for k in P:
    L=[]
    for x in P[k]:
        s,n=x if isinstance(x,tuple) else (x,None)
        if flat(s) in seen or bad(s):continue
        m=Chem.MolFromSmiles(s)
        if m.GetNumHeavyAtoms()>13:continue
        n=n or names(s)
        if not n or n[0] in HN:continue
        L.append((s,n))
    POOL[k]=L
# 단계에 맞지 않는 이름은 뺌
FIL={'ring':r'^(?!.*(propyl|butyl|propan).*(methyl|ethyl|propyl|butyl))','alkene':r'(ene)$','alkyne':r'yne$','alcohol':r'(ol)$','ald':r'(al|carbaldehyde)$','ket':r'one$','acid':r'acid$','amine':r'amine$','ether':r'.','acyl':r'(ide)$'}

import random
BADN=r'di\(propan|ditert|diisopropyl|cyclobutyl|cyclopropyl|cyclo(prop|but|oct)[a-z\-0-9]*.*(?=x)x|^cyclo\w+(ethene|propene)$|1-methoxy\w*-1-ol|1-methoxy(ethanol|cyclo\w+ol)|cyclo\w+yl(fluoro|iodo)?methane|bromocyclo\w+ylmethane|chlorocyclo\w+ylmethane|cyclo\w+yl-1-(iodo|bromo|chloro)|(bromo|chloro)-1-cyclo'
def okn(k,n):
    if re.search(BADN,n):return False
    if k in('halide','alkene','alkyne') and re.search(r'cyclo\w+yl',n):return False
    c=re.search(r'cyclo(prop|but|hept|oct)',n)
    if c:
        subs=len(re.findall(r'methyl|(?<!m)ethyl|propyl|butyl|propan-2-yl',n))
        if subs>1 or re.search('propyl|butyl|propan-2',n) and k!='ring' or c.group(1) in('oct',) and subs:return False
    if k=='halide' and re.search('fluoro',n) and re.search('chloro|bromo',n):return False
    if k=='halide' and re.search(r'1-bromo-1-chloro|1-chloro-1',n) and 'methyl' not in n and 'cyclo' not in n:return False
    if k=='alkyne' and re.search(r'-1,3-diyne',n):return False
    if k in('multi',) and not re.search('hydroxy|oxo|amino|methoxy|ol$|yn-|en-',n):return False
    if k=='multi' and re.search(r'^(\d-)?(bromo|chloro)[a-z0-9\-]*one$',n):return False
    if k=='multi' and re.search(r'^(\d-)?ethoxy|propoxy',n):return False
    if k=='multi' and re.search(r'amino\w*-?\d?-?one$|amino.*one$',n):return False
    return True
def choose(k,L,n):
    R=random.Random(k)
    if k in FIL:L=[x for x in L if re.search(FIL[k],x[1][0])]
    L=[x for x in L if okn(k,x[1][0])]
    g=collections.defaultdict(list)
    # 같은 틀(번호만 다른 이름)끼리 묶고, 틀 안에서는 번호를 고루
    for x in sorted(L,key=lambda x:x[1][0]):g[re.sub(r'[\d,\-]+','',x[1][0])].append(x)
    G=sorted(g.values(),key=lambda v:min(score(y[0],y[1][0]) for y in v))
    for v in G:R.shuffle(v)
    # 짧은 틀을 앞세우되, 모음이 한 틀에 몰리지 않게 돌아가며
    G=G[:max(30,int(n*.75))];out=[];r=0
    while len(out)<n and any(len(v)>r for v in G):
        for v in G:
            if len(v)>r and len(out)<n:out.append(v[r])
        r+=1
    return sorted(out,key=lambda x:(score(x[0],x[1][0]),x[1][0]))

# ── 틀로 만드는 것들: 이름|또 맞는 이름
T=collections.defaultdict(list)
def t(k,*L):
    for x in L:
        for y in (x.split('\n') if '\n' in x else [x]):
            a=[z.strip() for z in y.split('|') if z.strip()]
            if a and not any(z in HN for z in a):T[k].append((a[0],a[1:]))
def ez():
    from rdkit.Chem import rdCIPLabeler
    from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers
    R=random.Random('ez');C=[x for x in POOL0['alkene'] if not Chem.MolFromSmiles(x[0]).GetRingInfo().NumRings() and 'diene' not in x[1][0]]
    C+=[(s,names(s)) for s in ('CC=CC(C)=O','CC=CCO','CC=CCCl','CCC=CC=O','CCC=CC(=O)O','CC(C)=CC','CC=C(C)C(=O)O','CC=C(C)C=O','CC=CCCO','CCC=CCO','CC=CC(C)O','CCCC=CC(=O)O','CC=C(C)C(C)=O','CCC=CC(C)=O')]
    out=[]
    for s,n in C:
        if not n:continue
        for m in EnumerateStereoisomers(Chem.MolFromSmiles(s)):
            m=Chem.MolFromSmiles(Chem.MolToSmiles(m))
            rdCIPLabeler.AssignCIPLabels(m)
            b=[x for x in m.GetBonds() if x.HasProp('_CIPCode')]
            if len(b)!=1:continue
            lab=b[0].GetProp('_CIPCode') if b[0].HasProp('_CIPCode') else None
            if not lab:continue
            hh=b[0].GetBeginAtom().GetTotalNumHs()==1==b[0].GetEndAtom().GetTotalNumHs()
            al=[f'({lab})-'+z for z in n[1:]]+([{'E':'trans-','Z':'cis-'}[lab]+n[0]] if hh else [])
            out.append((re.sub(r'\W','',s),f'({lab})-'+n[0],al,Chem.MolToSmiles(m)))
    # 짝으로 함께
    g=collections.defaultdict(list)
    for x in out:g[x[0]].append(x)
    G=[v for v in g.values() if len(v)==2 and not any(y[1] in HN for y in v)];R.shuffle(G);G.sort(key=lambda v:len(v[0][0])>8)
    pick=[];cnt=collections.Counter()
    for v in G:
        f=re.sub(r'[\d,\-()EZ]','',v[0][1])
        if cnt[f]>=2:continue
        cnt[f]+=1;pick+=v
        if len(pick)>=TG['ez']:break
    for x in sorted(pick,key=lambda x:len(x[1])):T['ez'].append((x[1],x[2],x[3]))
def acyl_al(b):
    """규칙명 → 관용명"""
    return {'methanoate':'formate','ethanoate':'acetate','propanoate':'propionate','butanoate':'butyrate','2-methylpropanoate':'isobutyrate','2,2-dimethylpropanoate':'pivalate','prop-2-enoate':'acrylate','2-methylprop-2-enoate':'methacrylate','3-oxobutanoate':'acetoacetate'}.get(b)
def esters():
    AK=['methyl','ethyl','propyl','butyl','propan-2-yl','tert-butyl','phenyl','benzyl','cyclohexyl','cyclopentyl']
    AC=['methanoate','ethanoate','propanoate','butanoate','pentanoate','hexanoate','2-methylpropanoate','2-methylbutanoate','3-methylbutanoate','2,2-dimethylpropanoate','prop-2-enoate','but-2-enoate','but-3-enoate','3-oxobutanoate','2-chloropropanoate','3-chloropropanoate','2-bromopropanoate','2-oxopropanoate','4-oxopentanoate','3-hydroxybutanoate','2-hydroxypropanoate','2-methylpentanoate','3-methylpentanoate','4-methylpentanoate','cyclohexanecarboxylate','cyclopentanecarboxylate','cyclobutanecarboxylate','cyclopropanecarboxylate','benzoate','4-methylbenzoate','4-nitrobenzoate','4-chlorobenzoate','4-methoxybenzoate','2-chlorobenzoate','3-nitrobenzoate','4-hydroxybenzoate','4-aminobenzoate']
    C=[(a,b) for a in AK for b in AC if not(a in('phenyl','benzyl','cyclohexyl','cyclopentyl') and len(b)>12) and not (a in('butyl','tert-butyl','propan-2-yl','propyl') and re.search('benzoate|carboxyl|-3-|chlor|brom|oxo|hydroxy',b) and b!='benzoate')]
    R=random.Random('ester');L=[]
    for a,b in C:
        al=[];z=acyl_al(b)
        if z:al.append(f'{a} {z}')
        if a=='propan-2-yl':al+=['isopropyl '+x for x in [b]+([z] if z else [])]
        if b[0]=='4' and 'benzo' in b:al.append(f'{a} p{b[1:]}')
        if any(x in HN for x in [f'{a} {b}',*al]):continue
        L.append((f'{a} {b}',al))
    bya=collections.defaultdict(list);[bya[x[0].split(' ')[1]].append(x) for x in L];[R.shuffle(v) for v in bya.values()]
    out=[];r=0
    while len(out)<TG['ester']-6:
        for v in bya.values():
            if len(v)>r and len(out)<TG['ester']-6:out.append(v[r])
        r+=1
    T['ester']+=sorted(out,key=lambda x:len(x[0]))
    t('ester','dimethyl propanedioate|dimethyl malonate','dimethyl ethanedioate|dimethyl oxalate','diethyl ethanedioate|diethyl oxalate','dimethyl butanedioate|dimethyl succinate','diethyl butanedioate|diethyl succinate','dimethyl hexanedioate|dimethyl adipate')
def namides():
    AC=['methanamide','ethanamide','propanamide','butanamide','pentanamide','2-methylpropanamide','3-methylbutanamide'];CO={'methanamide':'formamide','ethanamide':'acetamide'}
    for b in AC:
        for g in('N-methyl','N-ethyl','N,N-dimethyl','N,N-diethyl','N-propyl','N-ethyl-N-methyl','N-phenyl','N-(propan-2-yl)'):
            if b[0] in '23':
                i='N,2-dimethylpropanamide' if False else None
                continue
            if b!='ethanamide' and g in('N-ethyl-N-methyl','N-phenyl','N-(propan-2-yl)','N-propyl') and not(b in('propanamide','methanamide') and g in('N-ethyl-N-methyl','N-phenyl')):continue
            al=[g+CO[b]] if b in CO else []
            if g=='N-(propan-2-yl)':al+=['N-isopropyl'+b]+(['N-isopropyl'+CO[b]] if b in CO else [])
            t('amide','|'.join([g+b]+al))
    t('amide','N-ethylbenzamide','N,N-diethylbenzamide','N-phenylbenzamide|benzanilide','p-methylbenzamide|4-methylbenzamide','p-nitrobenzamide|4-nitrobenzamide','p-chlorobenzamide|4-chlorobenzamide','m-nitrobenzamide|3-nitrobenzamide','o-hydroxybenzamide|2-hydroxybenzamide|salicylamide')
def namines():
    B={'propan-1-amine':3,'propan-2-amine':3,'butan-1-amine':4,'butan-2-amine':4,'pentan-1-amine':5,'pentan-2-amine':5,'hexan-1-amine':6,'cyclopentanamine':5,'cyclohexanamine':6}
    for b,n in B.items():
        for g in('N-methyl','N-ethyl','N,N-dimethyl','N,N-diethyl','N-ethyl-N-methyl'):
            if b in('pentan-2-amine','hexan-1-amine') and g not in('N-methyl','N,N-dimethyl'):continue
            t('amine',g+b)
    t('amine','dipropylamine|N-propylpropan-1-amine','tripropylamine|N,N-dipropylpropan-1-amine','dibutylamine|N-butylbutan-1-amine','diisopropylamine|N-(propan-2-yl)propan-2-amine|N-isopropylpropan-2-amine','diphenylamine|N-phenylaniline','N-ethylaniline','N,N-diethylaniline','N-ethyl-N-methylaniline','N-propylaniline','pentane-1,5-diamine|cadaverine','propane-1,3-diamine','propane-1,2-diamine','cyclohexane-1,4-diamine','cyclohexane-1,2-diamine')
def ethers():
    t('ether','ethyl isopropyl ether|2-ethoxypropane','butyl ethyl ether|1-ethoxybutane|ethyl butyl ether','tert-butyl ethyl ether|2-ethoxy-2-methylpropane|ethyl tert-butyl ether','dibutyl ether|1-butoxybutane','cyclopentyl methyl ether|methoxycyclopentane','cyclohexyl ethyl ether|ethoxycyclohexane','methyl vinyl ether|methoxyethene|methoxyethylene','ethyl vinyl ether|ethoxyethene','allyl methyl ether|3-methoxyprop-1-ene|3-methoxypropene','benzyl methyl ether|(methoxymethyl)benzene','isopropyl phenyl ether|phenyl propan-2-yl ether|isopropoxybenzene|(propan-2-yloxy)benzene','phenyl propyl ether|propoxybenzene','dibenzyl ether','dicyclohexyl ether','2-ethyloxirane|1,2-epoxybutane','2-ethyl-2-methyloxirane','2,2,3-trimethyloxirane','2-ethyl-3-methyloxirane','2-propyloxirane|1,2-epoxypentane','2-phenyloxirane|styrene oxide','2-(chloromethyl)oxirane|epichlorohydrin','2-vinyloxirane|2-ethenyloxirane','2-methyltetrahydrofuran|2-methyloxolane','3-methyltetrahydrofuran|3-methyloxolane','tetrahydropyran|oxane','1,3-dioxolane','oxetane','thiirane','dipropyl sulfide','ethyl propyl sulfide','butyl methyl sulfide','isopropyl methyl sulfide|methyl propan-2-yl sulfide','diisopropyl sulfide','methyl phenyl sulfide|thioanisole','ethyl phenyl sulfide','diphenyl sulfide','cyclohexyl methyl sulfide','dimethyl disulfide','diethyl disulfide','tetrahydrothiophene|thiolane')
def acyls():
    t('acyl','pentanoic anhydride|valeric anhydride','hexanoic anhydride','2-methylpropanoic anhydride|isobutyric anhydride','2,2-dimethylpropanoic anhydride|pivalic anhydride','ethanoic propanoic anhydride|acetic propionic anhydride|acetic propanoic anhydride','ethanoic methanoic anhydride|acetic formic anhydride','butanoic ethanoic anhydride|acetic butyric anhydride|acetic butanoic anhydride','maleic anhydride','phthalic anhydride','trifluoroethanoic anhydride|trifluoroacetic anhydride','propanedioyl dichloride|malonyl chloride','butanedioyl dichloride|succinyl chloride','pentanedioyl dichloride|glutaryl chloride','benzoyl bromide','phenylacetyl chloride|2-phenylacetyl chloride|phenylethanoyl chloride|2-phenylethanoyl chloride')
    for x in('chloro','bromo','fluoro','methoxy','nitro','methyl'):
        for l,p in(('2','o'),('3','m'),('4','p')):
            if x in('nitro','methyl') and l=='4' or x=='methoxy' and l!='4' or x=='fluoro' and l!='4':continue
            t('acyl',f'{l}-{x}benzoyl chloride|{p}-{x}benzoyl chloride')
def benz1():
    t('benz1','butylbenzene','pentylbenzene','hexylbenzene','isobutylbenzene|(2-methylpropyl)benzene','sec-butylbenzene|(butan-2-yl)benzene|2-phenylbutane','cyclopentylbenzene|phenylcyclopentane','cyclopropylbenzene|phenylcyclopropane','allylbenzene|(prop-2-en-1-yl)benzene|3-phenylprop-1-ene|3-phenylpropene','benzyl fluoride|(fluoromethyl)benzene','benzyl iodide|(iodomethyl)benzene','(2-bromoethyl)benzene|1-bromo-2-phenylethane','(2-chloroethyl)benzene|1-chloro-2-phenylethane','(1-bromoethyl)benzene|1-bromo-1-phenylethane','(1-chloroethyl)benzene|1-chloro-1-phenylethane','(trifluoromethyl)benzene|benzotrifluoride','triphenylmethane','1,2-diphenylethane|bibenzyl','1,1-diphenylethane','nitrosobenzene','phenylhydrazine','phenyl isocyanate','benzyl cyanate|x','1-phenylethanol|1-phenylethan-1-ol','1-phenylpropan-1-ol','2-phenylpropan-2-ol','2-phenylpropan-1-ol','3-phenylpropan-1-ol','4-phenylbutan-1-ol','3-phenylprop-2-en-1-ol|cinnamyl alcohol','diphenylmethanol|benzhydrol','triphenylmethanol','2-phenylpropanal','3-phenylpropanal|hydrocinnamaldehyde','1-phenylbutan-1-one|butyrophenone','2-methyl-1-phenylpropan-1-one|isobutyrophenone','4-phenylbutan-2-one|benzylacetone','4-phenylbut-3-en-2-one|benzalacetone','1,3-diphenylprop-2-en-1-one|chalcone','2-phenylpropanoic acid','3-phenylpropanoic acid|hydrocinnamic acid','4-phenylbutanoic acid','3-phenylprop-2-enoic acid|cinnamic acid','diphenylacetic acid|2,2-diphenylacetic acid|diphenylethanoic acid','benzenesulfonyl chloride')
    T['benz1']=[x for x in T['benz1'] if 'x' not in x[1]]
def benz2():
    H='fluoro chloro bromo iodo'.split();O={'2':'o','3':'m','4':'p'}
    PA={'toluene':(H+['nitro'],'methyl'),'phenol':(H+['ethyl','nitro','methoxy'],'hydroxy'),'aniline':(H+['methyl','ethyl','nitro','methoxy'],'amino'),'benzoic acid':(H+['methyl','nitro','hydroxy','amino','methoxy'],None),'benzaldehyde':(H+['methyl','nitro','hydroxy','methoxy'],None),'anisole':(H+['methyl','nitro'],'methoxy'),'benzonitrile':(['chloro','bromo','methyl','nitro'],None),'acetophenone':([],None)}
    R=random.Random('bz')
    def bname(S):
        """[(자리, 치환기)] → benzene 이름: 열두 방향을 모두 견줌"""
        best=None
        for s in range(6):
            for d in(1,-1):
                q=sorted((((l-1)*d+s)%6+1,n) for l,n in S);k=(sorted(l for l,_ in q),[l for _,l in sorted((n,l) for l,n in q)])
                if best is None or k<best[0]:best=(k,q)
        g=collections.defaultdict(list);[g[n].append(l) for l,n in best[1]]
        return '-'.join(','.join(map(str,sorted(g[n])))+'-'+{1:'',2:'di',3:'tri',4:'tetra'}[len(g[n])]+n for n in sorted(g))+'benzene'
    two=[]
    for p,(X,own) in PA.items():
        for x in X:
            for l in '234':
                al=[f'{l}-{x}{p}']+([bname([(1,own),(int(l),x)])] if own in('methyl','methoxy') else [])
                two.append((f'{O[l]}-{x}{p}',al,p))
    for i,x in enumerate(sorted(H+['nitro'])):
        for y in sorted(H+['nitro','ethyl'])[i:] if False else [y for y in sorted(H+['nitro','ethyl']) if y>=x]:
            if x==y=='nitro':pass
            for l in '234':
                if x==y:two.append((f'{O[l]}-di{x}benzene',[f'1,{l}-di{x}benzene'],'bb'))
                elif 'ethyl' not in(x,y):two.append((f'{O[l]}-{x}{y}benzene',[f'1-{x}-{l}-{y}benzene',f'{l}-{x}{y}benzene'],'bb'))
    for l in '234':two.append((f'{O[l]}-diethylbenzene',[f'1,{l}-diethylbenzene'],'bb'));two.append((f'{O[l]}-ethyltoluene',[f'{l}-ethyltoluene',f'1-ethyl-{l}-methylbenzene'],'toluene'))
    def low(S):
        """1번이 정해진 고리에서 (자리, 치환기)의 두 방향 가운데 작은 쪽"""
        A=[sorted(S),sorted((8-l,n) for l,n in S)]
        return min(A,key=lambda q:([l for l,_ in q],[l for _,l in sorted((n,l) for l,n in q)]))
    tri=[]
    for p,(X,own) in PA.items():
        if p in('benzonitrile','acetophenone'):continue
        for x in X:
            for y in X:
                if y<x:continue
                for a,b in itertools.permutations(range(2,7),2):
                    q=low([(a,x),(b,y)])
                    if x==y:
                        if x in('iodo',):continue
                        n=f"{q[0][0]},{q[1][0]}-di{x}{p}"
                    else:
                        if {x,y}&{'ethyl','iodo','fluoro'} or len({x,y}&set(H))==0:continue
                        q=sorted(q,key=lambda z:z[1]);n=f"{q[0][0]}-{q[0][1]}-{q[1][0]}-{q[1][1]}{p}"
                    al=[bname([(1,own),(a,x),(b,y)])] if own in('methyl','methoxy') else []
                    tri.append((n,al,p))
    tri=list({x[0]:x for x in tri}.values())
    for x in('chloro','bromo','fluoro','methyl','ethyl','methoxy'):
        for L in('1,2,3','1,2,4','1,3,5'):
            if (x,L)!=('methyl','1,3,5'):tri.append((f'{L}-tri{x}benzene',[],'bb'))
    for z in('1-bromo-2,4-dinitrobenzene','1-chloro-2,4-dimethylbenzene' ,'2,4,6-trichlorophenol','2,4,6-trinitrophenol|picric acid','2,4,6-trichloroaniline','2,4,6-tribromobenzoic acid','2,4,6-trimethylphenol','2,4,6-trimethylaniline','2,4,6-trimethylbenzaldehyde|mesitaldehyde','3,4,5-trihydroxybenzoic acid|gallic acid','isophthalic acid|benzene-1,3-dicarboxylic acid','benzene-1,3,5-triol|phloroglucinol','m-aminophenol|3-aminophenol','benzene-1,2-diamine|o-phenylenediamine','benzene-1,3-diamine|m-phenylenediamine','benzene-1,4-diamine|p-phenylenediamine'):a=z.split('|');tri.append((a[0],a[1:],'손'))
    fr=lambda L:[x for x in L if not any(z in HN for z in[x[0],*x[1]])]
    def rr(L,n):
        g=collections.defaultdict(list);[g[(x[2],re.sub(r'^[omp]-|\d|,|-','',x[0]))].append(x) for x in L];G=list(g.values());[R.shuffle(v) for v in G];R.shuffle(G);h=collections.defaultdict(list);[h[v[0][2]].append(v) for v in G];o=[];i=0
        flat2=[];M=max(len(v) for v in h.values())
        for r in range(20):
            for j in range(M):
                for v in h.values():
                    if len(v)>j and len(v[j])>r:flat2.append(v[j][r])
        return flat2[:n]
    hand=[x for x in fr(tri) if x[2]=='손'];n=TG['benz2']
    A=rr(fr(two),75);B=rr([x for x in fr(tri) if x[2]!='손'],n-75-len(hand))
    T['benz2']+=[x[:2] for x in A]+[x[:2] for x in sorted(B+hand,key=lambda x:len(x[0]))]
def het():
    L=[]
    for x,q in(('ethyl',''),('chloro',''),('bromo',''),('nitro',''),('methoxy',''),('fluoro','')):
        for l in '234':L.append(f'{l}-{x}pyridine')
    L=[x for x in L if x not in('2-nitropyridine','4-nitropyridine','4-fluoropyridine','3-ethylpyridine','2-ethylpyridine')]
    L+=['pyridin-2-amine|2-aminopyridine','pyridin-3-amine|3-aminopyridine','pyridin-4-amine|4-aminopyridine','pyridin-3-ol|3-hydroxypyridine','2,6-dimethylpyridine|2,6-lutidine','2,4-dimethylpyridine','3,5-dimethylpyridine','pyridine-2-carboxylic acid|picolinic acid','pyridine-4-carboxylic acid|isonicotinic acid','pyridine-3-carboxamide|nicotinamide|niacinamide','pyridine-3-carbaldehyde|nicotinaldehyde','4-(dimethylamino)pyridine|N,N-dimethylpyridin-4-amine|DMAP','pyridazine|1,2-diazine','3-methylfuran','2,5-dimethylfuran','2-methylthiophene','3-methylthiophene','2-bromothiophene','3-bromothiophene','2-chlorothiophene','2-nitrothiophene','2-nitrofuran','furan-2-carboxylic acid|2-furoic acid','thiophene-2-carbaldehyde','thiophene-2-carboxylic acid','2-methylpyrrole|2-methyl-1H-pyrrole','1-methylpyrrole|N-methylpyrrole|1-methyl-1H-pyrrole','pyrrole-2-carbaldehyde|1H-pyrrole-2-carbaldehyde','pyrazole|1H-pyrazole','2-methylimidazole|2-methyl-1H-imidazole','4-methylimidazole|4-methyl-1H-imidazole','2-methylpyrimidine','4-methylpyrimidine','5-bromopyrimidine','2-chloropyrimidine','purine','2-methylquinoline','4-methylquinoline','3-bromoquinoline','8-hydroxyquinoline|quinolin-8-ol','3-methylindole|3-methyl-1H-indole|skatole','2-methylindole|2-methyl-1H-indole','5-bromoindole|5-bromo-1H-indole','1-methylindole|N-methylindole|1-methyl-1H-indole','benzofuran|1-benzofuran','benzothiophene|1-benzothiophene','carbazole|9H-carbazole','1-methylnaphthalene','2-bromonaphthalene','1-nitronaphthalene','2-nitronaphthalene','1-chloronaphthalene','naphthalen-1-amine|1-naphthylamine','naphthalen-2-amine|2-naphthylamine','naphthalene-1-carboxylic acid|1-naphthoic acid','1,4-dimethylnaphthalene','2,6-dimethylnaphthalene','aziridine','azetidine','2-methylpiperidine','4-methylpiperidine','1-methylpiperidine|N-methylpiperidine','1-methylpyrrolidine|N-methylpyrrolidine','2-methylpyrrolidine','piperidin-4-one|4-piperidone','4-methylmorpholine|N-methylmorpholine','pyrrolidine-2-carboxylic acid|proline','1-methylpiperazine|N-methylpiperazine']
    t('het',*L)
POOL0=dict(POOL)
if __name__=='__main__':
    for f in(ez,esters,namides,namines,ethers,acyls,benz1,benz2,het):f()
    OUT={};used={n for v in T.values() for x in v for n in[x[0],*x[1]]}|HN;R=random.Random(1)
    for k in TG:
        A=T.get(k,[]);
        if k in('amine','amide','ether','acyl') :
            cap={'amine':40,'amide':34,'ether':38,'acyl':24}[k]
            if len(A)>cap:B=A[:];R.shuffle(B);B=set(x[0] for x in B[:cap]);A=[x for x in A if x[0] in B]
        need=TG[k]-len(A);C=[(x[1][0],x[1][1:],x[0]) for x in choose(k,[y for y in POOL.get(k,[]) if not set(y[1])&used],need)] if need>0 and k in POOL else []
        used|={n for x in C for n in[x[0],*x[1]]}
        OUT[k]=[[x[0],list(x[1]),x[2] if len(x)>2 else ''] for x in A+C]
        OUT[k].sort(key=lambda x:(len(re.sub(r'\W','',x[0]))+4*len(re.findall(r'\d',x[0])),x[0])) if k not in('het','benz1','benz2','ez') else 0
        print(k,TG[k],len(OUT[k]),'\n   ',' ; '.join(x[0] for x in OUT[k]))
    json.dump(OUT,open('new.json','w'),ensure_ascii=False);print(sum(map(len,OUT.values())))
