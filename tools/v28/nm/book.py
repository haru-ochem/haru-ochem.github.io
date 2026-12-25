# 원서 문제에서 모은 분자를 이름 지어 단계에 나눔
import json,re,warnings,sys;warnings.filterwarnings('ignore')
import namer as N
from rdkit import Chem
from book_hand2 import H
cs=N.cs
# 원서 이름에만 나오는 가지
EX={'*C(C)CC':'(butan-2-yl)','*CC(C)C':'(2-methylpropyl)','*C=C':'ethenyl','*C#C':'ethynyl','*C(C)=O':None}
N.FR.update({cs(k):v for k,v in EX.items() if v})
ISO={'(propan-2-yl)':'isopropyl','(butan-2-yl)':'sec-butyl','(2-methylpropyl)':'isobutyl','ethenyl':'vinyl'}
N.skey=lambda n:re.sub(r'^\(|^tert-|^sec-','',n) if n!='(2-methylpropyl)' else 'methylpropyl'
def cite(subs,iso,omit=False):
    g={}
    for l,n in subs:g.setdefault(ISO.get(n,n) if iso else n,[]).append(l)
    if any((n[0]=='(' or n.startswith(('tert','sec'))) and len(v)>1 for n,v in g.items()):return None
    out='';ks=sorted(g,key=N.skey)
    for n in ks:
        v=sorted(g[n]);t=N.MUL[len(v)]+n;t=t if omit else ','.join(map(str,v))+'-'+t
        out+=('-' if out and (not omit or n[0]=='(') and out[-1]!='-' else '')+t
    return out
N.cite=cite
suf0=N.suffix
def suffix(top,locs,n,unsat,short,cyc):
    en,yn=unsat
    if en and yn:
        if top or cyc:return None
        L=lambda v:','.join(map(str,v));return N.ST[n]+('a' if len(en)>1 else '')+f"-{L(en)}-{N.MUL[len(en)]}en-{L(yn)}-{N.MUL[len(yn)]}yne"
    return suf0(top,locs,n,unsat,short,cyc)
N.suffix=suffix
def names(s):
    m=Chem.MolFromSmiles(s);R=[r for r in m.GetRingInfo().AtomRings() if not m.GetAtomWithIdx(r[0]).GetIsAromatic()]
    if len(m.GetRingInfo().AtomRings())>1:return None
    if R and not any(a.GetIsAromatic() for a in m.GetAtoms()):
        r=N.ring(m)
        # 고리의 탄소가 가장 긴 사슬보다 적으면 사슬이 모체(원서의 규칙)
        ch=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and not a.IsInRing()];lp=max((len(p) for p in N.paths(m,ch)),default=0) if ch else 0
        q=N.pg(m)
        if q is None:return None
        if q[0]:return r or N.chain(m)
        if r and len(R[0])>=lp:return r
        if len(R[0])>=lp:return None
        x=N.chain(m);return x
    a=N.chain(m);b=N.chain(m,True)
    return a if a and b and a[0]==b[0] else None
def bad(s):
    m=Chem.MolFromSmiles(s);H=lambda q:m.HasSubstructMatch(Chem.MolFromSmarts(q))
    return H('[CX4]([OH])[OH]') or H('[CX4]([OH])[F,Cl,Br,I,N]') or H('C=C[OH]') or H('C=C[NH2]') or H('[CX4](N)[F,Cl,Br,I]') or H('[CX4](N)N') or H('C#C[F,Cl,Br,I,O,N]') or H('[CX4;R]1[CX4;R]=[CX4;R]1')
A=json.load(open('hv.json'));NEW=json.load(open('new.json'));D0=json.load(open('nm0.json'));mk=D0
flat=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s),isomericSmiles=False)
have={flat(x[0]) for k in mk for x in mk[k]};HN={n for k in mk for x in mk[k] for n in[x[1],*x[2]]}
from py2opsin import py2opsin
rows=[(k,[a.strip() for a in l.split('|')]) for k in H for l in H[k].split('\n')];rows=[r for r in rows if 'x' not in r[1]]
U=sorted({n for _,a in rows for n in a});P=dict(zip(U,py2opsin(U)));OUT={k:[] for k in H};dup=0
for k,a in rows:
    s=next((P[n] for n in a if P[n]),None)
    if not s:print('못 풂',a);continue
    f=flat(s);[print('다름',a,n) for n in a if P[n] and flat(P[n])!=f];a=[a[0]]+[n for n in a[1:] if P[n] or n in('DMSO','DEET','BHT','tropone','coniine','epinephrine','amantadine','butylated hydroxytoluene','alpha-pyrone','gamma-pyrone','alpha-tetralone','spiropentane','norborneol','hydrindane') or re.match(r'^\d-\w+acetophenone',n)]
    if f in have and k!='ez':dup+=1;continue
    have.add(f);OUT[k].append([a[0],a[1:],s,1])
