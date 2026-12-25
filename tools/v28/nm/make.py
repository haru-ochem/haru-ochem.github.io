import re,json,sys,itertools
from names import S
from py2opsin import py2opsin
from rdkit import Chem,RDLogger
import warnings;warnings.filterwarnings('ignore');RDLogger.DisableLog('rdApp.*')
NOPARSE={'pivaldehyde':1,'diacetyl':1,'TNT':1,'PABA':1,'GABA':1,'aspirin':1,'acetaminophen':1,'niacin':1}
ST='meth eth prop but pent hex hept oct non dec undec dodec'.split();NUM={k:i+1 for i,k in enumerate(ST)}
stem='('+'|'.join(sorted(ST,key=len,reverse=True))+')'
def old(n):
    o=set()
    m=re.match(r'^(.*?)(cyclo)?'+stem+r'(ane|an|a)?-([\d,]+)-(ene|yne|ol|one|amine|diene|diyne|diol|dione|diamine|triol|thiol|triene|diynes|enal|enoic acid|enamide)$',n)
    if m:
        p,c,s,a,l,e=m.groups();p=p or '';mid={'ene':'','yne':'','diene':'a','triene':'a','diyne':'a','enal':'','enoic acid':'','enamide':''}.get(e,a or '');o.add(f"{p}{'-' if p and p[-1] not in '-)' and not p.endswith(')') else ''}{l}-{c or ''}{s}{mid}{e}")
    m=re.match(r'^(.*?)(cyclo)?'+stem+r'-(\d)-(en|yn)-(\d)-(ol|one|amine)$',n)
    if m:
        p,c,s,a,u,b,e=m.groups();o.add(f"{p}{'-' if p and p[-1] not in '-)' else ''}{a}-{c or ''}{s}{u}-{b}-{e}")
    if re.search(r'\(propan-2-yl\)|propan-2-yl',n): o.add(n.replace('(propan-2-yl)','isopropyl').replace('propan-2-yl','isopropyl'))
    return o
rows=[]
for k,t,d,tp,L in S:
    for l in L.strip().split('\n') if L.strip() else []:
        a=[x.strip() for x in l.split('|')];rows.append([k,a[0],a[1:]])
NEW=json.load(open('new2.json'))
for k in NEW:
    for n,al,s,b in NEW[k]: rows.append([k,n,al])
GEN={n:s for k in NEW for n,al,s,b in NEW[k] if s};BK={n:b for k in NEW for n,al,s,b in NEW[k]}
U=sorted({x for r in rows for x in[r[1],*r[2]]}|{y for r in rows for x in[r[1],*r[2]] for y in old(x)})
P=dict(zip(U,py2opsin(U)));can=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s)) if s else None
flat=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s),isomericSmiles=False) if s else None
def kek(s):
    m=Chem.MolFromSmiles(s);Chem.Kekulize(m,clearAromaticFlags=True);z=Chem.MolToSmiles(m,kekuleSmiles=True)
    return z
# ── 이름을 조각마다 풀어 쓰기
SUB={'pentyl':'탄소 5개의 곧은 사슬','hexyl':'탄소 6개의 곧은 사슬','nitroso':'N=O','ethenyl':'CH=CH2','ethynyl':'C≡CH','methylidene':'=CH2','(butan-2-yl)':'CH(CH3)CH2CH3','(2-methylpropyl)':'CH2CH(CH3)2','(bromomethyl)':'CH2Br','(hydroxymethyl)':'CH2OH','(trifluoromethyl)':'CF3','cyano':'C≡N','(ethylsulfanyl)':'SCH2CH3','(methylsulfanyl)':'SCH3','allyl':'CH2CH=CH2','benzyl':'CH2C6H5','cyclohexyl':'육각 고리','cyclopentyl':'오각 고리','cyclobutyl':'사각 고리','cyclopropyl':'삼각 고리','phenoxy':'OC6H5','methyl':'CH3','ethyl':'CH2CH3','propyl':'CH2CH2CH3','(propan-2-yl)':'CH(CH3)2','isopropyl':'CH(CH3)2','tert-butyl':'C(CH3)3','chloro':'Cl','bromo':'Br','iodo':'I','fluoro':'F','hydroxy':'OH','oxo':'=O','amino':'NH2','methoxy':'OCH3','ethoxy':'OCH2CH3','nitro':'NO2','butyl':'CH2CH2CH2CH3','propoxy':'OCH2CH2CH3','vinyl':'CH=CH2','(chloromethyl)':'CH2Cl','(dimethylamino)':'N(CH3)2','phenyl':'benzene 고리(C6H5)','acetoxy':'OC(=O)CH3'}
subre='|'.join(re.escape(x) for x in sorted(SUB,key=len,reverse=True))
CNT={'di':'둘','tri':'셋','tetra':'넷'}
def josa(w,a,b):
    c=w[-1]
    if '가'<=c<='힣': return a if (ord(c)-0xAC00)%28 else b
    if w=='Br' or w.endswith('Cl'): return a
    return b
