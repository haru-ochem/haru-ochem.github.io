from s1 import *
from py2opsin import py2opsin
import os
OC=json.load(open('/home/claude/v9/opsin.json')) if os.path.exists('/home/claude/v9/opsin.json') else {}
_P='/home/claude/v10/var/ops.json';OP_=json.load(open(_P)) if os.path.exists(_P) else {}
def opsin(L):
    L=[n for n in dict.fromkeys(L) if n not in OP_]
    if L:
        r=py2opsin(L);r=r if isinstance(r,list) else [r]
        for n,s in zip(L,r):OP_[n]=s
        json.dump(OP_,open(_P,'w'))
# ───── 10 이름 ─────
ST=['','meth','eth','prop','but','pent','hex','hept','oct','non','dec'];AL=['','methyl','ethyl','propyl'];MU=['','','di','tri','tetra']
def nm(n,subs,end='ane',loc=None,ring=False):
    g=collections.defaultdict(list)
    for p,x in subs:g[x].append(p)
    t='-'.join(f"{','.join(map(str,sorted(v)))}-{MU[len(v)]}{k}" for k,v in sorted(g.items()))
    b=('cyclo' if ring else '')+ST[n]
    return t+b+(end if not loc else f"-{loc}-{end}" if end in('ene','yne') else f"an-{loc}-{end}")
SMG={'methyl':'C','ethyl':'CC','propyl':'CCC','isopropyl':'C(C)C','tert-butyl':'C(C)(C)C','bromo':'Br','chloro':'Cl','fluoro':'F','iodo':'I','hydroxy':'O'}
def sm(n,subs,db=None,tr=None,oh=None,ring=False):
    a=['C']*n;b=[[] for _ in range(n)]
    for p,x in subs:b[p-1].append('('+SMG[x]+')')
    if oh:b[oh-1].append('(O)')
    s=''
    for i in range(n):
        s+='C'+('1' if ring and i in(0,n-1) else '')+''.join(b[i])
        if db==i+1:s+='='
        if tr==i+1:s+='#'
    return can(s)
f=F('name','이름 붙이기',[(10,2),(10,1),(10,5),(10,0)]);fr=F('nameback','이름을 구조로',[(10,0),(10,2),(10,6),(2,4)]);ff=F('namef','C=C와 OH가 있는 이름',[(10,3),(10,8)]);fg=F('namer','고리의 이름',[(10,7),(30,0)])
SP=[(5,[(2,'methyl')]),(6,[(3,'methyl')]),(6,[(2,'methyl')]),(7,[(3,'methyl')]),(6,[(2,'methyl'),(4,'methyl')]),(6,[(3,'ethyl')]),(7,[(4,'ethyl')]),(7,[(4,'ethyl'),(3,'methyl')]),(5,[(2,'methyl'),(2,'methyl')]),(5,[(2,'methyl'),(3,'methyl')]),(6,[(2,'methyl'),(5,'methyl')]),(5,[(2,'methyl'),(2,'methyl'),(4,'methyl')]),(6,[(3,'ethyl'),(2,'methyl')]),(7,[(3,'ethyl'),(5,'methyl')]),(8,[(4,'ethyl'),(2,'methyl')]),(5,[(2,'bromo')]),(5,[(3,'bromo'),(2,'methyl')]),(4,[(2,'chloro'),(3,'methyl')]),(6,[(2,'bromo'),(4,'methyl')]),(6,[(3,'chloro'),(3,'methyl')]),(4,[(2,'bromo'),(2,'methyl')]),(6,[(2,'bromo'),(5,'chloro')]),(4,[(1,'chloro'),(3,'methyl')]),(8,[(4,'propyl')]),(6,[(2,'methyl'),(3,'methyl'),(4,'methyl')]),(7,[(2,'methyl'),(2,'methyl'),(4,'ethyl')]),(4,[(1,'bromo'),(2,'methyl')]),(6,[(3,'fluoro'),(4,'methyl')]),(5,[(1,'chloro'),(4,'chloro')]),(7,[(2,'chloro'),(5,'ethyl')])]
fix=lambda n,s:min((sorted(s,key=lambda x:(x[0],x[1])),sorted([(n+1-p,x) for p,x in s],key=lambda x:(x[0],x[1]))),key=lambda z:([p for p,_ in z],[x for _,x in sorted((x,p) for p,x in z)] and [p for p,x in sorted(z,key=lambda y:y[1])]))
ALLN=[]
_r=random.Random(3);_n=0
while _n<70:
    n=_r.choice([4,5,5,6,6,7,7,8]);k=_r.choice([1,2,2,2,3]);s=[]
    for _ in range(k):
        x=_r.choice(['methyl']*5+['ethyl']*2+['bromo','chloro','chloro','fluoro']);lo,hi=(2,n-1) if x=='methyl' else (3,n-2) if x=='ethyl' else (1,n)
        if lo>hi:continue
        s.append((_r.randint(lo,hi),x))
    if len(s)<1 or any(sum(1 for p,_ in s if p==q)>2 for q,_ in s) or len({x for p,x in s if x[-1]=='o' and x!='o'})>2:continue
    # ethyl이 달린 자리와 끝까지의 길이가 주사슬을 넘지 않게: ethyl은 3..n-2라 안전
    if any(p in(1,n) and sum(1 for q,_ in s if q==p)>1 for p,_ in s):continue
    z=(n,fix(n,s))
    if any((n,fix(n,q))==z for m_,q in SP if m_==n):continue
    SP.append(z);_n+=1
