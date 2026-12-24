from vp import F
from vrx import *
from rdkit.Chem import rdCIPLabeler,Descriptors
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers,StereoEnumerationOptions
import os,math,warnings
warnings.filterwarnings('ignore')
B=collections.Counter();N=collections.Counter()
def bad(o,*a):
    k=o['id'].split('-')[0]
    B[k]+=1
    if B[k]<=6:print('X',o['id'],o['q'][:70],o.get('m') or o.get('m2') or '',a)
def ck(o,exp,got):
    N[o['id'].split('-')[0]]+=1
    if exp!=got:bad(o,'기대',exp,'답',got)
mir=lambda s:s.replace('@@','#1').replace('@','@@').replace('#1','@')
an=lambda o:o['o'][o['a']][0]
H=lambda s:Chem.AddHs(M(s))
def nH(m):return sum(a.GetTotalNumHs() for a in m.GetAtoms())
def lp(m):
    n=0
    for a in m.GetAtoms():
        v={'C':4,'N':5,'O':6,'F':7,'Cl':7,'Br':7,'I':7,'S':6,'P':5,'B':3}[a.GetSymbol()]
        b=sum(int(x.GetBondTypeAsDouble()) for x in a.GetBonds())+a.GetTotalNumHs();n+=(v-a.GetFormalCharge()-b)//2
    return n
def kk(s):
    m=M(s);Chem.Kekulize(m,clearAromaticFlags=True);return m
def hy(a):
    p=sum(1 for b in a.GetBonds() if b.GetBondTypeAsDouble()==2)+2*sum(1 for b in a.GetBonds() if b.GetBondTypeAsDouble()==3)
    return {0:'sp3',1:'sp2',2:'sp'}[p]
def ste(s):
    m=M(s);op=StereoEnumerationOptions(onlyUnassigned=False,unique=True,tryEmbedding=False)
    for a in m.GetAtoms():a.SetChiralTag(Chem.ChiralType.CHI_UNSPECIFIED)
    for b in m.GetBonds():b.SetStereo(Chem.BondStereo.STEREONONE)
    m=M(cn(m));return {Chem.MolToSmiles(x) for x in EnumerateStereoisomers(m,options=op)}
def centers(s):
    m=M(cn(s));return [i for i,_ in Chem.FindMolChiralCenters(M(s) if '@' in s else M(s),includeUnassigned=True,useLegacyImplementation=False)]
def cip(s):
    m=M(s);rdCIPLabeler.AssignCIPLabels(m);return m
for o in F['hcount']:ck(o,nH(M(o['m'])),o['a'])
for o in F['ccount']:ck(o,sum(a.GetSymbol()=='C' for a in M(o['m']).GetAtoms()),o['a'])
for o in F['form']:
    f=CalcMolFormula(M(o['m']));ck(o,f,an(o))
for o in F['lone']:
    m=kk(o['m']);ve=sum({'H':1,'C':4,'N':5,'O':6,'F':7,'Cl':7,'Br':7,'I':7,'S':6,'P':5,'B':3}[a.GetSymbol()]-a.GetFormalCharge() for a in Chem.AddHs(m).GetAtoms())
    ck(o,lp(m) if 'lone' in o['q'] else ve,o['a'])
for o in F['chx']:
    m=M(o['m']);k=re.search(r'\b(CH3|CH2|CH|C) carbon',o['q']).group(1);hn={'CH3':3,'CH2':2,'CH':1,'C':0}[k]
    w=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and a.GetTotalNumHs()==hn];ck(o,w if o['t']=='tap' else len(w),sorted(o['w']) if o['t']=='tap' else o['a'])
for o in F['isorel']:
    a,b=o['m2'];fa,fb=CalcMolFormula(M(a)),CalcMolFormula(M(b));e='Not isomers (different formulas)' if fa!=fb else 'The same compound' if cn(a)==cn(b) else 'Constitutional isomers';ck(o,e,an(o))
def ihd(s):
    c=lambda e:int((re.search(e+r'(?![a-z])(\d*)',s) or [0,0]).group(1) or 1) if re.search(e+r'(?![a-z])',s) else 0
    return (2*c('C')+2+c('N')-c('H')-c('F')-c('Cl')-c('Br')-c('I'))/2
for o in F['ihd']:
    f=re.search(r' of (C\S+)\?',o['q']);f=f.group(1) if f else CalcMolFormula(M(o['m']));ck(o,ihd(f),o['a'])
for o in F['sigpi']:
    m=kk(o['m']);h=Chem.AddHs(m);ck(o,h.GetNumBonds() if 'σ' in o['q'] else int(sum(b.GetBondTypeAsDouble()-1 for b in m.GetBonds())),o['a'])
for o in F['cistr']:
    S=ste(o['m']);ck(o,'Yes' if any('/' in x or '\\' in x for x in S) else 'No',an(o))
for o in F['hyb']:
    m=kk(o['m']);k=re.search(r'\bsp[23]?\b',o['q']);k=k and k.group(0)
    w=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and hy(a)==k]
    if 'carbons are there' in o['q']:ck(o,len(w),o['a'])
    elif o['t']=='tap' and 'carbon' in o['q']:ck(o,w,sorted(o['w']))
    elif 'bond angle' in o['q'] and k:ck(o,{'sp3':'109.5°','sp2':'120°','sp':'180°'}[k],an(o))