def locs(l):
    v=l.split(',');u=list(dict.fromkeys(v));return '과 '.join([', '.join(x+'번' for x in u[:-1]),u[-1]+'번']) if len(u)>1 else u[0]+'번'
def loc2(l):
    u=list(dict.fromkeys(l.split(',')));return ', '.join(x+'번' for x in u)
def parent(p):
    try:return parent0(p)
    except Exception:return None
def parent0(p):
    """주사슬과 접미사 → 풀이 줄들, 못 풀면 None"""
    m=re.match(r'^(cyclo)?'+stem+r'(.*)$',p)
    if not m:return None
    c,s,r=m.groups();n=NUM[s];head=f"{(c or '')+s}: "+(f"탄소 {n}개로 된 고리예요." if c else f"주사슬은 탄소 {n}개예요." if n>1 else "탄소는 1개예요.");out=[head]
    if r=='ane':return out+["-ane: 모두 단일결합이에요."]
    w=re.match(r'^(?:a)?-([\d,]+)-(di)?en-([\d,]+)-(di)?yne$',r)
    if w:
        f=lambda l,k:[f"{x}번과 {int(x)+1}번 탄소 사이가 {k}이에요." for x in l.split(',')]
        return out+[f"-{w.group(1)}-{w.group(2) or ''}en: "+' '.join(f(w.group(1),'이중결합')),f"-{w.group(3)}-{w.group(4) or ''}yne: "+' '.join(f(w.group(3),'삼중결합'))]
    r0=r;CC=lambda a,k:f"{a}번과 {int(a)+1}번 탄소 사이가 {k}이에요."
    m=re.match(r'^(ane|an|a)?(?:-([\d,]+)-)?(tetraene|triene|triyne|diene|diyne|dien|diyn|ene|yne|en|yn)?(.*)$',r)
    a,l,u,rest=m.groups()
    if u:
        k='이중결합' if 'en' in u else '삼중결합'
        if l: out.append(f"-{l}-{u}: "+(' '.join(CC(x,k) for x in l.split(',')) if len(l.split(','))==1 else f"{loc2(l)}에서 시작하는 {k}이 {CNT['di' if u[:2]=='di' else 'tetra' if u[:5]=='tetra' else 'tri']}이에요."))
        else: out.append(f"-{u}: "+(f"고리의 1번과 2번 사이가 {k}이에요." if c else (f"탄소 둘 사이가 {k}이에요." if n==2 else f"1번과 2번 탄소 사이가 {k}이에요.") if n<4 else f"1번 탄소에서 시작하는 {k}이에요."))
        l=None
    m=re.match(r'^(?:e)?(?:-([\d,]+)-)?(.*)$',rest) if rest else None
    e=''
    if m:
        l=m.group(1) or l;e=m.group(2)
    if not e: return out if not rest else None
    one={'ol':'OH','thiol':'SH','amine':'NH2'};two={'diol':('OH','둘'),'triol':('OH','셋'),'diamine':('NH2','둘')}
    if e in one:
        out.append(f"-{l+'-' if l else ''}{e}: "+(f"{l}번 탄소에 {one[e]}가 있어요." if l else f"{'고리의 1번 탄소' if c else '탄소'}에 {one[e]}가 있어요."))
    elif e in two: out.append(f"-{l}-{e}: {loc2(l)} 탄소에 {two[e][0]}가 하나씩, 모두 {two[e][1]}이에요.")
    elif e=='one': out.append(f"-{l+'-' if l else ''}one: "+(f"{l}번 탄소가 C=O예요." if l else ("고리의 1번 탄소가 C=O예요." if c else "그 탄소가 C=O예요." if n==1 else "1번 탄소가 C=O예요." if n==2 else "2번 탄소가 C=O예요. 자리가 하나뿐이라 번호를 적지 않아요.")))
    elif e=='dione': out.append(f"-{l}-dione: {loc2(l)} 탄소가 모두 C=O예요.")
    elif e=='al': out.append("-al: 1번 탄소가 CHO예요. 끝에만 오니 번호를 적지 않아요." if n>1 else "-al: 그 탄소가 CHO예요.")
    elif e=='dial': out.append("-dial: 양 끝 탄소가 모두 CHO예요.")
    elif e=='oic acid': out.append("-oic acid: 1번 탄소가 COOH예요." if n>1 else "-oic acid: 그 탄소가 COOH예요.")
    elif e=='dioic acid': out.append("-dioic acid: 양 끝 탄소가 모두 COOH예요.")
    elif e=='amide': out.append("-amide: 1번 탄소가 C(=O)N이에요.")
    elif e=='nitrile': out.append("-nitrile: 1번 탄소가 C≡N이에요. 이 탄소도 세요.")
    elif e=='dinitrile': out.append("-dinitrile: 양 끝 탄소가 모두 C≡N이에요.")
    elif e=='oyl chloride': out.append("-oyl chloride: 1번 탄소가 C(=O)Cl이에요.")
    elif e=='oyl bromide': out.append("-oyl bromide: 1번 탄소가 C(=O)Br이에요.")
    elif e=='dioyl dichloride': out.append("-dioyl dichloride: 양 끝 탄소가 모두 C(=O)Cl이에요.")
    elif e=='oate': out.append("-oate: 1번 탄소가 ester의 C=O예요.")
    elif e=='dioate': out.append("-dioate: 양 끝 탄소가 모두 ester의 C=O예요.")
    elif e=='oic anhydride': out.append("-oic anhydride: 같은 acyl 둘이 O 하나를 사이에 두고 이어져요.")
    elif e=='dioic anhydride': out.append("-dioic anhydride: 양 끝의 C=O가 O로 이어져 고리가 돼요.")
    else: return None
    return out