SP=[(n,fix(n,s)) for n,s in SP]
for n,s in SP:
    N=nm(n,s);S=sm(n,s);rv=[(n+1-p,x) for p,x in s];w1=nm(n,rv) if rv!=s else None
    g=sorted({x for _,x in s});w2=None
    if len(g)>1:
        t=nm(n,s);q=re.match(r'(.*?[a-z])-(\d.*?[a-z])('+ST[n]+'ane)$',t)
        if q:w2=q[2]+'-'+q[1]+q[3]
    w3=nm(n-1,s) if max(p for p,_ in s)<n-1 else nm(n+1,s)
    rep=next((x for x in g if sum(y==x for _,y in s)>1),None);w4=N.replace(MU[sum(y==rep for _,y in s)]+rep,rep) if rep else nm(n+sum(1 for _ in s if _[1]=='methyl')*1,[(p,x) for p,x in s if x!='methyl']) if any(x!='methyl' for _,x in s) and any(x=='methyl' for _,x in s) else None
    L=[f'가장 긴 사슬은 탄소 {n}개, {ST[n]}ane이에요.','가지: '+', '.join(f'{p}번 {x}' for p,x in s)+'. 가지에 가까운 끝에서 번호를 매겨요.',('가지 이름은 알파벳 차례로 적어요. ' if len(g)>1 else '')+(f'같은 가지가 여럿이면 {MU[sum(y==rep for _,y in s)]}를 붙여요.' if rep else f'이어 적으면 {N}이에요.')]
    f.ch('What is the IUPAC name?','IUPAC 이름은 무엇일까요?',[(N,)]+[(a,None,b) for a,b in((w1,'번호를 반대쪽 끝에서 매겼어요. 가지의 번호가 더 커져요.'),(w2,'가지 이름이 알파벳 차례가 아니에요.'),(w4,'같은 가지의 개수를 적지 않았어요.' if rep else '가지 하나가 빠졌어요.'),(w3,'가장 긴 사슬의 탄소 수를 잘못 셌어요.')) if a and a!=N],L,lv=3 if len(s)>1 else 2,m=S,h='가장 긴 사슬부터 찾으세요.')
    ALLN.append((N,S));rs=[]
    for a in range(1 if any(x not in('methyl','ethyl','propyl') for _,x in s) else 2,n):
        z=[(a if i==0 else p,x) for i,(p,x) in enumerate(s)]
        try:zz=sm(n,z)
        except Exception:continue
        if zz!=S and zz not in rs and all(sum(1 for p,_ in z if p==k)<=2 for k in range(1,n+1)):rs.append(zz)
    fr.r.shuffle(rs);rs2=[sm(n+1,s)] if n<8 else []
    fr.ch(f'Which structure is {N}?',f'{N}의 구조는 어느 것일까요?',[('§'+S,)]+[('§'+x,None,'가지의 자리가 달라요. 번호를 매겨 확인해 보세요.') for x in rs[:2]]+[('§'+x,None,f'주사슬이 탄소 {n+1}개예요.') for x in rs2],[f'{ST[n]}ane이니 탄소 {n}개를 한 줄로 그려요.',', '.join(f'{p}번에 {x}' for p,x in s)+' 가지를 달아요.'],lv=2)
FN=[(5,2,None,None,[]),(4,1,None,None,[]),(6,3,None,None,[]),(5,1,None,None,[(4,'methyl')]),(5,2,None,None,[(2,'methyl')]),(6,1,None,None,[(3,'methyl')]),(5,2,None,None,[(4,'methyl')]),(4,None,1,None,[]),(5,None,2,None,[]),(6,None,2,None,[(5,'methyl')]),(6,None,3,None,[]),(4,None,None,2,[]),(5,None,None,3,[]),(5,None,None,2,[(4,'methyl')]),(6,None,None,3,[(4,'methyl')]),(4,None,None,1,[(3,'methyl')]),(5,None,None,1,[(4,'chloro')]),(4,None,None,2,[(2,'methyl')]),(6,None,None,2,[(5,'methyl')]),(5,None,1,None,[(4,'methyl')]),(5,1,None,None,[(2,'ethyl')] if 0 else [(3,'methyl')]),(6,2,None,None,[(3,'methyl')]),(7,1,None,None,[]),(7,3,None,None,[]),(6,2,None,None,[]),(6,1,None,None,[(5,'methyl')]),(6,3,None,None,[(2,'methyl')]),(7,2,None,None,[(6,'methyl')]),(6,1,None,None,[(4,'methyl')]),(6,None,1,None,[(4,'methyl')]),(6,None,1,None,[]),(7,None,3,None,[]),(7,None,2,None,[]),(6,None,1,None,[(5,'methyl')]),(6,None,None,1,[]),(6,None,None,2,[]),(7,None,None,3,[]),(6,None,None,2,[(4,'methyl')]),(5,None,None,1,[(3,'methyl')]),(5,None,None,2,[(3,'methyl')]),(6,None,None,3,[(5,'methyl')]),(5,None,None,1,[(5,'bromo')]),(6,None,None,2,[(5,'chloro')]),(7,None,None,2,[(5,'methyl')])]
for n,d,t,o,s in FN:
    e,l,w=('ene',d,'C=C') if d else ('yne',t,'C≡C') if t else ('ol',o,'OH');S=sm(n,s,db=d,tr=t,oh=o);N=nm(n,s,e,l);r=n+1-l-(0 if o else 1);rv=nm(n,[(n+1-p,x) for p,x in s],e,r)
    ot={'ene':'yne','yne':'ene','ol':'al'}[e];w2=N[:-len(e)]+ot if e!='ol' else N.replace(f'an-{l}-ol','anal') if l==1 else N[:-2]+'one';w3=nm(n-1,s,e,l) if n-1>=l+1 and all(p<n-1 for p,_ in s) and n>4 else nm(n+1,s,e,l)
    ff.ch('What is the IUPAC name?','IUPAC 이름은 무엇일까요?',[(N,)]+[(a,None,b) for a,b in((rv if rv!=N else None,f'번호를 반대쪽에서 매겼어요. {w}의 번호가 가장 작아야 해요.'),(w2,f'끝 글자가 달라요. {w}이 있으면 -{e}으로 끝나요.'.replace('OH이','OH가').replace('ol으로','ol로')),(w3,'주사슬의 탄소 수를 잘못 셌어요.'),(nm(n,s,e,l+1) if l+1<n else None,f'{w}의 번호가 하나 커요.'))if a],[f'{ii(w)} 들어 있는 가장 긴 사슬은 탄소 {n}개예요.',f'{w}의 번호가 가장 작게 되도록 {l}번으로 매겨요.',f'끝을 -{ro(e) if e!="ol" else "ol로"} 바꿔 {N}이에요.'],lv=3,m=S,h=f'{w}의 번호가 가장 작아야 해요.');ALLN.append((N,S))
    if d and S:pass
