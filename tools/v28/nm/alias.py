# 맞는 이름을 더 받아 주기: 바꿔 쓴 이름을 만들고 OPSIN이 같은 구조라고 한 것만 넣음
import json,re,warnings;warnings.filterwarnings('ignore')
from py2opsin import py2opsin
from rdkit import Chem
D=json.load(open('nm.json'));fl=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s),isomericSmiles=False) if s else None
can=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s)) if s else None
nn=lambda s:re.sub(r"[\s\-,.()\[\]'’]",'',s.lower())
SW=[('(propan-2-yl)','isopropyl'),('propan-2-yl','isopropyl'),('isopropyl','propan-2-yl'),('isopropyl','(propan-2-yl)'),('ethenyl','vinyl'),('vinyl','ethenyl'),('methylidene','methylene'),('methylene','methylidene'),('ethanoate','acetate'),('acetate','ethanoate'),('methanoate','formate'),('ethanoic acid','acetic acid'),('acetic acid','ethanoic acid'),('ethanamide','acetamide'),('acetamide','ethanamide'),('methanamide','formamide'),('ethanenitrile','acetonitrile'),('ethanoyl','acetyl'),('propanoate','propionate'),('butanoate','butyrate'),('prop-2-enoate','acrylate'),('prop-2-enoate','propenoate'),('prop-2-enoic','propenoic'),('prop-2-enamide','propenamide'),('prop-2-enenitrile','propenenitrile'),('propene','prop-1-ene'),('propyne','prop-1-yne'),('isobutyl','2-methylpropyl'),('isobutyl','(2-methylpropyl)'),('(2-methylpropyl)','isobutyl'),('(butan-2-yl)','sec-butyl'),('sec-butyl','(butan-2-yl)'),('tert-butoxy','(2-methylpropan-2-yl)oxy'),('sulfanyl','thio'),('ethanone','ethan-1-one'),('ethan-1-one','ethanone'),('thiophenol','benzenethiol'),('-1-ol','ol'),('anol','an-1-ol'),('anone','an-1-one'),('anamine','an-1-amine'),('enecarb','ene-1-carb'),('anecarb','ane-1-carb')]
OM={'2':'o','3':'m','4':'p','o':'2','m':'3','p':'4'}
def ring3(n):
    o=[]
    m=re.match(r'^([234omp])-(\(?[a-z][a-z\-\(\)\d]*)$',n)
    if m and re.search(r'(toluene|phenol|aniline|anisole|benzoic acid|benzaldehyde|benzonitrile|acetophenone|propiophenone|benzamide|nitrobenzene|styrene|benzenethiol|benzenesulfonic|bromide|alcohol|amine)',n):o.append(OM[m.group(1)]+n[1:])
    for h in('toluene','phenol','aniline','anisole'):
        m=re.match(r'^([234])-(.*)'+h+'$',n)
    return o
AK={'*C':'methyl','*CC':'ethyl','*CCC':'propyl','*CCCC':'butyl','*CCCCC':'pentyl','*C(C)C':'isopropyl','*CC(C)C':'isobutyl','*C(C)CC':'sec-butyl','*C(C)(C)C':'tert-butyl','*C1CCCCC1':'cyclohexyl','*C1CCCC1':'cyclopentyl','*c1ccccc1':'phenyl','*C=C':'vinyl','*CC=C':'allyl','*Cc1ccccc1':'benzyl','*CC(C)(C)C':'neopentyl','*CCCCCC':'hexyl','*C1CC1':'cyclopropyl','*C1CCC1':'cyclobutyl'}
AK={Chem.CanonSmiles(k):v for k,v in AK.items()}
def two(s,pat,w):
    m=Chem.MolFromSmiles(s);h=m.GetSubstructMatches(Chem.MolFromSmarts(pat))
    if len(h)!=1:return []
    h=h[0];e=Chem.FragmentOnBonds(m,[m.GetBondBetweenAtoms(h[0],h[1]).GetIdx(),m.GetBondBetweenAtoms(h[1],h[2]).GetIdx()],dummyLabels=[(0,0),(0,0)])
    fr=[Chem.CanonSmiles(x) for x in Chem.MolToSmiles(e).split('.')];g=[AK.get(x) for x in fr if x in AK]
    core=[x for x in fr if x not in AK]
    if len(g)!=2 or len(core)!=1:return []
    a,b=g
    return ['di'+a+' '+w] if a==b and not re.match('sec|tert|iso|neo',a) else ['di'+a+' '+w,'di-'+a+' '+w] if a==b else [f'{a} {b} {w}',f'{b} {a} {w}']