RING={'carboxamide':'C(=O)NH2','carbonyl bromide':'C(=O)Br','carbaldehyde':'CHO','carboxylic acid':'COOH','carbonitrile':'C≡N','carbonyl chloride':'C(=O)Cl','carboxylate':'ester의 C(=O)O','thiol':'SH'}
BZ={'benzoyl bromide':'benzene 고리에 C(=O)Br이 있어요. 그 탄소가 1번이에요.','acetophenone':'benzene 고리에 C(=O)CH3가 있어요. 그 탄소가 1번이에요.','propiophenone':'benzene 고리에 C(=O)CH2CH3가 있어요. 그 탄소가 1번이에요.','benzyl alcohol':'benzene 고리에 CH2OH가 있어요. 그 탄소가 1번이에요.','benzylamine':'benzene 고리에 CH2NH2가 있어요. 그 탄소가 1번이에요.','benzyl bromide':'benzene 고리에 CH2Br이 있어요. 그 탄소가 1번이에요.','benzenethiol':'benzene 고리에 SH가 있어요. 그 탄소가 1번이에요.','benzenesulfonic acid':'benzene 고리에 SO3H가 있어요. 그 탄소가 1번이에요.','styrene':'benzene 고리에 CH=CH2가 있어요. 그 탄소가 1번이에요.','biphenyl':'benzene 고리 둘이 단일결합으로 이어져요.','acetanilide':'NH에 CH3C=O와 benzene 고리가 붙어요. N이 붙은 고리 탄소가 1번이에요.','isoxazole':'O와 N이 이웃한 오각 고리예요. O가 1번, N이 2번이에요.','pyrazole':'N 둘이 이웃한 오각 고리예요. N이 1번과 2번이에요.','1,3-dioxolane':'O 둘이 1번과 3번에 든 오각 고리예요.','1,3-dioxane':'O 둘이 1번과 3번에 든 육각 고리예요.','anisole':'benzene 고리에 OCH3가 있어요. 그 탄소가 1번이에요.','benzonitrile':'benzene 고리에 C≡N이 있어요. 그 탄소가 1번이에요.','thiophene':'S가 든 오각 고리예요. S가 1번이에요.','pyrrole':'N이 하나 든 오각 고리예요. N이 1번이에요.','indole':'benzene과 pyrrole이 붙은 고리예요. N이 1번이에요.','quinoline':'benzene과 pyridine이 붙은 고리예요. N이 1번이에요.','pyrimidine':'N이 1번과 3번에 든 육각 고리예요.','piperidine':'N이 하나 든 포화 육각 고리예요. N이 1번이에요.','pyrrolidine':'N이 하나 든 포화 오각 고리예요. N이 1번이에요.','piperazine':'N 둘이 맞은편에 있는 포화 육각 고리예요.','morpholine':'O와 N이 맞은편에 있는 포화 육각 고리예요. O가 1번, N이 4번이에요.','tetrahydrofuran':'O가 든 포화 오각 고리예요. O가 1번이에요.','benzene':'benzene 고리예요.','toluene':'benzene 고리에 CH3가 있어요. 그 탄소가 1번이에요.','phenol':'benzene 고리에 OH가 있어요. 그 탄소가 1번이에요.','aniline':'benzene 고리에 NH2가 있어요. 그 탄소가 1번이에요.','benzoic acid':'benzene 고리에 COOH가 있어요. 그 탄소가 1번이에요.','benzaldehyde':'benzene 고리에 CHO가 있어요. 그 탄소가 1번이에요.','benzoyl chloride':'benzene 고리에 C(=O)Cl이 있어요. 그 탄소가 1번이에요.','pyridine':'N이 하나 든 육각 고리예요. N이 1번이에요.','furan':'O가 든 오각 고리예요. O가 1번이에요.','naphthalene':'benzene 고리 둘이 변 하나를 함께 써요.','imidazole':'N이 둘 든 오각 고리예요. H가 붙은 N이 1번이에요.','oxirane':'O가 든 삼각 고리예요. O가 1번이에요.','benzamide':'benzene 고리에 C(=O)NH2가 있어요.','benzoate':'benzene 고리의 COOH에서 온 ester예요.','acetamide':'CH3C(=O)N이에요.'}
def subs(s):
    """앞의 치환기들 → 줄들"""
    out=[];
    while s:
        m=re.match(r"^-?(?:((?:\d|N|o|m|p)(?:,(?:\d|N))*)-)?(di|tri|tetra)?("+subre+r')(?=-|$|[a-z(])-?',s)
        if not m:return None
        l,c,n=m.groups();g=SUB[n];nm=(l+'-' if l else '')+(c or '')+n.strip('()')
        if l in('o','m','p') and c=='di':w={'o':'1번과 2번(ortho)','m':'1번과 3번(meta)','p':'1번과 4번(para)'}[l];out.append(f"{nm}: {w}에 {g}{josa(g,'이','가')} 하나씩 있어요.")
        elif l in('o','m','p'):w={'o':'바로 옆(ortho, 2번)','m':'한 칸 건너(meta, 3번)','p':'맞은편(para, 4번)'}[l];out.append(f"{nm}: {w}에 {g}{josa(g,'이','가')} 있어요.")
        elif l and 'N' in l:out.append(f"{nm}: 질소에 {g}{josa(g,'이','가')} "+('둘 붙어요.' if c else '하나 붙어요.'))
        elif l and c:
            u=list(dict.fromkeys(l.split(',')));k=l.split(',')
            if len(u)==1:t=f"{u[0]}번 탄소에 {g}{josa(g,'이','가')} {CNT[c]}이에요." if c!='tri' else f"{u[0]}번 탄소에 {g}{josa(g,'이','가')} 셋이에요."
            elif len(u)==len(k):t=f"{loc2(l)} 탄소에 {g}{josa(g,'이','가')} 하나씩 있어요."
            else:t='. '.join(f"{x}번 탄소에 {g}{josa(g,'이','가')} "+{1:'하나',2:'둘'}[k.count(x)] for x in u)+'예요.' ;t=t.replace('. ',', ').replace('둘예요','둘이에요')
            out.append(f"{nm}: {t}")
        elif l:out.append(f"{nm}: {l}번 탄소에 {g}{josa(g,'이','가')} 있어요.")
        elif c:out.append(f"{nm}: {g}{josa(g,'이','가')} {CNT[c]}이에요.")
        else:out.append(f"{nm}: {g}{josa(g,'이','가')} 하나 있어요.")
        s=s[m.end():]
    return out