RN=[(6,[(1,'methyl')]),(5,[(1,'ethyl')]),(6,[(1,'methyl'),(3,'methyl')]),(6,[(1,'ethyl'),(2,'methyl')]),(5,[(1,'bromo'),(2,'methyl')]),(6,[(1,'chloro'),(4,'methyl')]),(5,[(1,'methyl'),(1,'methyl')]),(6,[(1,'ethyl'),(3,'methyl')]),(4,[(1,'methyl'),(2,'methyl')]),(6,[(1,'bromo'),(1,'methyl')]),(6,[(1,'chloro'),(3,'ethyl')]),(6,[(1,'methyl'),(4,'propyl')]),(3,[(1,'ethyl')]),(6,[(1,'methyl'),(2,'methyl'),(4,'methyl')] if 0 else [(1,'fluoro'),(2,'methyl')])]
for n,s in RN:
    S=sm(n,s,ring=True);drop=len(s)==1;N=nm(n,[(p,x) for p,x in s],ring=True);N2=N[2:] if drop else N
    big=nm(n,[(2 if p==1 else (n if p==2 else p+1 if p+1<=n else 1),x) for p,x in s],ring=True)
    W=[(nm(n-1 if n>3 else n+1,s,ring=True)[2 if drop else 0:],f'고리의 탄소 수가 달라요. {n}개예요.'),((N2.replace('cyclo',''),'고리에는 cyclo를 붙여요.')),(big if not drop else None,'번호가 더 커요. 가지에 가장 작은 번호를 줘요.'),(nm(n,[(p,x) for p,x in s][::-1],ring=True) if 0 else (N2.replace('ane','ene')),'고리에 C=C가 없어요.')]
    fg.ch('What is the IUPAC name?','IUPAC 이름은 무엇일까요?',[(N2,)]+[(a,None,b) for a,b in W if a and a!=N2],[f'고리의 탄소가 {n}개라 cyclo{ST[n]}ane이에요.','가지가 하나면 번호를 적지 않아요.' if drop else '가지에 가장 작은 번호가 가게 매기고, 이름은 알파벳 차례로 적어요.',f'그래서 {N2}이에요.'],lv=2 if drop else 3,m=S);ALLN.append((N2,S))
for N,S,t in(('bicyclo[2.2.1]heptane','C1CC2CCC1C2',(2,2,1)),('bicyclo[2.2.2]octane','C1CC2CCC1CC2',(2,2,2)),('bicyclo[4.4.0]decane','C1CCC2CCCCC2C1',(4,4,0)),('bicyclo[3.1.0]hexane','C1CC2CC2C1',(3,1,0)),('bicyclo[3.2.1]octane','C1CC2CCC(C1)C2',(3,2,1)),('bicyclo[4.3.0]nonane','C1CCC2CCCC2C1',(4,3,0)),('bicyclo[1.1.0]butane','C1C2C1C2',(1,1,0)),('bicyclo[4.1.0]heptane','C1CCC2CC2C1',(4,1,0)),('bicyclo[3.3.0]octane','C1CC2CCCC2C1',(3,3,0))):
    n=sum(t)+2;al=['but','pent','hex','hept','oct','non','dec','undec'];w=lambda a,k:f'bicyclo[{".".join(map(str,a))}]{al[k-4]}ane'
    fg.ch('What is the name of this bicyclic compound?','두 고리가 붙은 이 분자의 이름은 무엇일까요?',[(N,),(w(t,sum(t)) if sum(t)>=4 else w(t,n+1),None,'다리목 탄소 둘을 빼고 셌어요. 이름의 끝은 탄소를 모두 센 수예요.' if sum(t)>=4 else '탄소 수를 다시 세어 보세요.'),(w((t[0]+1,t[1],t[2]),n+1),None,'긴 다리의 탄소를 하나 많게 셌어요.'),(w((t[0],t[1]+1 if t[1]<t[0] else t[1],t[2]+1 if t[1]==t[0] else t[2]),n),None,'대괄호 속 숫자를 다시 세어 보세요. 더해서 2를 더하면 전체 탄소 수가 돼야 해요.')],['두 고리가 함께 쓰는 탄소 둘이 다리목이에요.',f'다리목 사이의 길은 탄소가 {t[0]}, {t[1]}, {t[2]}개예요. 큰 것부터 적어요.',f'모두 {n}개라 {al[n-4]}ane이에요.'],lv=4,m=S,h='다리목 탄소 둘을 먼저 찾으세요.');ALLN.append((N,S))