def cl(n,m):
    het={a.GetSymbol() for a in m.GetAtoms()}-{'C'};ar=any(a.GetIsAromatic() for a in m.GetAtoms());hal=het&{'F','Cl','Br','I'};oth=het-hal
    pre=re.search('hydroxy|oxo|amino|nitro|methoxy|ethoxy|propoxy|phenoxy',n)
    if ar and not re.search('oxy',n) and not oth:return 'benz1'
    if ar and re.search(r'(ol|al|one|acid|amine|amide|nitrile)$',n):return 'benz1'
    e=re.search(r'(-?en-?[\d,\-]*(di)?yne|yne|ene|ol|al|one|acid|amine|amide|nitrile|chloride|bromide|thiol|carbaldehyde|ane)$',n).group(1)
    if re.search('nitro',n):return 'multi'
    pg=e in('ol','al','one','acid','amine','amide','nitrile','chloride','bromide','thiol','carbaldehyde')
    if pg and (pre or hal and e in('ol','amine') or re.search(r'-en-|-yn-|dien-',n) and e in('ol','amine')):return 'multi'
    if e=='yne' or e.endswith('yne'):return 'alkyne'
    if e=='ene':return 'multi' if pre else 'alkene'
    if e=='ane':
        if pre:return 'ether' if re.fullmatch(r'[\d,\-]*(di)?(m|\()?.*(ethoxy|propoxy|phenoxy).*ane',n) and not hal else 'multi'
        if hal:return 'halide'
        if 'cyclo' in n and re.search(r'cyclo\w+ane$',n):return 'ring'
        return 'branch1' if len(re.findall(r'\d+',re.sub(r'\([^)]*\)','X',n)))==1 or re.fullmatch('[a-z]+',n) else 'branch2'
    return {'ol':'alcohol','al':'ald','carbaldehyde':'ald','one':'ket','acid':'acid','amine':'amine','amide':'amide','nitrile':'amide','chloride':'acyl','bromide':'acyl','thiol':'ether'}[e]
rej=[];DROP={'2,4,6-trinitrophenol'};DUP={'1-phenylbutane':'butylbenzene','1-phenylpentane':'pentylbenzene','1-phenylhexane':'hexylbenzene','2-methyl-1-phenylpropane':'isobutylbenzene','trifluorophenylmethane':'(trifluoromethyl)benzene'}
for f,txt,b,_ in A:
    if b!=2 or f in have:continue
    m=Chem.MolFromSmiles(f)
    if any(m.HasSubstructMatch(Chem.MolFromSmarts(q)) for q in('[CX4]([OH])O[#6]','[CX4](O)[Cl,Br,I,F]','[CX4](N)O','[CX4](N)N','C=C(N)','[CX4]([OH])[OH]')) or bad(f) or m.HasSubstructMatch(Chem.MolFromSmarts('*=*=*')) or m.HasSubstructMatch(Chem.MolFromSmarts('[R]#[R]')) and m.GetRingInfo().AtomRings() and len(m.GetRingInfo().AtomRings()[0])<8 or m.GetNumHeavyAtoms()>13:rej.append(f);continue
    n=names(f)
    if not n or n[0] in HN or re.search(r'methan(oyl|oic|amide|al|one|enitrile)|penta-1,2,3|tetra(ol|ene)|penta(ol|chloro|bromo)|hexa(chloro|bromo|hydroxy|ol$)|cyclobuta-1,3|carboxamide.*x|ethen-1-ol|triol$|trihydroxy|propa-1,2|-1,1-diol',n[0]):rej.append(f+' '+(n[0] if n else ''));continue
    if any(x in HN for x in n[1:]):n=[n[0]]+[x for x in n[1:] if x not in HN]
    k=cl(n[0],m);OUT.setdefault(k,[]).append([n[0],n[1:],f,2]);have.add(f)