ETH={'methyl':'CH3','ethyl':'CH2CH3','propyl':'CH2CH2CH3','isopropyl':'CH(CH3)2','propan-2-yl':'CH(CH3)2','butyl':'탄소 4개의 곧은 사슬','allyl':'CH2CH=CH2','tert-butyl':'C(CH3)3','sec-butyl':'CH(CH3)CH2CH3','cyclohexyl':'육각 고리','cyclopentyl':'오각 고리','phenyl':'benzene 고리','vinyl':'CH=CH2','benzyl':'CH2C6H5','isobutyl':'CH2CH(CH3)2'}
def eth(x,tail):
    m=re.match(r'^(di|tri)?(.+)$',x);
    if m.group(1) and m.group(2) in ETH:g=ETH[m.group(2)];return[f"{x}: {tail} {g}{josa(g,'이','가')} "+('양쪽에 하나씩 있어요.' if m.group(1)=='di' else '셋 붙어요.')]
    out=[]
    for y in x.split(' '):
        if y not in ETH:return None
        g=ETH[y];out.append(f"{y}: {tail} {g}{josa(g,'이','가')} 하나 붙어요.")
    return out
TRIV=lambda n:not re.search(r'\d|yl|\(|nitro|chloro|bromo|sulf|mercapto|-|carbonate|oxide| ether|ketone|thio',n)
def desc(s):
    '''이름을 조각낼 수 없는 분자는 구조를 세어서 풀이'''
    m=Chem.MolFromSmiles(s);out=[];N1=['','하나','둘','셋','넷','다섯','여섯','일곱','여덟'];cn=lambda k:N1[k] if k<9 else f'{k}개'
    b=re.search(r'',''); R=m.GetRingInfo().AtomRings();sz={3:'삼각',4:'사각',5:'오각',6:'육각',7:'칠각',8:'팔각'}
    H=lambda q:len(m.GetSubstructMatches(Chem.MolFromSmarts(q)))
    g=[];k=sum(1 for r in R if len(r)==6 and all(m.GetAtomWithIdx(i).GetIsAromatic() and m.GetAtomWithIdx(i).GetSymbol()=='C' for i in r))
    if k:g.append('benzene 고리 '+cn(k))
    import collections as c_
    for (z,h),k in c_.Counter((len(r),''.join(sorted(m.GetAtomWithIdx(i).GetSymbol() for i in r if m.GetAtomWithIdx(i).GetSymbol()!='C'))) for r in R if not(len(r)==6 and all(m.GetAtomWithIdx(i).GetIsAromatic() and m.GetAtomWithIdx(i).GetSymbol()=='C' for i in r))).items():
        w=', '.join(f'{e} {cn(h.count(e))}' for e in dict.fromkeys(h));g.append((w+('이' if (ord(w[-1])-0xAC00)%28 else '가')+' 든 ' if h else '')+f"{sz.get(z,str(z)+'각')} 고리 {cn(k)}")
    if g:out.append('고리: '+', '.join(g)+(' 가 있어요.' if False else '가 있어요.' if g[-1][-1]=='나' else '이 있어요.'))
    G=[]
    for q,n in(('C(=O)[OH]','COOH'),('C(=O)OC(=O)','anhydride의 C(=O)OC(=O)'),('[#6]C(=O)O[#6;!$(C=O)]','ester'),('[#6]OC(=O)O[#6]','carbonate'),('[CX3H1](=O)[#6]','CHO'),('[#6][CX3](=O)[#6]','C=O'),('C(=O)N','amide의 C(=O)N'),('[CX4,c][OH]','OH'),('[NX3H2;!$(NC=O)]','NH2'),('[NX3H1;!$(NC=O);!R]','NH'),('C#N','C≡N'),('[N+](=O)[O-]','NO2'),('[#6][SH]','SH'),('S(=O)(=O)[OH]','SO3H'),('[F]','F'),('[Cl]','Cl'),('[Br]','Br'),('[I]','I'),('[#6;!a]=[#6;!a]','C=C'),('C#C','C≡C'),('[#6;!$(C=O)][OX2;!R][#6;!$(C=O)]','ether의 O'),('C(=O)[SX2][#6]','thioester의 C(=O)S'),('[SX2][SX2]','S–S'),('[SX3](=O)([#6])[#6]','S=O'),('[#6;!$(C=O)][SX2;!R][#6;!$(C=O)]','C 사이의 S')):
        k=H(q)
        if n=='carbonate' and k:G=[x for x in G if not x.startswith('ester')]
        if k:G.append(f'{n} {cn(k)}')
    if G:out.append('작용기: '+', '.join(G)+('가' if (ord(G[-1][-1])-0xAC00)%28==0 else '이')+' 있어요.')
    out.append(f"탄소는 모두 {sum(a.GetSymbol()=='C' for a in m.GetAtoms())}개예요.");return out