opsin([n for n,_ in ALLN]);BADN=[(n,s,OP_[n]) for n,s in ALLN if not OP_[n] or can(OP_[n],False)!=can(s,False)]
if BADN:print('이름 어긋남',BADN)
BR=[('CC(C)C','isopropyl','C(C)','sec-propyl'),]
f=F('subname','가지의 이름',[(10,6),(29,4)])
SG=[('C','methyl','CH3'),('CC','ethyl','CH2CH3'),('CCC','propyl','CH2CH2CH3'),('C(C)C','isopropyl','CH(CH3)2'),('CCCC','butyl','CH2CH2CH2CH3'),('CC(C)C','isobutyl','CH2CH(CH3)2'),('C(C)CC','sec-butyl','CH(CH3)CH2CH3'),('C(C)(C)C','tert-butyl','C(CH3)3'),('C=C','vinyl','CH=CH2'),('CC=C','allyl','CH2CH=CH2'),('C9=CC=CC=C9','phenyl','C6H5'),('CC9=CC=CC=C9','benzyl','CH2C6H5')]
for i,(s,n,c) in enumerate(SG):
    for ring in('C1CCCCC1','C1CCCC1'):
        near=[x for x in SG if x[1]!=n];near.sort(key=lambda x:(abs(nC(x[0].replace('9','1'))-nC(s.replace('9','1'))),f.r.random()))
        f.ch('What is the common name of the group attached to the ring?','고리에 붙은 가지의 이름은 무엇일까요?',[(n,)]+[(x[1],None,f'{x[1]}은 –{x[2]}예요.') for x in near[:3]],[f'고리에 바로 붙은 탄소부터 보세요. 가지는 –{c}예요.',f'이것이 {n}이에요.'],lv=2,m=ring[:2]+f'({s})'+ring[2:])
# ───── 8 작용기 ─────
f=F('fg','작용기 이름',[(8,2),(8,1),(8,3),(8,5),(8,6),(8,7),(8,0)])
FG=[('alcohol','[CX4][OX2H]','C–OH',['CCCO','CC(C)O','OC1CCCCC1','CC(O)CC']),('ether','[CX4][OX2][#6;!$(C=O)]','C–O–C',['CCOCC','COC1=CC=CC=C1','C1CCOC1','COCCC']),('aldehyde','[CX3H1]=O','–CHO',['CCC=O','O=CC1=CC=CC=C1','CC(C)C=O']),('ketone','[#6][CX3](=O)[#6]','C–CO–C',['CC(C)=O','O=C1CCCCC1','CC(=O)C1=CC=CC=C1','CCC(=O)CC']),('carboxylic acid','[CX3](=O)[OX2H]','–COOH',['CCC(=O)O','O=C(O)C1=CC=CC=C1','CC(C)C(=O)O']),('ester','[CX3](=O)[OX2][CX4]','–COO–C',['CC(=O)OCC','COC(=O)C1=CC=CC=C1','CCC(=O)OC']),('amide','[CX3](=O)[NX3]','–CO–N',['CC(N)=O','CNC(C)=O','CN(C)C=O','O=C1CCCN1']),('amine','[NX3;!$(NC=O)][CX4]','C–N',['CCCN','CNC','CCN(CC)CC','C1CCNCC1']),('nitrile','C#N','–C≡N',['CCC#N','N#CC1=CC=CC=C1','CC(C)C#N']),('alkene','[CX3]=[CX3]','C=C',['CC=CC','C=C1CCCCC1','CC(C)=C']),('alkyne','C#C','C≡C',['CC#CC','C#CCC','C#CC1CCCCC1']),('alkyl halide','[CX4][Cl,Br,I]','C–X',['CCCBr','CC(C)Cl','ClC1CCCCC1']),('thiol','[SX2H]','C–SH',['CCS','SC1CCCCC1','CC(C)S']),('sulfide','[#6][SX2][#6]','C–S–C',['CSC','CCSCC','C1CCSC1']),('acyl chloride','[CX3](=O)Cl','–COCl',['CC(=O)Cl','O=C(Cl)C1=CC=CC=C1','CCC(=O)Cl']),('acid anhydride','C(=O)OC(=O)','–CO–O–CO–',['CC(=O)OC(C)=O','CCC(=O)OC(=O)CC']),('phenol','c[OX2H]','고리–OH',['OC1=CC=CC=C1','CC1=CC=C(O)C=C1']),('nitro compound','[N+](=O)[O-]','–NO2',['C[N+](=O)[O-]','O=[N+]([O-])C1=CC=CC=C1']),('imine','[CX3]=[NX2][#6]','C=N',['CC(C)=NC','CN=CC1=CC=CC=C1'])]
NR={'alcohol':['ether','phenol','carboxylic acid'],'ether':['alcohol','ester','ketone'],'aldehyde':['ketone','carboxylic acid','alcohol'],'ketone':['aldehyde','ester','ether'],'carboxylic acid':['ester','aldehyde','alcohol'],'ester':['ether','carboxylic acid','acid anhydride'],'amide':['amine','ester','ketone'],'amine':['amide','nitrile','imine'],'nitrile':['amine','alkyne','imine'],'alkene':['alkyne','imine','ketone'],'alkyne':['alkene','nitrile','alkyl halide'],'alkyl halide':['acyl chloride','alcohol','thiol'],'thiol':['sulfide','alcohol','ether'],'sulfide':['thiol','ether','amine'],'acyl chloride':['alkyl halide','acid anhydride','ketone'],'acid anhydride':['ester','ketone','carboxylic acid'],'phenol':['alcohol','ether','carboxylic acid'],'nitro compound':['amide','amine','nitrile'],'imine':['amine','nitrile','amide']}
FD={x[0]:x for x in FG}
for n,p,d,ex in FG:
    for s in ex:
        f.ch('Which functional group is in this molecule?','이 분자에 있는 작용기는 무엇일까요?',[(n,)]+[(x,None,f'{x}은 {FD[x][2]} 모양이에요.'.replace('ate은','ate는').replace('ide은','ide는')) for x in NR[n]],[f'이 분자에는 {d} 모양이 있어요.',f'이 모양이 {n}이에요.'],lv=2,m=s)
        o=f.r.sample(NR[n],3)
        f.ch(f'Which molecule is an {n}?' if n[0] in'aeio' else f'Which molecule is a {n}?',f'{n}은 어느 것일까요?',[('§'+s,)]+[('§'+f.r.choice(FD[x][3]),None,f'이것은 {x}이에요.') for x in o],[f'{n}은 {d} 모양을 찾으면 돼요.','나머지는 '+', '.join(o)+'이에요.'],lv=2)