def hal(s):
    m=Chem.MolFromSmiles(s);H=[a for a in m.GetAtoms() if a.GetSymbol() in('F','Cl','Br','I')]
    if len(H)!=1:return []
    x=H[0].GetIdx();c=H[0].GetNeighbors()[0].GetIdx();e=Chem.FragmentOnBonds(m,[m.GetBondBetweenAtoms(x,c).GetIdx()],dummyLabels=[(0,0)])
    fr=[Chem.CanonSmiles(y) for y in Chem.MolToSmiles(e).split('.')];g=[AK[y] for y in fr if y in AK]
    return [g[0]+' '+{'F':'fluoride','Cl':'chloride','Br':'bromide','I':'iodide'}[H[0].GetSymbol()]] if len(g)==1 and g[0] not in('phenyl',) else []
own={nn(a):x[1] for k in D for x in D[k] for a in[x[1],*x[2]]};C=[]
for k in D:
    for x in D[k]:
        c=set();L=[x[1],*x[2]]
        for _ in range(2):
            for n in L:
                for a,b in SW:
                    if a in n:c.add(n.replace(a,b,1) if a!='-1-ol' else n)
                for y in ring3(n):c.add(y)
            L=L+list(c)[:30] if _==0 else L
        if k=='ket':c|=set(two(x[0],'[#6]-[CX3](=O)-[#6]'.replace('(=O)','(=O)'),'ketone')) if False else set()
        s=x[0]
        if k in('ket','benz1','multi'):
            m=Chem.MolFromSmiles(s);h=m.GetSubstructMatches(Chem.MolFromSmarts('[#6;!R]-,:[CX3;!R](=O)-[#6]')) or m.GetSubstructMatches(Chem.MolFromSmarts('[#6]-[CX3;!R](=O)-[#6]'))
            if len({z[1] for z in h})==1:
                z=h[0];e=Chem.FragmentOnBonds(m,[m.GetBondBetweenAtoms(z[0],z[1]).GetIdx(),m.GetBondBetweenAtoms(z[1],z[3]).GetIdx()],dummyLabels=[(0,0),(0,0)]);fr=[Chem.CanonSmiles(q) for q in Chem.MolToSmiles(e).split('.')];g=[AK[q] for q in fr if q in AK]
                if len(g)==2:a,b=g;c|={'di'+a+' ketone','di-'+a+' ketone'} if a==b else {f'{a} {b} ketone',f'{b} {a} ketone'}
        if k in('ether','benz1'):
            c|=set(two(s,'[#6]-[OX2]-[#6]','ether'))|set(two(s,'[#6]-[SX2]-[#6]','sulfide'))
        if k in('halide','benz1','alkene'):c|=set(hal(s))
        C.append((k,x,[a for a in c if a not in x[2] and a!=x[1]]))
U=sorted({a for _,_,L in C for a in L});P=dict(zip(U,py2opsin(U)));n=0;bad=[]
for k,x,L in C:
    for a in sorted(L,key=len):
        if not P[a] or any(nn(a)==nn(z) for z in[x[1],*x[2]]):continue
        if fl(P[a])!=fl(x[0]) or k=='ez' and can(P[a])!=can(x[0]):continue
        if own.get(nn(a),x[1])!=x[1]:bad.append((a,x[1],own[nn(a)]));continue
        own[nn(a)]=x[1];x[2].append(a);n+=1
json.dump(D,open('nm.json','w'),ensure_ascii=False);print('더한 이름',n,bad[:10])
for t in('hexan-2-one','1-bromopentane','2-methoxypentane','4-chlorotoluene','ethenylbenzene','p-bromophenol','(1-bromoethyl)cyclohexane','isopropyl butanoate','2-ethylcyclohexanol'):
    for k in D:
        for x in D[k]:
            if t in(x[1],*x[2]):print(x[1],x[2])