def ringname(n):
    b=re.search(r'bicyclo\[(\d)\.(\d)\.(\d)\](\w*)',n)
    if b:
        a=list(map(int,b.groups()[:3]));return[f"bicyclo: 두 고리가 탄소 둘을 함께 써요.",f"[{a[0]}.{a[1]}.{a[2]}]: 함께 쓰는 두 탄소 사이의 다리에 탄소가 {a[0]}개, {a[1]}개, {a[2]}개 있어요. 모두 {sum(a)+2}개예요."]
    b=re.search(r'spiro\[(\d)\.(\d)\]',n)
    if b:
        a=list(map(int,b.groups()));return["spiro: 두 고리가 탄소 하나만 함께 써요.",f"[{a[0]}.{a[1]}]: 함께 쓰는 탄소를 빼고 고리에 탄소가 {a[0]}개와 {a[1]}개 있어요. 모두 {sum(a)+1}개예요."]
    return []
def body(n):
    """전체 이름 → 줄들"""
    m=re.match(r'^\(([EZ])\)-(.*)$',n)
    if m:
        b=body(m.group(2));return b and b+[f"({m.group(1)}): 두 탄소에서 순위가 높은 것끼리 "+('반대쪽에 있어요.' if m.group(1)=='E' else '같은 쪽에 있어요.')]
    for t,w in((' ether','산소에'),(' sulfide','황에')):
        if n.endswith(t):
            b=eth(n[:-len(t)],w);return b and [f"{t.strip()}: "+('산소 하나가 두 탄소 사이에 있어요.' if t==' ether' else '황 하나가 두 탄소 사이에 있어요.')]+b
    if re.match(r'^[a-z-]+amine$',n) and not re.search(r'an-|ane|\d',n):
        b=eth(n[:-5].replace('ethylmethyl','ethyl methyl'),'질소에')
        if b:return['amine: 가운데가 질소예요.']+b
    m=re.match(r'^(\S+) (.*(?:oate|carboxylate|acetate))$',n)
    if m and (m.group(1) in ETH or m.group(1)[:2]=='di' and m.group(1)[2:] in ETH):
        a,r=m.groups();x=a[2:] if a[:2]=='di' else a;g=ETH[x];r2=r.replace('acetate','ethanoate') if r=='acetate' else r;b=body(r2)
        return b and ([f"acetate: ethanoate의 관용명으로, CH3C(=O)O예요."]+b if r=='acetate' else b)+[f"{a}: ester의 O에 {g}{josa(g,'이','가')} 붙어요."+(' 양쪽에 하나씩이에요.' if a[:2]=='di' else '')]
    w=re.match(r'^(pyridin|pyrimidin|furan|thiophen|pyrrol|naphthalen|pyrrolidin|piperidin|benzen|quinolin|cyclo(?:prop|but|pent|hex)an)(?:e)?-([\d,]+)-(di|tri)?(carboxylic acid|carboxamide|carbaldehyde|carbonitrile|amine|ol|one|carbonyl dichloride)$',n)
    if w and not(w.group(1)[:5]=='cyclo' and w.group(4) in('ol','amine','one')):
        h={'naphthalen':'benzene 고리 둘이 변 하나를 함께 써요.','benzen':'benzene 고리예요.','furan':BZ['furan'],'thiophen':BZ['thiophene'],'pyrrol':BZ['pyrrole'],'pyridin':BZ['pyridine'],'pyrimidin':BZ['pyrimidine'],'pyrrolidin':BZ['pyrrolidine'],'piperidin':BZ['piperidine'],'quinolin':BZ['quinoline']}.get(w.group(1)) or f"탄소 {NUM[w.group(1)[5:-2]]}개로 된 고리예요."
        g={'amine':'NH2','ol':'OH','one':'C=O','carbonyl dichloride':'C(=O)Cl','carboxamide':'C(=O)NH2'}.get(w.group(4)) or RING[w.group(4)]
        l=w.group(2);u=l.split(',')
        return[f"{w.group(1)}: {h}",f"-{l}-{w.group(3) or ''}{w.group(4)}: "+(f"{l}번 탄소가 C=O예요." if g=='C=O' else f"{loc2(l)} 탄소에 {g}{josa(g,'이','가') if g!='C≡N' else '이'} "+('있어요.' if len(u)==1 else '모두 '+{2:'둘',3:'셋'}[len(u)]+' 있어요.'))]
    # 치환기 + 모체
    for i in range(len(n)):
        p=n[i:]
        if i and n[i-1] not in '-)' and not re.match(r'[a-z(]',n[i]):continue
        b=None;c=re.match(r'^(cyclo)?'+stem+r'(?:ane|ene)('+'|'.join(RING)+r')$',p)
        if c:b=[f"{(c.group(1) or '')+c.group(2)}: 탄소 {NUM[c.group(2)]}개로 된 고리예요." if c.group(1) else f"{c.group(2)}: 주사슬은 탄소 {NUM[c.group(2)]}개예요.",f"-{c.group(3)}: "+(f"고리에 {RING[c.group(3)]}가 있어요." if c.group(1) else f"탄소에 {RING[c.group(3)]}가 있어요.").replace('C≡N가','C≡N이').replace('Cl가','Cl이')]
        elif p in BZ:b=[f"{p}: {BZ[p]}"]
        else:
            q=p.replace('propenoic','prop-2-enoic').replace('propenamide','prop-2-enamide').replace('propenenitrile','prop-2-enenitrile').replace('propenoate','prop-2-enoate').replace('propenoyl','prop-2-enoyl')
            b=parent(q)
        if not b:continue
        s=subs(n[:i]) if i else []
        if s is None:continue
        return b+s
    return None