fd=F('drug','약 속의 작용기',[(8,8),(8,4)])
DR=[('aspirin','CC(=O)OC1=CC=CC=C1C(=O)O',['ester','carboxylic acid']),('acetaminophen','CC(=O)NC1=CC=C(O)C=C1',['amide','phenol']),('ibuprofen','CC(C)CC1=CC=C(C(C)C(=O)O)C=C1',['carboxylic acid']),('vanillin','COC1=C(O)C=CC(C=O)=C1',['ether','phenol','aldehyde']),('lidocaine','CCN(CC)CC(=O)NC1=C(C)C=CC=C1C',['amide','amine']),('dopamine','NCCC1=CC(O)=C(O)C=C1',['phenol','amine']),('benzocaine','CCOC(=O)C1=CC=C(N)C=C1',['ester','amine']),('menthol','CC(C)C1CCC(C)CC1O',['alcohol']),('methyl salicylate','COC(=O)C1=CC=CC=C1O',['ester','phenol']),('cinnamaldehyde','O=CC=CC1=CC=CC=C1',['aldehyde','alkene']),('procaine','CCN(CC)CCOC(=O)C1=CC=C(N)C=C1',['ester','amine']),('camphor','CC1(C)C2CCC1(C)C(=O)C2',['ketone']),('DEET','CCN(CC)C(=O)C1=CC(C)=CC=C1',['amide']),('ethylparaben','CCOC(=O)C1=CC=C(O)C=C1',['ester','phenol']),('naproxen','COC1=CC2=CC=C(C(C)C(=O)O)C=C2C=C1',['ether','carboxylic acid']),('salbutamol','CC(C)(C)NCC(O)C1=CC=C(O)C(CO)=C1',['alcohol','phenol','amine'])]
SMF={'alcohol':'[CX4][OX2H]','phenol':'c[OX2H]','ether':'[#6;!$(C=O)][OX2][#6;!$(C=O)]','ester':'[#6][CX3](=O)[OX2][#6]','amide':'[CX3](=O)[NX3]','amine':'[NX3;!$(N[C,c]=O);!$(N-C=O)]','carboxylic acid':'[CX3](=O)[OX2H]','aldehyde':'[CX3H1]=O','ketone':'[#6][CX3](=O)[#6]','nitrile':'C#N','thiol':'[SX2H]','alkyne':'C#C','alkyl halide':'[CX4][Cl,Br]'}
for n,s,g in DR:
    m=M(s);no=[k for k in SMF if not m.HasSubstructMatch(Chem.MolFromSmarts(SMF[k])) and k not in g]
    for x in g:
        assert m.HasSubstructMatch(Chem.MolFromSmarts(SMF.get(x,'[CX3]=[CX3]'))),(n,x)
        o=fd.r.sample(no,3);fd.ch(f'Which functional group is present in {n}?',f'{n}에 들어 있는 작용기는 무엇일까요?',[(x,)]+[(y,None,f'{y}의 {FD[y][2]} 모양이 없어요.') for y in o],[f'{FD[x][2]} 모양을 찾으면 {x}이에요.',f'이 분자에는 '+', '.join(g)+('이 있어요.' if len(g)<2 else '이 함께 있어요.')],lv=3,m=s,key=[n,x])
        w=sorted({q for z in m.GetSubstructMatches(Chem.MolFromSmarts(SMF.get(x,'[CX3]=[CX3]'))) for q in z if m.GetAtomWithIdx(q).GetSymbol()!='C' or x=='alkene'} ) 
        if x in('carboxylic acid','phenol','aldehyde','ketone','amide','amine','alcohol'):fd.tap(f'Tap one heteroatom (O or N) of the {x}.',f'{x}에 들어 있는 O나 N을 하나 누르세요.',s,w,{'*':f'{FD[x][2]} 모양을 이루는 원자가 아니에요.'},[f'{FD[x][2]} 모양을 찾으세요.',f'그 안의 O나 N이 {x}에 속해요.'],lv=3)
    o=fd.r.sample(g if len(g)>1 else g,1)
    nn=len(m.GetSubstructMatches(Chem.MolFromSmarts('[OX2H,NX3;H1,H2]')))