# 스스로 붙인 관용 표현
CO={'1-phenylethanamine':[],'bromoethene':['vinyl bromide'],'iodoethene':['vinyl iodide'],'1,1-dichloroethene':['vinylidene chloride'],'dichloroethanoic acid':['dichloroacetic acid','2,2-dichloroacetic acid'],'2,2,2-trifluoroethanol':['trifluoroethanol'],'cyclopropylethene':['x']}
for k in OUT:
    for x in OUT[k]:
        if x[0] in CO:x[1]+=[z for z in CO[x[0]] if z!='x']
json.dump(OUT,open('book.json','w'),ensure_ascii=False)
# ── 단계마다 셋 배 이상: 원서 분자를 모두 넣고, 모자라면 규칙으로 만든 것에서 고루 채움
tot=0;F={}
for k in OUT:F[k]=OUT[k][:]
for k in set(NEW)|set(OUT):
    B=OUT.get(k,[]);used={flat(x[2]) for v in OUT.values() for x in v}|{n for v in OUT.values() for x in v for n in[x[0],*x[1]]}
    C=[x for x in NEW.get(k,[]) if x[0] not in used and not set(x[1])&used and x[0] not in DROP]
    need=max(0,3*len(D0.get(k,[]))-len(D0.get(k,[]))-len(B))
    if k in('ez','benz1','het','benz2') :need=max(need,int(len(C)*.8))
    if k=='ez':C.sort(key=lambda x:0)
    if need<len(C):C=[C[int(i*len(C)/need)] for i in range(need)] if need else []
    F[k]=[x[:3]+[2] if False else [x[0],x[1],x[2],x[3]] for x in B]+[[x[0],x[1],x[2],0] for x in C]
# E와 Z: 위에 모인 alkene에서 방향이 하나 있는 것을 골라 두 모양을 함께 넣음
from rdkit.Chem import rdCIPLabeler
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers
import random
def ezp(s,n,al):
    o=[]
    for m in EnumerateStereoisomers(Chem.MolFromSmiles(s)):
        m=Chem.MolFromSmiles(Chem.MolToSmiles(m));rdCIPLabeler.AssignCIPLabels(m)
        b=[x for x in m.GetBonds() if x.HasProp('_CIPCode')]
        if len(b)!=1 or any(a.HasProp('_CIPCode') for a in m.GetAtoms()):return None
        l=b[0].GetProp('_CIPCode');hh=b[0].GetBeginAtom().GetTotalNumHs()==1==b[0].GetEndAtom().GetTotalNumHs()
        if l not in 'EZ':return None
        o.append([f'({l})-'+n,[f'({l})-'+z for z in al if re.match(r'^[\d]',z) or z==n]+([{'E':'trans-','Z':'cis-'}[l]+n] if hh else []),Chem.MolToSmiles(m),1])
    return sorted(o) if len(o)==2 else None
C=[(x[2],x[0],x[1]) for k in('alkene','multi','acid','ket','ald','benz1') for x in F[k] if re.search(r'-en|ene$',x[0]) and 'cyclo' not in x[0] and len(x[0])<26 and re.match(r'^[\da-z]',x[0]) and not re.search('diene|triene|stilbene|azo|dioic',x[0])]+[(x[0],x[1],[]) for x in D0['alkene'] if 'cyclo' not in x[1] and 'diene' not in x[1]]
R=random.Random('EZ');R.shuffle(C);C.sort(key=lambda x:0 if x[1].endswith('ene') else 1);E0={x[1] for x in D0['ez']};pick=[];cnt={}
for s0,n,al in C:
    p=ezp(s0,n,al)
    if not p or any(x[0] in E0 for x in p):continue
    f=re.sub(r'[\d\-,]','',n);g='탄화수소' if n.endswith('ene') and not re.search('chloro|bromo|iodo',n) else '할로젠' if n.endswith('ene') else '작용기'
    if cnt.get(g,0)>=9 or cnt.get(f,0)>=2:continue
    cnt[g]=cnt.get(g,0)+1;cnt[f]=cnt.get(f,0)+1;pick+=p
F['ez']=OUT.get('ez',[])+sorted(pick,key=lambda x:(len(x[0]),x[0][3:],x[0]))
for k in F:F[k]=[x for x in F[k] if x[0] not in DUP]
has={x[0] for k in F for x in F[k]}
F['benz1']+=[[x[0],x[1],x[2],1] for x in NEW['benz1'] if x[0] in DUP.values() and x[0] not in has]
json.dump(F,open('new2.json','w'),ensure_ascii=False)
print({k:(len(D0.get(k,[])),len(OUT.get(k,[])),len(F[k])-len(OUT.get(k,[]))) for k in F},'모두',sum(map(len,F.values()))+sum(map(len,D0.values())))