# 관용명이나 풀 수 없는 것은 손으로
HAND=json.load(open('hand.json')) if __import__('os').path.exists('hand.json') else {}
A0=[];USED={};miss=[];OUT={};bad=0
for r in rows:
    k,n,al=r;base=can(P[n]) or can(GEN.get(n));base=base if k=='ez' or not base else flat(base)
    if not base:print('못 풂',n);bad+=1;continue
    A=[]
    for x in al+[y for z in[n,*al] for y in old(z)]:
        if x in A or x==n:continue
        c=can(P.get(x,''))
        if x in NOPARSE or c and flat(P[x])==flat(P[n]) and (c==base or k!='ez'):A.append(x)
        elif c is None and x in al and BK.get(n)==1:A.append(x)
        elif c is None:print('별명 못 풂',n,x)
        else:print('별명 다름',n,x)
    if n in GEN and P[n] and flat(P[n])!=flat(GEN[n]):print('구조와 이름이 다름',n,GEN[n]);bad+=1
    if n in GEN and '/' in GEN[n]+'' and can(GEN[n])!=base:print('E/Z 다름',n);bad+=1
    st=HAND.get(n) or body(n) or next((None if TRIV(n) else body(x) for x in al if re.search(r'^[\d]',x) and body(x)),None)
    if not st:
        for x in al:
            st=body(x)
            if st:st=[f"{n}: 통째로 외우는 관용명이에요. 규칙대로 쓰면 {x}."]+st;USED[n]=x;break
    if not st:
        rn=next((ringname(x) for x in [n,*al] if ringname(x) and not re.search('oxa|aza',x)),[]);al2=[x for x in al if re.search(r'\d',x)]
        st=rn+([f"{n}: 통째로 외우는 관용명이에요."+(f" 규칙대로 쓰면 {al2[0]}." if al2 else '')] if TRIV(n) else [f"다른 이름: {al2[0]}라고도 써요." if False else f"다른 이름: {al2[0]}"] if al2 else [])+(desc(P[n] or GEN.get(n)) if not rn else desc(P[n] or GEN[n])[1 if desc(P[n] or GEN[n])[0].startswith('고리') else 0:-1]);miss.append(n);A0.append((n,st))
    if not A0 and False:pass
    if re.search('N-|N,N',n): st=[re.sub(r'NH2가 있어요','N이 있어요',x) for x in st or []]
    OUT.setdefault(k,[]).append([kek(base),n,A,st or []])