f=F('degree','1차, 2차, 3차 가리기',[(29,8),(29,4),(8,1),(31,0),(46,0)])
for s in ['CCCO','CC(C)O','CC(C)(C)O','OC1CCCCC1','CC1(O)CCCCC1','OCC1=CC=CC=C1','CCC(O)CC','CC(C)CO','OC(C1=CC=CC=C1)C1=CC=CC=C1','CCCBr','CC(C)Cl','CC(C)(C)Br','BrC1CCCC1','ClCC(C)C','CC1(Cl)CCCC1','CCN','CCNCC','CCN(CC)CC','NC1CCCCC1','CN1CCCC1','C1CCNCC1','CC(C)(C)N','CNC(C)(C)C','NCC1=CC=CC=C1','CN(C)C1=CC=CC=C1']:
    m=M(s);x=next(a for a in m.GetAtoms() if a.GetSymbol() in('O','Br','Cl','N'));amine=x.GetSymbol()=='N'
    d=sum(n.GetSymbol()=='C' for n in x.GetNeighbors()) if amine else degC(m,x.GetNeighbors()[0].GetIdx());k={'O':'alcohol','N':'amine'}.get(x.GetSymbol(),'alkyl halide')
    f.ch(f'Is this {k} primary, secondary, or tertiary?',f'이 {k}은 몇 차일까요?'.replace('halide은','halide는'),[(['','Primary (1°)','Secondary (2°)','Tertiary (3°)'][d],f'{d}차')]+[(['','Primary (1°)','Secondary (2°)','Tertiary (3°)'][q],f'{q}차',f'{"N" if amine else "그 탄소"}에 탄소가 {q}개 붙어야 해요.') for q in(1,2,3) if q!=d],['amine은 N에 붙은 탄소 수를 세요. alcohol과 세는 법이 달라요.' if amine else f'{x.GetSymbol() if k!="alcohol" else "OH"}가 달린 탄소를 찾고, 거기 붙은 탄소 수를 세요.'.replace('Br가','Br이').replace('Cl가','Cl이'),f'탄소가 {d}개 붙어 있으니 {d}차예요.'],lv=2,m=s,h='amine은 N을, 나머지는 탄소를 보세요.')
# ───── 7 공명 ─────
f=F('reso','공명으로 퍼진 전하',[(7,1),(7,5),(7,6),(7,0),(7,2),(7,7)])
RS=[('CC(=O)[O-]','CC([O-])=O',[2,3],'−','carboxylate'),('C=C[CH2+]',None,[0,2],'+','allyl 양이온'),('C=C[CH2-]',None,[0,2],'−','allyl 음이온'),('CC(=O)[CH2-]',None,[2,3],'−','enolate'),('C=CC=C[CH2+]',None,[0,2,4],'+','pentadienyl 양이온'),('CC(=O)[CH-]C(C)=O',None,[2,3,6],'−','1,3-dicarbonyl 음이온'),('[O-]C1=CC=CC=C1',None,[0,2,4,6],'−','phenoxide'),('[CH2+]C1=CC=CC=C1',None,[0,2,4,6],'+','benzyl 양이온'),('C[N+](=O)[O-]',None,[2,3],'−','nitro'),('CC=C[CH+]C',None,[1,3],'+','allyl 양이온'),('N#C[CH2-]',None,[0,2],'−','nitrile 음이온'),('CC(C)=C[O-]',None,[1,4],'−','enolate'),('CCC(=O)[O-]',None,[3,4],'−','carboxylate'),('O=C([O-])C1=CC=CC=C1',None,[0,2],'−','benzoate'),('CC(=O)[N-]C(C)=O',None,[2,3,6],'−','imide 음이온'),('C=C[C+](C)C',None,[0,2],'+','allyl 양이온'),('CC=CC=C[CH2+]',None,[1,3,5],'+','pentadienyl 양이온'),('C=CC=C[CH2-]',None,[0,2,4],'−','pentadienyl 음이온'),('C[CH+]C1=CC=CC=C1',None,[1,3,5,7],'+','benzyl 양이온'),('[CH2-]C1=CC=CC=C1',None,[0,2,4,6],'−','benzyl 음이온'),('CC1=CC=C([O-])C=C1',None,[1,3,5,7],'−','phenoxide'),('CCOC(=O)[CH-]C(C)=O',None,[4,5,8],'−','β-keto ester 음이온'),('O=[N+]([O-])[CH2-]',None,[0,2,3],'−','nitronate'),('CC(=O)C=C[O-]',None,[2,3,5],'−','1,3-dicarbonyl 음이온'),('CC(=[NH2+])N',None,[2,3],'+','amidinium'),('NC(N)=[NH2+]',None,[0,2,3],'+','guanidinium'),('CO[CH+]C',None,[1,2],'+','O가 도와주는 양이온')]
for s,_,w,q,n in RS:
    m=M(s)
    f.tap(f'Tap ALL atoms that share the {"negative" if q=="−" else "positive"} charge by resonance.',f'공명으로 {q} 전하를 나눠 갖는 원자를 모두 누르세요.',s,w,{'*':'이 원자로는 전하가 옮겨 오지 않아요.'},[f'전하가 있는 원자에서 한 칸 건너 π 결합이 있는지 보세요.','화살표를 한 번 그릴 때마다 전하가 두 칸씩 옮겨 가요.',f'그래서 전하는 {len(w)}곳에 나뉘어요. {n}의 특징이에요.'],lv=4,need='all',h='전하는 한 칸 건너씩 옮겨 가요.')
    f.num('How many atoms share the charge by resonance?','공명으로 전하를 나눠 갖는 원자는 몇 개일까요?',len(w),'atoms',['전하에서 한 칸 건너 π 결합이 있으면 전하가 옮겨 갈 수 있어요.',f'하나씩 옮겨 그리면 {len(w)}곳이에요.'],lv=3,m=s)