VE={'C':4,'N':5,'O':6,'F':7,'Cl':7,'Br':7,'I':7,'S':6,'P':5,'B':3,'H':1,'Al':3}
for o in F['fc']:
    m=re.match(r'(\w+) has (\d) bonds? and (\d) nonbonding electrons?',o['q'])
    if m:
        c=VE[m[1]]-int(m[2])-int(m[3]);g=o['a'] if o['t']=='number' else int(an(o).replace('−','-'));ck(o,c,g)
    elif o['t']=='number':print('?fc',o['q'][:90],o['a']) if B['fcq']<8 else 0;B['fcq']+=1
for o in F['rs']:
    m=cip(o['m']);L=[a.GetProp('_CIPCode') for a in m.GetAtoms() if a.HasProp('_CIPCode')];ck(o,L,[an(o)])
for o in F['center']:
    c=centers(o['m']);ck(o,len(c) if o['t']=='number' else sorted(c),o['a'] if o['t']=='number' else sorted(o['w']))
for o in F['stcount']:ck(o,len(ste(o['m'])),o['a'])
for o in F['rel']:
    a,b=[cn(x,True) for x in o['m2']]
    if cn(a)!=cn(b):e='Constitutional isomers' if CalcMolFormula(M(a))==CalcMolFormula(M(b)) else '?'
    else:e='The same compound' if a==b else 'Enantiomers' if cn(mir(a),True)==b else 'Diastereomers'
    ck(o,e,an(o))

for o in F['meso']:
    s=o['m'];ck(o,cn(s,True)==cn(mir(s),True),an(o).startswith('Yes'))
for o in F['ez']:
    m=cip(o['m']);L=[b.GetProp('_CIPCode') for b in m.GetBonds() if b.HasProp('_CIPCode')];ck(o,L,[an(o)])
def sig(s,e):
    m=M(s);r=list(Chem.CanonicalRankAtoms(m,breakTies=False,includeChirality=False))
    if e=='C':return len({r[a.GetIdx()] for a in m.GetAtoms() if a.GetSymbol()=='C'})
    return len({r[a.GetIdx()] for a in m.GetAtoms() if a.GetTotalNumHs()})
for o in F['nmrn']:
    if o['t']=='number':ck(o,sig(o['m'],'C' if '¹³C' in o['q'] else 'H'),o['a'])
    elif 'ratio' in o['q']:
        m=M(o['m']);r=list(Chem.CanonicalRankAtoms(m,breakTies=False,includeChirality=False));c=collections.Counter()
        for a in m.GetAtoms():
            if a.GetTotalNumHs():c[r[a.GetIdx()]]+=a.GetTotalNumHs()
        v=sorted(c.values(),reverse=True);g=math.gcd(*v);ck(o,' : '.join(str(x//g) for x in v),an(o))
for o in F['dept']:
    m=M(o['m']);r=list(Chem.CanonicalRankAtoms(m,breakTies=False,includeChirality=False));D={}
    for a in m.GetAtoms():
        if a.GetSymbol()=='C':D[r[a.GetIdx()]]=a.GetTotalNumHs()
    v=list(D.values());ck(o,sum(x in(1,3) for x in v) if 'UP' in o['q'] else sum(x==2 for x in v) if 'DOWN' in o['q'] else sum(x==0 for x in v),o['a'])
num=lambda s:[float(x.replace('−','-').replace('+','').replace(',','')) for x in re.findall(r'[−+-]?\d[\d,]*\.?\d*',s)]
for o in F['dG']:
    v=re.findall(r'(ΔH°|ΔS°)(?: =)? ([−+]?\d+)',o['q'])
    if len(v)==2:
        h,s=[float(x[1].replace('−','-')) for x in v];T=re.search(r'at (\d+) K',o['q'])
        if o['t']=='number' and T:ck(o,True,abs(h-int(T[1])*s/1000-o['a'])<.06)
        elif o['t']=='choice':ck(o,{(1,0):'Only at low temperature',(1,1):'At every temperature',(0,0):'At no temperature',(0,1):'Only at high temperature'}[(int(h<0),int(s>0))],an(o)) if 'favorable' in o['q'] else 0
        else:print('?dG',o['q'],o.get('a'))
for o in F['bde']:
    v=num(o['q'].split('(')[-1]) if '(' in o['q'] else []
    if len(v)==4:ck(o,v[0]+v[1]-v[2]-v[3],o['a'])
    elif len(v)==2:ck(o,v[0]-v[1],o['a'])
    else:print('?bde',o['q'],o['a'])
for o in F['rot']:
    q=o['q'];v=num(q);t=None
    if 'sample (c' in q:t=v[2]/(v[0]*v[1])
    elif 'What rotation does a' in q:t=v[0]*v[1]*v[2]
    elif 'What is its ee' in q:t=abs(v[1]/v[0])*100
    elif re.search(r'% ee of the',q):t=50+v[0]/2
    if t is None:print('?rot',q,o['a'],end=' | ')
    else:ck(o,True,abs(t-o['a'])<.06)
for o in F['rate']:
    v=num(o['q'][o['q'].index('multiplied'):]);k=o['q'].split(' reaction')[0];ck(o,v[0]*(v[1] if '2' in k else 1),o['a'])
PK={'HI':-10,'HBr':-9,'HCl':-7,'H3O⁺':-1.7}
print('본 것',sum(N.values()),dict(N));print('어긋남',dict(B))