# ── 탄소 번호: OPSIN이 준 자리 번호를 그림 원자 순서로 옮김
def cand(n):
    for x in [n,USED.get(n)]:
        if x and (re.search(r'\d',x) or re.match(r'^[omp]-',x) or re.search(r'(al|oic acid|oate|amide|nitrile|chloride)$',x) and not re.search('benz|phen|cyclo|carb',x)): return x
Q={}
for k in OUT:
    for x in OUT[k]:
        c=cand(x[1])
        if c and k not in('het',): Q[c]=1
Q=list(Q);EX=dict(zip(Q,py2opsin(Q,'ExtendedSMILES')))
from chk import check
def numbers(n,steps):
    c=cand(n);e=EX.get(c) if c else None
    if not e:return ''
    smi,_,lab=e.partition(' |');lab=lab.split('$_AV:')[1].split('$')[0].split(';') if '$_AV:' in lab else []
    m=Chem.MolFromSmiles(smi)
    if not lab or len(lab)!=m.GetNumAtoms():return ''
    core=c.split(' ')[-1] if re.search('oate|ate$',c) else c;z=re.findall(r'(cyclo)?'+stem+r'(?=ane|an|a-|-|en|yn|o[iny]|al|e)',re.sub('methyl|ethyl|propyl|butyl|propan-2-yl|methoxy|ethoxy|propoxy|phenyl','',core));z=[q for q in z if q[1]!='non' or re.search(r'non(an|-\d|a-\d)',core)];bz=re.search('benz|toluene|phenol|aniline|styrene|cresol|xylene',c) and not z
    if bz:N=6;ring=True
    elif z:N=NUM[z[-1][1]];ring=bool(z[-1][0])
    else:return ''
    A=[a for a in m.GetAtoms() if a.GetSymbol()=='C'];by={i:[a.GetIdx() for a in A if lab[a.GetIdx()]==str(i)] for i in range(1,N+1)}
    if z and not ring:by={i:[a for a in v if not m.GetAtomWithIdx(a).IsInRing()] for i,v in by.items()}
    if re.search(r'(al|oic acid|oate|amide|nitrile|chloride)$',c) and not ring:
        dO=lambda a:any(b.GetBondTypeAsDouble()>=2 and b.GetOtherAtomIdx(a) and m.GetAtomWithIdx(b.GetOtherAtomIdx(a)).GetSymbol() in 'ON' for b in m.GetAtomWithIdx(a).GetBonds()) or any(b.GetBondTypeAsDouble()>=2 and m.GetAtomWithIdx(b.GetOtherAtomIdx(a)).GetSymbol() in 'ON' for b in m.GetAtomWithIdx(a).GetBonds())
        by[1]=[a for a in by[1] if dO(a)]
    if ring:by={i:[a for a in v if m.GetAtomWithIdx(a).IsInRing()] for i,v in by.items()}
    ad=lambda a,b:m.GetBondBetweenAtoms(a,b) is not None
    # OPSIN은 치환기의 탄소에도 1번을 매기므로, 갈 수 있는 길을 모두 보고 풀이 글과 어긋나지 않는 것을 고름
    CA=[]
    def fits(p):
        CA.append(p[:]);return False
    best=None
    def go(p):
        nonlocal best
        if best:return
        if len(p)==N:
            if (not ring or N<3 or ad(p[0],p[-1])) and fits(p):best=p[:]
            return
        for a in by[len(p)+1]:
            if a not in p and (not p or ad(p[-1],a)):go(p+[a])
    go([])
    CA.sort(key=lambda p:len(check(m,{a:i+1 for i,a in enumerate(p)},steps)[1]))
    best=CA[0] if CA else None
    if not best:return None
    mp={a:i+1 for i,a in enumerate(best)};Chem.Kekulize(m,clearAromaticFlags=True)
    if '/' not in EX[c]: pass
    t=Chem.MolToSmiles(m,kekuleSmiles=True);o=json.loads(m.GetProp('_smilesAtomOutputOrder').replace(',]',']'));return t,','.join(str(mp.get(a,'')) for a in o)
bad=[]
for k in OUT:
    for x in OUT[k]:
        r=numbers(x[1],x[3])
        if r is None:bad.append(x[1])
        elif r and r[0]!=x[0]:bad.append((x[1],r[0],x[0]))
        v=r[1] if r and r[0]==x[0] else ''
        if v:
            e=check(Chem.MolFromSmiles(x[0]),{i:int(z) for i,z in enumerate(v.split(',')) if z},x[3])[1]
            if e:print('번호를 뺌',x[1],e[:1]);v=''
        x.append(v)
print('번호 못 붙임',bad)
print('구조로 푼 것',len(miss));open('/tmp/desc.txt','w').write('\n'.join(n+' | '+' / '.join(s) for n,s in A0))
json.dump(OUT,open('nm.json','w'),ensure_ascii=False)
if len(sys.argv)>1:
    for k in OUT:
        for x in OUT[k]:print(x[1],'|',x[0],'|',', '.join(x[2]),'|',' '.join(x[3]))