RY=[('CC(=O)[O-]',1),('C=CC[CH2+]',0),('C=C[CH+]C',1),('CC[CH2-]',0),('C[N+](C)(C)C',0),('CC(N)=O',1),('[O-]C1=CC=CC=C1',1),('[O-]C1CCCCC1',0),('CC(=O)CC[O-]',0),('C=COC',1),('CC(=O)[CH2-]',1),('C=CCC[O-]',0),('NC1=CC=CC=C1',1),('NCC1=CC=CC=C1',0),('C[CH+]C1=CC=CC=C1',1),('[CH2+]CC1=CC=CC=C1',0),('CC(=O)C[CH2+]',0),('COC=C',1),('CN(C)C=O',1),('C1CCNCC1',0),('CC(C)=C[CH2+]',1),('CC[O-]',0),('N#C[CH2-]',1),('N#CC[CH2-]',0),('CC(=O)OC',1),('COCC=C',0),('[O-]C=CC=O',1),('CC([O-])C=C',0),('CNC1=CC=CC=C1',1),('CN(C)CC1=CC=CC=C1',0),('C[CH+]OC',1),('C[CH+]CO',0),('C[CH-]C#N',1),('C1=CC=C([O-])C=C1',1)]
for s,y in RY:
    f.yn('Is the charge or lone pair next to the π system delocalized?' if 0 else 'Can the charge or lone pair here be delocalized by resonance?','이 전하나 비공유 전자쌍은 공명으로 퍼질 수 있을까요?',[('Yes','네, 퍼질 수 있어요') if y else ('No','아니요, 한자리에 머물러요'),('No','아니요, 한자리에 머물러요','바로 옆에 π 결합이 이어져 있어요.') if y else ('Yes','네, 퍼질 수 있어요','사이에 sp3 탄소가 끼어 있거나 옆에 π 결합이 없어요.')],['전하나 전자쌍 바로 옆 원자에 π 결합이 있어야 퍼져요.','여기서는 한 칸 옆에 π 결합이 있어요.' if y else '여기서는 π 결합과 이어져 있지 않아요.'],lv=3,m=s)
MJ=[('CC(=O)[O-]' if 0 else 'CC([CH2-])=O','C=C(C)[O-]','− 전하가 전기음성도가 큰 O에 있어요.','− 전하가 C에 있어 O에 있을 때보다 불안정해요.'),('C[CH+]OC','CC=[O+]C','모든 원자가 8개를 채워요.','C의 전자가 6개뿐이에요.'),('C[CH+][NH2]','CC=[NH2+]','모든 원자가 8개를 채워요.','C의 전자가 6개뿐이에요.'),('C[C+](C)[O-]','CC(C)=O','전하가 없고 8개도 다 채워요.','전하가 나뉘고 C는 6개뿐이에요.'),('[CH2-]C(=O)OC' ,'C=C([O-])OC','− 전하가 O에 있어요.','− 전하가 C에 있어요.'),('[CH2-]C#N','C=C=[N-]','− 전하가 전기음성도가 큰 N에 있어요.','− 전하가 C에 있어요.'),('[CH2+]C=CC','C=C[CH+]C','+ 전하가 2차 탄소에 있어요.','+ 전하가 1차 탄소에 있어 덜 안정해요.'),('[CH2+]C=C(C)C','C=C[C+](C)C','+ 전하가 3차 탄소에 있어요.','+ 전하가 1차 탄소에 있어 덜 안정해요.'),('CC([CH-]C(C)=O)=O','CC([O-])=CC(C)=O','− 전하가 O에 있어요.','− 전하가 C에 있어요.'),('[CH2+]C([O-])=O' if 0 else 'C[C+]([O-])N','CC(=O)N','전하가 없고 8개를 다 채워요.','전하가 나뉘고 C는 6개뿐이에요.'),('CC([O-])=[NH2+]','CC(N)=O','전하가 나뉘지 않아요.','전하가 + 와 −로 나뉘어요.'),('C[CH+]Cl','CC=[Cl+]','모든 원자가 8개를 채워요.','C의 전자가 6개뿐이에요.'),('[CH2-]C=O','C=C[O-]','− 전하가 O에 있어요.','− 전하가 C에 있어요.'),('[CH2-]N=C' if 0 else 'CC([CH2-])=NC','CC(=C)[N-]C','− 전하가 전기음성도가 큰 N에 있어요.','− 전하가 C에 있어요.'),('[CH2-][CH+]C=O' if 0 else '[CH2-][CH+]C','C=CC','전하가 없고 8개를 다 채워요.','전하가 나뉘어 있어요.'),('CC(C)([O-])[CH2+]' if 0 else 'C[C+]([O-])OC','CC(=O)OC','전하가 없고 8개를 다 채워요.','전하가 나뉘고 C는 6개뿐이에요.')]
for a,b,y,n in MJ:
    f.yn('Which resonance structure contributes more?','어느 공명 구조가 더 중요할까요?',[('§'+b,),('§'+a,None,n)],['8개를 다 채웠는지, 전하가 적은지, − 전하가 전기음성도가 큰 원자에 있는지 차례로 보세요.',y],lv=3,h='8개를 채웠는지부터 보세요.')

# 공명 구조인가, 이성질체인가 / 다음 공명 구조
fq=F('resop','공명 구조 옮겨 그리기',[(7,6),(7,1),(7,4),(7,0),(7,5),(7,3)])
RN2=[('CC(=O)[O-]','CC([O-])=O',None),('C=C[CH2+]','[CH2+]C=C','C=CC'),('CC(=O)[CH2-]','CC([O-])=C','CC(O)=C'),('C=CC=O','[CH2+]C=C[O-]','CC=C=O' if 0 else 'CC=C=O'),('CC(N)=O','CC([O-])=[NH2+]','CC(O)=N'),('C[CH+]OC','CC=[O+]C','C[CH+]CO'),('C=C[O-]','[CH2-]C=O','C=CO'),('N#C[CH2-]','[N-]=C=C','CC#N'),('CC=CC=[OH+]','CC=C[CH+]O','CC=CCO'),('C=COC','[CH2-]C=[O+]C','CC(=O)C' if 0 else 'CCC=O'),('C=CC=C[CH2+]','C=C[CH+]C=C','C=CCC=C'),('[O-]C1=CC=CC=C1','O=C1C=CC=C[CH-]1','O=C1CC=CC=C1'),('NC1=CC=CC=C1','[NH2+]=C1C=CC=C[CH-]1','N=C1CC=CC=C1'),('[CH2+]C1=CC=CC=C1','C=C1C=CC=C[CH+]1','CC1=CC=CC=C1'),('CC(C)=O','C[C+](C)[O-]','C=C(C)O'),('CC(=O)OC','CC([O-])=[O+]C','C=C(O)OC'),('C[N+](=O)[O-]','C[N+]([O-])=O',None),('CC(C)=C[CH2+]','C[C+](C)C=C','CC(C)=CC'),('CC(=O)[CH-]C(C)=O','CC([O-])=CC(C)=O','CC(O)=CC(C)=O'),('C[C-]=O' if 0 else 'CC#[O+]','C[C+]=O','CC=O')]
for a,b,t in RN2:
    if can(a)!=can(b) or 1:
        wr=[(t,'H의 자리가 바뀌었어요. 공명에서는 원자가 움직이지 않아요.')] if t else []
        ox=[x[1] for x in RN2 if form(x[1])!=form(a)];fq.r.shuffle(ox)
        if can(a)!=can(b):fq.ch('Which is another resonance structure of this species?','이것의 또 다른 공명 구조는 어느 것일까요?',[('§'+b,)]+[('§'+x,None,y) for x,y in wr]+[('§'+x,None,'원자의 수나 이어진 차례가 달라요.') for x in ox[:2]],['원자는 그대로 두고 π 전자와 비공유 전자쌍만 옮겨요.','전체 전하도 그대로여야 해요.'],lv=3,m=a)
        if t and can(a)!=can(b):
            for u,y in((b,1),(t,0)):fq.yn('Are these two resonance structures of the same species?','두 그림은 같은 것의 공명 구조일까요?',[('Yes','네, 전자만 옮겼어요') if y else ('No, atoms have moved','아니요, 원자가 옮겨 갔어요'),('No, atoms have moved','아니요, 원자가 옮겨 갔어요','원자는 모두 제자리에 있어요.') if y else ('Yes','네, 전자만 옮겼어요','H의 수나 자리가 달라요.')],['두 그림에서 원자의 자리를 하나씩 견줘요.','전자만 옮겨 갔으니 공명 구조예요.' if y else 'H의 자리나 수가 바뀌었으니 다른 물질이에요.'],lv=2,pair=[kek(a),kek(u)])
for s,n,w in(('CC(=O)[O-]',2,'− 전하가 O 둘에'),('C=C[CH2+]',2,'+ 전하가 두 탄소에'),('[O-]C(=O)[O-]',3,'− 전하가 O 셋에 돌아가며'),('[O-][N+](=O)[O-]',3,'이중결합이 O 셋에 돌아가며'),('C1=CC=CC=C1',2,'이중결합의 자리가 두 가지로'),('C=CC=C[CH2+]',3,'+ 전하가 세 탄소에'),('CC(=O)[CH-]C(C)=O',3,'− 전하가 C 하나와 O 둘에'),('NC(N)=[NH2+]',3,'+ 전하가 N 셋에'),('[CH-]1C=CC=C1',5,'− 전하가 다섯 탄소에 돌아가며'),('CC(=O)[CH2-]',2,'− 전하가 C와 O에')):
    fq.num('How many important resonance structures does this species have?','이것의 중요한 공명 구조는 몇 개일까요?',n,'',[f'{w} 있는 그림을 하나씩 세요.',f'모두 {n}개예요.'],lv=4,m=s)
