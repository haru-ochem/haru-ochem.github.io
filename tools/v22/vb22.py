# 47~55단원과 더한 수업의 변형 문제를 계산으로 만듦 → vb/47~55.js, vb/35·28의 뒤, vbn.js의 VF
import json,re,random,sys,itertools
from py2opsin import py2opsin
from rdkit import Chem
R=random.Random(22);A='/home/claude/app/';F={};META={}
def fam(k,name,unit,uses):META[k]=[name,unit,uses];F[k]=[]
def C(k,s,q,ko,opts,h,e,**x):
    # opts: 맞는 것 먼저 [글, 우리말, 까닭]
    o=[list(z)+['']*(3-len(z)) for z in opts];o=[[a,b or a,c] for a,b,c in o];assert len({z[0] for z in o})==len(o),(k,o)
    assert all(z[2] for z in o[1:]),(k,o)
    a=o[0];R.shuffle(o);F[k].append(dict(s=s,t='choice',q=q,ko=ko,o=o,a=o.index(a),h=h,e=e,**x))
def N(k,s,q,ko,a,u,h,e,l=0,**x):F[k].append(dict(s=s,t='number',q=q,ko=ko,a=a,u=u,l=l,h=h,e=e,**x))
def kek(s):
    m=Chem.MolFromSmiles(s);assert m,s;Chem.Kekulize(m,clearAromaticFlags=True);return Chem.MolToSmiles(m,kekuleSmiles=True)
def j(w):  # 받침 따라 은/는은 앱 표기에 맡기지 않고 영어 이름 뒤 조사 피함
    return w
# ── 47 당
HX={'allose':'1111','altrose':'0111','glucose':'1011','mannose':'0011','gulose':'1101','idose':'0101','galactose':'1001','talose':'0001'}
PT={'ribose':'111','arabinose':'011','xylose':'101','lyxose':'001'};TT={'erythrose':'11','threose':'01'}
SG={**HX,**PT,**TT};INV={v:k for k,v in SG.items()};fl=lambda c:''.join('10'[int(x)] for x in c)
fis=lambda c:'@fis:CHO|'+'|'.join('H,OH' if x=='1' else 'HO,H' for x in c)+'|CH2OH'
side=lambda c:', '.join('오른쪽' if x=='1' else '왼쪽' for x in c)
fam('sgname','Fischer 그림에서 당의 이름',47,[[47,3],[47,1]])
for n,c in SG.items():
    pool=[x for x in SG if len(SG[x])==len(c) and x!=n];pool.sort(key=lambda x:(sum(a!=b for a,b in zip(SG[x],c)),R.random()))
    d=pool[:3];o=[[f'D-{n}']]
    for x in d:
        df=[i+2 for i,(a,b) in enumerate(zip(SG[x],c)) if a!=b];o.append([f'D-{x}','',f"C{', C'.join(map(str,df))}의 OH가 반대쪽이에요."])
    if len(o)<4:o.append([f'L-{n}','','맨 아래 입체중심의 OH가 오른쪽이라 D예요.'])
    C('sgname',2 if n in('glucose','ribose') else 4 if len(c)==4 else 3,'What is the name of this sugar?','이 당의 이름은 무엇일까요?',o,'위에서부터 OH가 놓인 쪽을 적어 보세요.',[f'C2부터 OH가 {side(c)}이에요.',f'이 차례는 D-{n}예요.'],m=fis(c))
for n,c in {**HX,**PT}.items():
    for i in range(len(c)-1):
        t=INV[c[:i]+('1' if c[i]=='0' else '0')+c[i+1:]];o=[[f'D-{t}']]
        pool=[x for x in (HX if len(c)==4 else PT) if x not in(n,t)];R.shuffle(pool)
        for x in pool[:3]:
            df=[q+2 for q,(a,b) in enumerate(zip(SG[x],c)) if a!=b];o.append([f'D-{x}','',f"D-{n}와 C{', C'.join(map(str,df))}가 달라요."])
        if len(o)<4:o.append([f'L-{n}','','거울상이에요. 입체중심이 모두 뒤집혀요.'])
        C('sgname',5 if len(c)==4 else 4,f'Which sugar is the C{i+2} epimer of D-{n}?',f'D-{n}의 C{i+2} epimer는 무엇일까요?',o,f'C{i+2}의 OH만 반대쪽으로 옮기세요.',[f'epimer는 입체중심 하나만 달라요.',f'D-{n}에서 C{i+2}를 뒤집으면 D-{t}예요.'],m=fis(c))
fam('sgdl','D 당과 L 당 가리기',47,[[47,2]])
for n,c in SG.items():
    for L in(0,1):
        x=fl(c) if L else c;g='L' if L else 'D'
        C('sgdl',1 if len(c)<4 else 2,'Is this a D sugar or an L sugar?','이 당은 D일까요, L일까요?',[[g],['D' if L else 'L','',f"맨 아래 입체중심의 OH가 {'왼쪽' if L else '오른쪽'}이에요."]],'맨 아래 입체중심만 보면 돼요.',[f'CH2OH 바로 위 탄소를 봐요.',f"OH가 {'왼쪽' if L else '오른쪽'}이라 {g} 당이에요."],m=fis(x))
fam('sgcnt','당의 입체중심과 이성질체 수',47,[[47,3],[47,0]])
NM={3:'triose',4:'tetrose',5:'pentose',6:'hexose',7:'heptose',8:'octose'}
for n in range(3,9):
    for ty,b in(('aldo',2),('keto',3)):
        k=n-b;w=ty+NM[n]
        if k<1:continue
        N('sgcnt',2,f'How many chirality centers does an open-chain {w} have?',f'열린 사슬 {w}에는 입체중심이 몇 개일까요?',k,'개',f"C=O 탄소와 CH2OH 탄소를 빼고 세세요.",[f'탄소는 {n}개예요.',f"C=O 탄소와 끝의 CH2OH {'둘' if ty=='keto' else '하나'}를 빼면 {k}개예요."])
        N('sgcnt',4,f'How many stereoisomers, counting both D and L, are possible for an open-chain {w}?',f'열린 사슬 {w}의 입체이성질체는 D와 L을 모두 합쳐 몇 가지일까요?',2**k,'가지','입체중심마다 두 가지씩이에요.',[f'입체중심이 {k}개예요.',f"{' × '.join(['2']*k)} = {2**k}가지예요." if k>1 else '하나라 2가지예요.'])
        N('sgcnt',5,f'How many D sugars are there among the {w}s?',f'{w} 가운데 D 당은 몇 가지일까요?',2**(k-1),'가지','모두 센 다음 반으로 나누세요.',[f'모두 {2**k}가지예요.',f'D와 L이 짝을 지으니 반인 {2**(k-1)}가지예요.'])
fam('sgcls','aldose와 ketose 이름 붙이기',47,[[47,0]])
NB={3:'O=CC(O)CO',4:'O=CC(O)C(O)CO',5:'O=CC(O)C(O)C(O)CO',6:'O=CC(O)C(O)C(O)C(O)CO',7:'O=CC(O)C(O)C(O)C(O)C(O)CO'};KB={3:'O=C(CO)CO',4:'O=C(CO)C(O)CO',5:'O=C(CO)C(O)C(O)CO',6:'O=C(CO)C(O)C(O)C(O)CO',7:'O=C(CO)C(O)C(O)C(O)C(O)CO'}
for n in range(3,8):
    for ty,S in(('aldo',NB),('keto',KB)):
        ot='keto' if ty=='aldo' else 'aldo';n2=n+1 if n<7 else n-1
        C('sgcls',2,'What kind of sugar is this?','이 당은 어떤 종류일까요?',[[ty+NM[n]],[ot+NM[n],'',"C=O가 사슬 "+('끝에' if ty=='aldo' else '안쪽에')+' 있어요.'],[ty+NM[n2],'',f'탄소는 {n}개예요.'],[ot+NM[n2],'','C=O의 자리와 탄소 수가 모두 달라요.']],'C=O의 자리와 탄소 수를 보세요.',["C=O가 "+('끝에 있어 aldo예요.' if ty=='aldo' else '안쪽에 있어 keto예요.'),f'탄소가 {n}개라 {NM[n]}예요.'],m=S[n])
# ── 48
fam('sgmeso','환원과 산화 뒤의 대칭',48,[[48,2]])
for n,c in {**HX,**PT,**TT}.items():
    ms=c==c[::-1]
    for rg,en,pr in(('NaBH4','sodium borohydride','alditol'),('데운 묽은 HNO3','warm dilute nitric acid','aldaric acid')):
        r2='NaBH4' if rg=='NaBH4' else 'warm dilute HNO3'
        C('sgmeso',4 if len(c)<4 else 5,f'D-{n[0].upper()+n[1:] if 0 else n} is treated with {r2}. Is the {pr} optically active?',f'D-{n}에 {rg}를 써요. 생긴 {pr}는 빛을 돌릴까요?',
          [['No, it is meso','아니요, meso예요'],['Yes, it is optically active','네, 빛을 돌려요','위아래를 접으면 겹쳐요. 안에 거울면이 있어요.']] if ms else [['Yes, it is optically active','네, 빛을 돌려요'],['No, it is meso','아니요, meso예요','위아래를 접으면 OH의 쪽이 어긋나요.']],
          '양 끝이 같아졌으니 가운데서 접어 보세요.',[f'양 끝이 똑같아져요. C2부터 OH는 {side(c)}이에요.','거꾸로 읽어도 같아서 안에 거울면이 있어요. meso예요.' if ms else '거꾸로 읽으면 달라서 거울면이 없어요. 빛을 돌려요.'],m=fis(c))
fam('sgkw','사슬 늘리기와 줄이기',48,[[48,4]])
for n,c in {**PT,**TT}.items():
    G=PT if len(c)==2 else HX;ok=[INV['1'+c],INV['0'+c]];rest=[x for x in G if x not in ok];ps=[rest[i:i+2] for i in range(0,len(rest),2)]
    f=lambda p:f'D-{p[0]} and D-{p[1]}';g=lambda p:f'D-{p[0]}, D-{p[1]}'
    o=[[f(ok),g(ok)]]+[[f(p),g(p),'C3 아래의 배열이 처음 당과 달라요.'] for p in ps]
    if len(o)<4:o.append([f'D-{ok[0]} only',f'D-{ok[0]}만','새 입체중심은 두 방향이 모두 생겨요.'])
    C('sgkw',5,f'Which sugars form when D-{n} goes through the Kiliani–Fischer synthesis?',f'D-{n}에 Kiliani–Fischer 합성을 하면 어떤 당이 생길까요?',o,'새 C2만 두 가지이고 나머지는 그대로예요.',['CHO 쪽에 탄소가 하나 늘어요.',f"새 C2의 OH가 오른쪽이면 D-{ok[0]}, 왼쪽이면 D-{ok[1]}예요."],m=fis(c))
for n,c in {**HX,**PT}.items():
    G=PT if len(c)==4 else TT;t=INV[c[1:]];o=[[f'D-{t}']]+[[f'D-{x}','','C3 아래의 배열을 그대로 옮겨 보세요.'] for x in G if x!=t]
    if len(o)<3:o+=[[f'L-{t}','','맨 아래 입체중심은 그대로라 D예요.'],[f'D-{n}','','탄소가 하나 줄어야 해요.']]
    C('sgkw',5,f'Which sugar forms when D-{n} goes through the Wohl degradation?',f'D-{n}에 Wohl degradation을 하면 어떤 당이 생길까요?',o,'C1을 떼고 C2를 새 CHO로 보세요.',['C1이 HCN으로 떨어져요. C2가 CHO가 돼요.',f'남은 OH는 {side(c[1:])}이라 D-{t}예요.'],m=fis(c))
# ── 49 아미노산
AA=dict(G=('glycine','NP'),A=('L-alanine','NP'),V=('L-valine','NP'),L=('L-leucine','NP'),I=('L-isoleucine','NP'),M=('L-methionine','NP'),F=('L-phenylalanine','NP'),W=('L-tryptophan','NP'),P=('L-proline','NP'),S=('L-serine','P'),T=('L-threonine','P'),C=('L-cysteine','P'),Y=('L-tyrosine','P'),N=('L-asparagine','P'),Q=('L-glutamine','P'),D=('L-aspartic acid','A'),E=('L-glutamic acid','A'),K=('L-lysine','B'),R=('L-arginine','B'),H=('L-histidine','B'))
SM=dict(zip(AA,py2opsin([AA[k][0] for k in AA])));SM={k:kek(v) for k,v in SM.items()}
T3=dict(G='Gly',A='Ala',V='Val',L='Leu',I='Ile',M='Met',F='Phe',W='Trp',P='Pro',S='Ser',T='Thr',C='Cys',Y='Tyr',N='Asn',Q='Gln',D='Asp',E='Glu',K='Lys',R='Arg',H='His')
nm=lambda k:AA[k][0].replace('L-','')
FEAT=dict(G='R이 H 하나예요.',A='R이 CH3예요.',V='R이 CH(CH3)2예요.',L='R이 CH2CH(CH3)2예요.',I='R이 CH(CH3)CH2CH3예요.',M='R에 S–CH3가 있어요.',F='R이 CH2와 benzene 고리예요.',W='R에 고리 둘이 붙은 indole이 있어요.',P='N이 고리에 묶인 2차 amine이에요.',S='R이 CH2OH예요.',T='R이 CH(OH)CH3예요.',C='R이 CH2SH예요.',Y='R의 benzene 고리에 OH가 있어요.',N='R 끝이 CONH2이고 CH2가 하나예요.',Q='R 끝이 CONH2이고 CH2가 둘이에요.',D='R 끝이 COOH이고 CH2가 하나예요.',E='R 끝이 COOH이고 CH2가 둘이에요.',K='R이 탄소 넷 뒤에 NH2예요.',R='R 끝에 N이 셋인 guanidine이 있어요.',H='R에 N이 둘인 오각 고리가 있어요.')
NEAR=dict(G='AVS',A='GVS',V='LIA',L='IVM',I='LVM',M='CLK',F='YWH',W='FYH',P='VGH',S='TCA',T='SVC',C='SMA',Y='FWS',N='QDE',Q='NED',D='ENQ',E='DQN',K='RQM',R='KHQ',H='WRP')
fam('aaname','곁사슬 보고 이름 맞히기',49,[[49,1],[49,0]])
for k in AA:C('aaname',2,'Which amino acid is this?','이 아미노산은 무엇일까요?',[[nm(k)]]+[[nm(x),'',FEAT[x]] for x in NEAR[k]],'곁사슬만 떼어 보세요.',['α 탄소에서 NH2, COOH, H를 빼면 곁사슬이 남아요.',FEAT[k]+f' {nm(k)}이에요.' if 0 else FEAT[k]],m=SM[k])
CL=dict(NP=('Nonpolar','극성이 없어요'),P=('Polar but neutral','극성이지만 중성이에요'),A=('Acidic','산성이에요'),B=('Basic','염기성이에요'))
WH=dict(NP='O나 N이 곁사슬에 없거나 물과 잘 어울리지 않아요.',P='수소결합은 하지만 중성에서 전하가 없어요.',A='중성에서 COO⁻가 돼요.',B='중성 근처에서 H⁺를 받을 수 있는 N이 있어요.')
for k in AA:
    c=AA[k][1];C('aaname',3,f'How is the side chain of {nm(k)} classified?',f'{nm(k)}의 곁사슬은 어떤 무리일까요?',[list(CL[c])]+[[*CL[x],f'{FEAT[k][:-1]}. 이 무리가 아니에요.' if 0 else FEAT[k]] for x in CL if x!=c],'곁사슬에 COOH나 염기성 N이 있는지 보세요.',[FEAT[k],WH[c]],m=SM[k])
fam('aapi','등전점과 전하',49,[[49,2]])
PK=dict(A=(2.34,9.69),N=(2.02,8.80),Q=(2.17,9.13),G=(2.34,9.60),I=(2.36,9.60),L=(2.36,9.60),M=(2.28,9.21),F=(1.83,9.13),P=(1.99,10.60),S=(2.21,9.15),T=(2.09,9.10),W=(2.83,9.39),V=(2.32,9.62),D=(1.88,3.65,9.60),E=(2.19,4.25,9.67),K=(2.18,8.95,10.53),R=(2.17,9.04,12.48),H=(1.82,6.00,9.17))
PI={}
for k,v in PK.items():
    c=AA[k][1];a,b=(v[0],v[1]) if c in('NP','P','A') else (v[1],v[2]);p=round((a+b)/2+1e-9,2);PI[k]=p
    ls=', '.join(f'{x:.2f}' for x in v[:-1])+f' and {v[-1]:.2f}';lk=', '.join(f'{x:.2f}' for x in v)
    why={'NP':'중성 곁사슬이라 두 값의 평균이에요.','P':'중성 곁사슬이라 두 값의 평균이에요.','A':'산성 곁사슬이라 작은 두 값의 평균이에요.','B':'염기성 곁사슬이라 큰 두 값의 평균이에요.'}[c]
    N('aapi',3 if len(v)==2 else 5,f'{nm(k).capitalize()} has pKa values of {ls}. What is its isoelectric point?',f'{nm(k)}의 pKa는 {lk}예요. 등전점은 얼마일까요?',p,'','전하가 0인 모습의 양옆 pKa를 고르세요.',[why,f'({a:.2f} + {b:.2f}) ÷ 2 = {(a+b)/2:.3f}'.rstrip('0').rstrip('.')+'이에요.'],l=0.02)
for k,p in PI.items():
    for pH in(1.0,p,12.5):
        if abs(pH-p)<1 and pH!=p:continue
        st=0 if pH==p else (1 if pH<p else -1);op={0:['It does not move','움직이지 않아요'],1:['Toward the negative electrode','(−)극 쪽으로'],-1:['Toward the positive electrode','(+)극 쪽으로']}
        ex={0:f'pH가 등전점 {p:.2f}과 같아 전하가 0이에요.',1:f'pH가 등전점 {p:.2f}보다 작아 +를 띠어요.',-1:f'pH가 등전점 {p:.2f}보다 커서 −를 띠어요.'}
        C('aapi',4,f'{nm(k).capitalize()} has an isoelectric point of {p:.2f}. Which way does it move during electrophoresis at pH {pH if pH==p else pH:g}?' if pH!=p else f'{nm(k).capitalize()} has an isoelectric point of {p:.2f}. Which way does it move during electrophoresis at pH {p:.2f}?',f'{nm(k)}의 등전점은 {p:.2f}예요. pH '+(f'{p:.2f}' if pH==p else f'{pH:g}')+'에서 전기영동을 하면 어느 쪽으로 갈까요?',[op[st]]+[op[x]+[ex[st]] for x in op if x!=st],'pH와 등전점을 견주세요.',[ex[st],{0:'끌어당기는 극이 없어요.',1:'+는 (−)극으로 끌려가요.',-1:'−는 (+)극으로 끌려가요.'}[st]])
fam('pepread','peptide 읽고 자르기',49,[[49,4],[49,5]])
NOP=[k for k in AA if k not in'HPC'];seq=lambda q:'-'.join(T3[x] for x in q)
for i in range(16):
    n=R.randint(3,7);q=[R.choice(NOP) for _ in range(n)]
    while q[0]==q[-1]:q[-1]=R.choice(NOP)
    end=i%2;t=q[-1] if end else q[0];mid=[x for x in dict.fromkeys(q) if x not in(q[0],q[-1])][:2]
    C('pepread',2,f"Which residue is the {'C' if end else 'N'}-terminal amino acid of {seq(q)}?",f"{seq(q)}에서 {'C' if end else 'N'} 끝 아미노산은 무엇일까요?",[[T3[t]],[T3[q[0] if end else q[-1]],'','반대쪽 끝이에요.']]+[[T3[x],'','사슬 가운데 있어요.'] for x in mid],'N 끝은 왼쪽에 적어요.',['peptide는 N 끝을 왼쪽에, C 끝을 오른쪽에 적어요.',f"{'오른쪽' if end else '왼쪽'} 끝은 {T3[t]}예요."])
for n in(3,5,6,8,10,12,20):N('pepread',2,f'How many peptide bonds does a linear peptide with {n} residues contain?',f'아미노산 {n}개가 한 줄로 이어진 peptide에는 peptide bond가 몇 개일까요?',n-1,'개','구슬과 구슬 사이를 세어 보세요.',['아미노산 둘 사이마다 하나씩이에요.',f'{n} − 1 = {n-1}개예요.'])
for i in range(20):
    n=R.randint(5,9);NN=[k for k in 'GAVLIFSTYDEKRNQ'];q=[R.choice(NN) for _ in range(n)];z=sum(x in'KR' for x in q)-sum(x in'DE' for x in q)
    if i%4==0:q[1]='K';q[-2]='D';z=sum(x in'KR' for x in q)-sum(x in'DE' for x in q)
    pp=sum(x in'KR' for x in q);mm=sum(x in'DE' for x in q)
    N('pepread',5,f'What is the net charge of {seq(q)} at pH 7? Use a minus sign for a negative charge.',f'pH 7에서 {seq(q)}의 전체 전하는 얼마일까요? 음전하면 −를 붙이세요.',z,'','양 끝의 +1과 −1은 서로 지워져요.',['N 끝은 +1, C 끝은 −1이라 서로 지워져요.',f'Lys와 Arg가 {pp}개, Asp와 Glu가 {mm}개예요.',f'{pp} − {mm} = {z}이에요.'.replace('= -','= −')])
for i in range(24):
    en=i%2;cut='FYW' if en else 'KR';nme='chymotrypsin' if en else 'trypsin';n=R.randint(7,10);q=[R.choice('GAVLISTDEN') for _ in range(n)]
    for p in R.sample(range(1,n-1),R.randint(1,3)):q[p]=R.choice(cut)
    if R.random()<.6:
        p=R.randrange(1,n-1)
        if q[p] not in cut:q[p]=R.choice('KR' if en else 'FYW')
    k=sum(x in cut for x in q[:-1])
    N('pepread',4,f'{nme.capitalize()} cuts {seq(q)}. How many fragments form?',f'{nme}이 {seq(q)}를 잘라요. 조각은 몇 개가 될까요?',k+1,'개',f"{'Phe, Tyr, Trp' if en else 'Lys, Arg'}의 C 쪽을 자르세요.",[f"자르는 자리는 {'Phe, Tyr, Trp' if en else 'Lys, Arg'}의 바로 뒤예요.",f'{k}곳이 잘려 조각은 {k+1}개예요.'])
# ── 51 지질
fam('fatn','지방산의 이중결합과 H2',51,[[51,0],[51,1]])
FA=[(14,0,'myristic acid'),(16,0,'palmitic acid'),(18,0,'stearic acid'),(16,1,'palmitoleic acid'),(18,1,'oleic acid'),(18,2,'linoleic acid'),(18,3,'linolenic acid'),(20,4,'arachidonic acid')]
for c,d,n in FA:
    if d:N('fatn',2,f'{n.capitalize()} is written {c}:{d}. How many moles of H2 does one mole need to become fully saturated?',f'{n}는 {c}:{d}로 적어요. 1몰을 모두 포화시키려면 H2가 몇 몰 필요할까요?',d,'몰','뒤의 숫자가 C=C의 수예요.',[f'C=C가 {d}개예요.','C=C 하나에 H2 한 몰씩 붙어요.'])
for a in itertools.islice(itertools.combinations_with_replacement(FA,3),0,None,9):
    t=sum(x[1] for x in a);cc=sum(x[0] for x in a)+3;w=', '.join(x[2] for x in a[:-1])+' and '+a[-1][2];w2=', '.join(f'{x[2]}({x[0]}:{x[1]})' for x in a);w1=', '.join(f'{x[2]} ({x[0]}:{x[1]})' for x in a)
    if t:N('fatn',4,f'A fat is made from glycerol and three acids: {w1}. How many moles of H2 fully hydrogenate one mole of the fat?',f'glycerol과 {w2}로 된 지방이 있어요. 1몰을 모두 수소로 채우려면 H2가 몇 몰 필요할까요?',t,'몰','세 사슬의 C=C를 모두 더하세요.',[f"C=C는 {' + '.join(str(x[1]) for x in a)} = {t}개예요.",'C=O에는 붙지 않으니 C=C만 세요.'])
    N('fatn',4,f'A fat is made from glycerol and three acids: {w1}. How many carbon atoms are in one molecule?',f'glycerol과 {w2}로 된 지방이 있어요. 한 분자의 탄소는 모두 몇 개일까요?',cc,'개','glycerol의 탄소 셋을 잊지 마세요.',[f"지방산이 {' + '.join(str(x[0]) for x in a)} = {cc-3}개예요.",f'glycerol 3개를 더하면 {cc}개예요.'])
MP=[(18,0),(18,1),(18,2),(18,3)]
for x,y in itertools.combinations(MP,2):
    nx=[f[2] for f in FA if f[:2]==x][0];ny=[f[2] for f in FA if f[:2]==y][0]
    C('fatn',3,f'Which fatty acid has the higher melting point, {nx} ({x[0]}:{x[1]}) or {ny} ({y[0]}:{y[1]})?',f'{nx}({x[0]}:{x[1]})와 {ny}({y[0]}:{y[1]}) 가운데 녹는점이 더 높은 것은 무엇일까요?',[[nx],[ny,'','cis C=C가 더 많아 사슬이 더 꺾여요.']],'사슬이 곧을수록 잘 쌓여요.',['탄소 수가 같아서 C=C의 수만 견주면 돼요.',f'{nx} 쪽이 덜 꺾여 가지런히 쌓이고 녹는점이 높아요.'])
fam('terp','terpenoid의 무리',51,[[51,4]])
TP=[('Limonene','CC(=C)C1CCC(C)=CC1'),('Menthol','CC(C)C1CCC(C)CC1O'),('Geraniol','CC(C)=CCCC(C)=CCO'),('Linalool','CC(C)=CCCC(C)(O)C=C'),('Camphor','CC1(C)C2CCC1(C)C(=O)C2'),('Carvone','CC(=C)C1CC=C(C)C(=O)C1'),('Farnesol','CC(C)=CCCC(C)=CCCC(C)=CCO'),('Humulene','CC1=CCC(C)(C)C=CCC(C)=CCC1'),('Retinol','CC1=C(C(C)(C)CCC1)C=CC(C)=CC=CC(C)=CCO'),('Squalene','CC(C)=CCCC(C)=CCCC(C)=CCCC=C(C)CCC=C(C)CCC=C(C)C')]
TN={10:('monoterpenoid',2),15:('sesquiterpenoid',3),20:('diterpenoid',4),30:('triterpenoid',6),40:('tetraterpenoid',8)}
for n,s in TP:
    c=sum(a.GetSymbol()=='C' for a in Chem.MolFromSmiles(s).GetAtoms());w,u=TN[c];x={'m':s} if c<30 else {}
    C('terp',3,f'{n} has {c} carbon atoms. Which class of terpenoid is it?',f'{n[0].lower()+n[1:]}에는 탄소가 {c}개 있어요. 어떤 무리의 terpenoid일까요?',[[w]]+[[TN[z][0],'',f'탄소가 {z}개일 때예요.'] for z in sorted(TN,key=lambda z:(abs(z-c),z)) if z!=c][:3],'탄소를 5로 나눠 보세요.',[f'{c} ÷ 5 = {u}라 isoprene 조각이 {u}개예요.',f'조각 {u}개짜리를 {w}라고 해요.'],**x)
for c,(w,u) in TN.items():
    N('terp',2,f'How many isoprene units make up a {w}?',f'{w}는 isoprene 조각 몇 개로 되어 있을까요?',u,'개','탄소 수를 5로 나누세요.',[f'{w}의 탄소는 {c}개예요.',f'{c} ÷ 5 = {u}개예요.'])
    N('terp',2,f'How many carbon atoms does a typical {w} have?',f'{w}에는 보통 탄소가 몇 개일까요?',c,'개','조각 하나에 탄소가 다섯이에요.',[f'{w}는 조각이 {u}개예요.',f'{u} × 5 = {c}개예요.'])
# ── 52 핵산
fam('dnapair','짝이 되는 가닥과 수소결합',52,[[52,1]])
CM=dict(A='T',T='A',G='C',C='G');ds=lambda s:f'(5′) {s} (3′)'
SEEN=set()
def rs(n):
    while 1:
        s=''.join(R.choice('ACGT') for _ in range(n));c=''.join(CM[x] for x in s)
        if len({s,c,c[::-1],s[::-1]})==4 and s not in SEEN:SEEN.add(s);return s,c
for i in range(24):
    s,c=rs(R.choice([5,6,7]));C('dnapair',4,f'Which DNA strand pairs with {ds(s)}?',f'{ds(s)}와 짝이 되는 DNA 가닥은 무엇일까요?',[[ds(c[::-1])],[ds(c),'','짝은 맞지만 방향을 뒤집지 않았어요. 두 가닥은 반대로 달려요.'],[ds(s[::-1]),'','순서만 뒤집었어요. A는 T, G는 C로 바꿔야 해요.'],[ds(s),'','같은 가닥이에요.']],'짝을 적은 다음 5′부터 다시 읽으세요.',[f'짝을 차례로 적으면 (3′) {c} (5′)예요.',f'5′부터 다시 적으면 {c[::-1]}이에요.' if 0 else f'5′부터 다시 적으면 {ds(c[::-1])}예요.'])
for i in range(18):
    s,c=rs(R.choice([6,7,8,9]));at=sum(x in'AT' for x in s);gc=len(s)-at
    N('dnapair',3,f'How many hydrogen bonds hold {ds(s)} to its complementary DNA strand?',f'{ds(s)}와 그 짝 DNA 가닥 사이에는 염기 수소결합이 몇 개일까요?',2*at+3*gc,'개','A–T는 2개, G–C는 3개예요.',[f'A와 T가 {at}개, G와 C가 {gc}개예요.',f'{at} × 2 + {gc} × 3 = {2*at+3*gc}개예요.'])
for g in(12,16,18,21,23,27,31,34):
    b,w=R.choice([('G','A'),('C','T'),('A','C'),('T','G')]);o=50-g
    N('dnapair',3,f'A double-stranded DNA sample contains {g}% {b}. What percent is {w}?',f'어떤 이중 가닥 DNA는 {b}가 {g}%예요. {w}는 몇 퍼센트일까요?',o,'%',f'{b}와 짝의 몫부터 더하세요.',[f'{b}와 짝인 {CM[b]}도 {g}%라 합이 {2*g}%예요.',f'남은 {100-2*g}%를 반으로 나누면 {o}%예요.'])
CT={}
bs='UCAG';am='FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
for i,(a,b,c) in enumerate(itertools.product(bs,bs,bs)):CT[a+b+c]=am[i]
assert CT['AUG']=='M' and CT['UGG']=='W' and CT['UAA']=='*' and CT['GAU']=='D'
fam('rnacode','mRNA와 유전 암호',52,[[52,3],[52,4],[52,5]])
for i in range(14):
    s,c=rs(6);m=s.replace('T','U')
    if m==s:continue
    o=[[ds(m)]]
    for x,y in((s,'T가 남았어요. RNA는 U를 써요.'),(c.replace('T','U'),'sense 가닥의 짝을 적었어요. mRNA는 sense와 같은 순서예요.'),(m[::-1],'방향이 뒤집혔어요.')):
        if ds(x) not in [z[0] for z in o]:o.append([ds(x),'',y])
    C('rnacode',3,f'The sense (coding) strand of a gene reads {ds(s)}. What is the mRNA sequence?',f'유전자의 sense 가닥이 {ds(s)}예요. mRNA의 순서는 무엇일까요?',o,'T만 U로 바꾸세요.',['mRNA는 antisense 가닥에 짝을 맞춰 만들어져요.','그래서 sense 가닥과 순서가 같고 T만 U예요.'])
cod=[c for c in CT if CT[c]!='*']
for i in range(30):
    q=R.sample(cod,3);p=[CT[x] for x in q]
    if len(set(p))<3:continue
    a=seq(p);alt=[(seq(p[::-1]),'거꾸로 읽었어요. 5′부터 읽고 N 끝부터 적어요.'),(seq([p[1],p[0],p[2]]),'앞의 두 codon이 바뀌었어요.'),(seq([p[0],p[2],p[1]]),'뒤의 두 codon이 바뀌었어요.')]
    C('rnacode',5,f"Translate this mRNA from its first base: (5′) {' '.join(q)} (3′).",f"이 mRNA를 첫 염기부터 번역하세요. (5′) {' '.join(q)} (3′)",[[a]]+[[x,'',y] for x,y in alt],'세 글자씩 끊어 표에서 찾으세요.',[', '.join(f'{x}는 {T3[y]}' for x,y in zip(q,p))+'예요.',f'5′ 쪽이 N 끝이라 {a}예요.'])
RC=dict(A='U',U='A',G='C',C='G')
for x in R.sample(cod,22):
    y=''.join(RC[b] for b in x);
    if len({x,y,x[::-1],y[::-1]})<4:continue
    C('rnacode',5,f'What tRNA anticodon, written 5′ to 3′, pairs with the codon (5′) {x} (3′)?',f'codon (5′) {x} (3′)와 짝이 되는 tRNA anticodon을 5′부터 적으면 무엇일까요?',[[y[::-1]],[y,'','짝은 맞지만 3′부터 적었어요.'],[x[::-1],'','순서만 뒤집었어요.'],[x,'','codon을 그대로 적었어요.']],'짝을 적은 뒤 뒤집으세요.',[f'짝을 차례로 적으면 (3′) {y} (5′)예요.',f'5′부터 적으면 {y[::-1]}예요.'])
for x in ['UAA','UAG','UGA','AUG']+R.sample([c for c in cod if c!='AUG'],14):
    a=CT[x];rt=T3[a] if a!='*' else 'Stop';pool=[c for c in cod if CT[c]!=a and sum(p!=q for p,q in zip(c,x))==1];R.shuffle(pool);D=[]
    for c in pool:
        if CT[c] not in [z[0] for z in D]:D.append((CT[c],c))
        if len(D)==3:break
    C('rnacode',2,f'What does the codon (5′) {x} (3′) stand for?',f'codon (5′) {x} (3′)는 무엇을 뜻할까요?',[[rt,'멈춤' if rt=='Stop' else '']]+[[T3[z],'',f'{c}일 때예요.'] for z,c in D],'첫째, 둘째, 셋째 글자 차례로 표를 찾으세요.',[f'첫째 {x[0]}, 둘째 {x[1]}, 셋째 {x[2]}를 찾아요.','멈추라는 신호예요.' if a=='*' else f'{T3[a]}를 뜻해요.'+(' 시작 신호이기도 해요.' if x=='AUG' else '')])
# ── 53 대사
fam('betaox','지방산 자르고 만들기',53,[[53,1],[53,2]])
for n in range(6,25,2):
    N('betaox',3,f'How many turns of β-oxidation convert a saturated C{n} fatty acid completely into acetyl CoA?',f'탄소 {n}개인 포화 지방산을 모두 acetyl CoA로 바꾸려면 β-oxidation을 몇 번 돌아야 할까요?',n//2-1,'번','마지막 한 번에서는 둘이 함께 나와요.',[f'탄소 {n}개는 둘씩 {n//2}조각이에요.',f'{n//2}조각으로 나누려면 {n//2-1}번 자르면 돼요.'])
    N('betaox',2,f'How many acetyl CoA molecules come from one saturated C{n} fatty acid?',f'탄소 {n}개인 포화 지방산 하나에서 acetyl CoA는 몇 개 나올까요?',n//2,'개','acetyl의 탄소는 둘이에요.',['탄소 둘씩 잘려요.',f'{n} ÷ 2 = {n//2}개예요.'])
    if n<=20:N('betaox',4,f'How many malonyl CoA molecules are used to build a saturated C{n} fatty acid from one acetyl CoA?',f'acetyl CoA 하나에서 시작해 탄소 {n}개인 포화 지방산을 만들려면 malonyl CoA가 몇 개 쓰일까요?',n//2-1,'개','첫 탄소 둘은 acetyl CoA에서 와요.',[f'처음 탄소 2개를 빼면 {n-2}개가 남아요.',f'한 번에 둘씩 늘어 {(n-2)//2}번이에요. malonyl CoA도 {(n-2)//2}개예요.'])
fam('atpc','ATP로 밀어 주기',53,[[53,0]])
for i,(rx,ko,g) in enumerate([('glucose + phosphate → glucose 6-phosphate','glucose + 인산 → glucose 6-phosphate',13.8),('fructose 6-phosphate + phosphate → fructose 1,6-bisphosphate','fructose 6-phosphate + 인산 → fructose 1,6-bisphosphate',16.3),('glycerol + phosphate → glycerol 3-phosphate','glycerol + 인산 → glycerol 3-phosphate',9.2)]+[(f'reaction {c}',f'반응 {c}',v) for c,v in zip('ABCDEFGH',(5.0,12.5,18.4,20.9,25.1,28.0,33.5,40.2))]):
    z=round(g-30.5,1)
    N('atpc',4,f'The step {rx} has ΔG°′ = +{g} kJ/mol. ATP hydrolysis has ΔG°′ = −30.5 kJ/mol. What is ΔG°′ for the coupled reaction?',f'{ko}의 ΔG°′는 +{g} kJ/mol이고 ATP 가수분해는 −30.5 kJ/mol이에요. 둘을 묶은 반응의 ΔG°′는 얼마일까요?',z,'kJ/mol','두 값을 부호까지 더하세요.',[f'+{g} − 30.5 = {z}이에요.'.replace('= -','= −'),'음수라 저절로 갈 수 있어요.' if z<0 else '아직 양수라 이것만으로는 저절로 가지 않아요.'],l=0.1)
fam('transam','amino acid에서 α-keto acid로',53,[[53,7]])
KA={}
for k in 'AVLIFDEMSY':
    m=Chem.MolFromSmiles(SM[k]);r=Chem.AllChem.ReactionFromSmarts if 0 else None
from rdkit.Chem import AllChem
rk=AllChem.ReactionFromSmarts('[NH2][CH1:1]([C:2](=[O:3])[OH:4])[C:5]>>O=[CH0:1]([C:2](=[O:3])[OH:4])[C:5]')
rh=AllChem.ReactionFromSmarts('[NH2][CH1:1]([C:2](=[O:3])[OH:4])[C:5]>>O[CH1:1]([C:2](=[O:3])[OH:4])[C:5]')
rd=AllChem.ReactionFromSmarts('[NH2][CH1:1]([C:2](=[O:3])[OH:4])[C:5]>>[CH2:1]([C:2](=[O:3])[OH:4])[C:5]')
def run(rx,s):
    m=Chem.MolFromSmiles(s);Chem.RemoveStereochemistry(m);p=rx.RunReactants((m,))[0][0];Chem.SanitizeMol(p);return kek(Chem.MolToSmiles(p,isomericSmiles=False))
flat=lambda s:kek(Chem.MolToSmiles(Chem.MolFromSmiles(s),isomericSmiles=False))
for k in 'AVLIFDEMSYNQ':
    C('transam',4,f'{nm(k).capitalize()} gives up its amino group by transamination. Which α-keto acid forms?',f'{nm(k)}이 transamination으로 NH2를 넘겨요. 어떤 α-keto acid가 생길까요?'.replace('이 trans',' 분자가 trans'),[['§'+run(rk,SM[k])],['§'+run(rh,SM[k]),'','OH가 됐어요. transamination은 C=O를 남겨요.'],['§'+run(rd,SM[k]),'','N만 사라졌어요. 그 자리는 C=O가 돼요.'],['§'+flat(SM[k]).replace('C(=O)O','C(N)=O',1) if 0 else '§'+kek(Chem.MolToSmiles(AllChem.ReplaceSubstructs(Chem.MolFromSmiles(run(rk,SM[k])),Chem.MolFromSmarts('[OX2H1;$(OC(=O)C(=O))]'),Chem.MolFromSmiles('N'))[0])),'','COOH가 amide로 바뀌었어요. COOH는 그대로예요.']],'NH2가 붙은 탄소만 바꾸세요.',['PLP가 α 탄소의 NH2를 받아 가요.','그 탄소의 CH–NH2가 C=O로 바뀌고 나머지는 그대로예요.'],m=flat(SM[k]))
# ── 54 고리형 반응
fam('perel','con인가 dis인가',54,[[54,3],[54,2]])
for n in(4,6,8,10,12):
    for lt in(0,1):
        for op in(0,1):
            con=((n//2)%2==0)^(lt==1);a,b=('Conrotatory','Disrotatory') if con else ('Disrotatory','Conrotatory');kn={'Conrotatory':'conrotatory','Disrotatory':'disrotatory'}
            q=(f'A ring opens in an electrocyclic reaction that involves {n} electrons. How do the ends turn under ' if op else f'A polyene with {n} π electrons closes to a ring in an electrocyclic reaction. How do the ends turn under ')+('light?' if lt else 'heat?')
            ko=(f'전자 {n}개가 움직이며 고리가 열리는 electrocyclic 반응이에요. ' if op else f'π 전자가 {n}개인 polyene이 고리로 닫혀요. ')+('빛을' if lt else '열을')+' 줄 때 양 끝은 어떻게 돌까요?'
            C('perel',4 if n<10 else 5,q,ko,[[a,kn[a]],[b,kn[b],'전자쌍의 수를 다시 세어 보세요.']],'전자쌍이 짝수인지 홀수인지부터 세세요.',[f'전자 {n}개는 {n//2}쌍이에요. '+('짝수예요.' if n//2%2==0 else '홀수예요.'),('열에서는 ' if not lt else '빛에서는 ')+('짝수가 con, 홀수가 dis' if not lt else '열과 반대로 짝수가 dis, 홀수가 con')+'예요.'])
fam('percy','열로 될까, 빛으로 될까',54,[[54,4]])
for m_,n_ in((2,2),(4,2),(4,4),(6,4),(6,2),(8,2)):
    e=m_+n_;odd=(e//2)%2==1
    C('percy',4,f'A [{m_} + {n_}] cycloaddition in which both partners react on one face (suprafacial) is symmetry-allowed under which condition?',f'양쪽이 모두 같은 면으로 만나는(suprafacial) [{m_} + {n_}] 고리 첨가는 어떤 조건에서 허용될까요?',[['Heat','열'],['Light','빛',f'전자 {e}개는 {e//2}쌍, 홀수라 열에서 돼요.']] if odd else [['Light','빛'],['Heat','열',f'전자 {e}개는 {e//2}쌍, 짝수라 열에서는 부호가 어긋나요.']],'두 숫자를 더해 전자쌍을 세세요.',[f'{m_} + {n_} = {e}개, {e//2}쌍이에요.','홀수 쌍은 열에서 같은 면끼리 맞아요.' if odd else '짝수 쌍은 빛을 받아야 같은 면끼리 맞아요.'])
    N('percy',2,f'How many π electrons take part in a [{m_} + {n_}] cycloaddition?',f'[{m_} + {n_}] 고리 첨가에는 π 전자가 몇 개 참여할까요?',e,'개','대괄호 속 숫자가 π 전자의 수예요.',['숫자는 두 분자가 내놓는 π 전자의 수예요.',f'{m_} + {n_} = {e}개예요.'])
fam('homo','HOMO 찾기',54,[[54,1]])
for n in(2,4,6,8,10):
    for ex in(0,1):
        a=n//2+ex
        N('homo',4 if ex else 3,f'A conjugated chain has {n} sp2 carbons and {n} π electrons. '+('After it absorbs one photon, which molecular orbital is its HOMO?' if ex else 'Which molecular orbital is its ground-state HOMO?')+' Enter the number.',f'sp2 탄소 {n}개가 이어진 사슬에 π 전자가 {n}개 있어요. '+('빛을 하나 받은 뒤의 HOMO는' if ex else '바닥상태의 HOMO는')+' 몇 번째 분자 orbital일까요?',a,'번째','아래 칸부터 둘씩 채우세요.',[f'전자 {n}개가 둘씩 {n//2}칸을 채워요. 바닥상태의 HOMO는 ψ{chr(0x2080+n//2) if n//2<10 else n//2}예요.']+(['빛을 받으면 전자 하나가 바로 위 칸으로 올라가요.',f'그래서 {a}번째가 HOMO예요.'] if ex else ['가장 높이 찬 칸이 HOMO예요.']))
# ── 55 고분자
fam('polydp','고분자의 길이 셈하기',55,[[55,0],[55,3]])
for nme,fw,seg in(('polyethylene',28.05,'C2H4'),('polypropylene',42.08,'C3H6'),('poly(vinyl chloride)',62.50,'C2H3Cl'),('polystyrene',104.15,'C8H8'),('poly(methyl methacrylate)',100.12,'C5H8O2'),('polyacrylonitrile',53.06,'C3H3N'),('polytetrafluoroethylene',100.02,'C2F4')):
    for u in R.sample([200,400,500,800,1000,1500,2000,2500],2):
        M=round(fw*u);N('polydp',3,f'A {nme} chain has a mass of {M:,} g/mol. Each repeating unit ({seg}) has a mass of {fw:.2f} g/mol. About how many units are in the chain?',f'어떤 {nme} 사슬의 몰질량은 {M:,} g/mol이고, 되풀이되는 단위({seg})는 {fw:.2f} g/mol이에요. 단위는 약 몇 개일까요?',u,'개','전체를 단위 하나로 나누세요.',[f'{M:,} ÷ {fw:.2f}이에요.',f'약 {u}개예요.'],l=round(u*.02))
fam('polykind','monomer에 맞는 중합 고르기',55,[[55,0]])
CA=['C=C(C)C','C=COC','C=COCC','C=COC(C)C'];AN=['C=CC#N','C=C(C#N)C(=O)OC','C=C[N+](=O)[O-]','C=CC(=O)OC','C=C(C)C(=O)OC']
for s in CA:C('polykind',4,'Does this monomer suit cationic or anionic polymerization?','이 monomer에는 양이온 중합과 음이온 중합 가운데 무엇이 맞을까요?',[['Cationic','양이온 중합'],['Anionic','음이온 중합','전자를 당기는 가지가 없어 음이온을 붙들지 못해요.']],'가지가 전자를 주는지 당기는지 보세요.',['가지가 전자를 내줘요.','자라는 끝의 +를 도와주니 양이온 중합에 맞아요.'],m=s)
for s in AN:C('polykind',4,'Does this monomer suit cationic or anionic polymerization?','이 monomer에는 양이온 중합과 음이온 중합 가운데 무엇이 맞을까요?',[['Anionic','음이온 중합'],['Cationic','양이온 중합','전자를 당기는 가지는 양이온을 더 힘들게 해요.']],'가지가 전자를 주는지 당기는지 보세요.',['가지가 전자를 당겨요.','자라는 끝의 −를 나눠 가지니 음이온 중합에 맞아요.'],m=s)
fam('polylink','단계 중합의 이음매',55,[[55,3]])
LK={'polyamide':('amide','diamine과 diacid'),'polyester':('ester','diol과 diacid'),'polyurethane':('urethane','diol과 diisocyanate'),'polycarbonate':('carbonate','diol과 carbonate')}
NK={'polyamide':'amide는 N–H와 C=O가 만나야 생겨요.','polyester':'ester는 OH와 COOH가 만나야 생겨요.','polyurethane':'urethane은 OH와 N=C=O가 만나야 생겨요.','polycarbonate':'carbonate는 OH 둘이 C=O 하나의 양쪽에 붙어야 생겨요.'}
PR=[('NCCCCCCN','O=C(O)CCCCC(=O)O','polyamide'),('NCCCCN','O=C(O)CCCCC(=O)O','polyamide'),('NCC1=CC=CC(CN)=C1','O=C(O)CCCCC(=O)O','polyamide'),('NC1=CC=C(N)C=C1','O=C(Cl)C1=CC=C(C(=O)Cl)C=C1','polyamide'),('OCCO','O=C(O)C1=CC=C(C(=O)O)C=C1','polyester'),('OCCCCO','O=C(O)C1=CC=C(C(=O)O)C=C1','polyester'),('OCCO','O=C(O)CCCCC(=O)O','polyester'),('OCCCO','O=C(O)CCC(=O)O','polyester'),('OCCO','O=C=NCCCCCCN=C=O','polyurethane'),('OCCCCO','O=C=NC1=CC=C(N=C=O)C=C1','polyurethane'),('OCCCO','O=C=NCCCCN=C=O','polyurethane')]
for a,b,k in PR:C('polylink',3,'These two monomers react by step-growth polymerization. What kind of polymer forms?','이 두 monomer가 단계 중합을 해요. 어떤 고분자가 생길까요?',[[k]]+[[x,'',NK[x]] for x in LK if x!=k],'두 분자의 끝에 무엇이 달렸는지 보세요.',[f'{LK[k][1]}가 만났어요.',f'이음매가 {LK[k][0]}라 {k}예요.'],m2=[a,b])
fam('rcm','ring-closing metathesis의 고리 크기',55,[[55,4]])
for n in(3,4,5,6,8,10,12):
    s='C=C'+'C'*n+'C=C';N('rcm',4,'This diene undergoes ring-closing metathesis. How many atoms are in the new ring?','이 diene이 ring-closing metathesis를 해요. 새 고리는 원자 몇 개로 될까요?',n+2,'개','양 끝의 CH2는 고리에 들어가지 않아요.',['양 끝의 CH2 둘이 만나 ethylene으로 나가요.',f'사슬의 탄소 {n+4}개에서 2개를 빼면 {n+2}개예요.'],m=s)
for a,x,b in((1,'O',1),(2,'O',1),(2,'O',2),(1,'N',1),(2,'N',2),(3,'O',1),(3,'N',2)):
    s='C=C'+'C'*a+x+'C'*b+'C=C';n=a+b+3;N('rcm',5,'This diene undergoes ring-closing metathesis. How many atoms are in the new ring?','이 diene이 ring-closing metathesis를 해요. 새 고리는 원자 몇 개로 될까요?',n,'개',f'{x}도 고리의 원자예요.',['양 끝의 CH2 둘이 ethylene으로 나가요.',f'남은 원자를 {x}까지 세면 {n}개예요.'],m=s)
# ── 더한 수업: 28 조합 화학, 35 빛과 정밀 질량
fam('combi','조합의 수',28,[[28,7]])
for a,b in((6,10),(8,12),(9,15),(12,16),(20,24)):N('combi',2,f'Each of {a} carboxylic acids is joined to each of {b} amines. How many different amides form?',f'carboxylic acid {a}가지를 amine {b}가지와 모두 짝지어요. 서로 다른 amide는 몇 가지일까요?',a*b,'가지','더하지 말고 곱하세요.',[f'산마다 amine {b}가지를 만나요.',f'{a} × {b} = {a*b}가지예요.'])
for a,n in((5,3),(8,3),(12,3),(10,4),(6,4),(20,3),(4,5)):N('combi',4,f'A split synthesis uses {a} building blocks in each of {n} steps. How many different products are possible?',f'split synthesis에서 걸음마다 조각 {a}가지를 쓰고 {n}걸음을 가요. 생성물은 몇 가지까지 나올까요?',a**n,'가지',f'{a}을 {n}번 곱하세요.' if 0 else '걸음마다 종류의 수를 곱하세요.',[f'걸음마다 {a}배가 돼요.',f"{' × '.join([str(a)]*n)} = {a**n:,}가지예요."])
fam('photon','빛의 에너지 셈하기',35,[[35,9],[35,1]])
for lam,e in((2.0e-7,600),(2.4e-7,500),(3.0e-7,400),(4.0e-7,300),(4.8e-7,250),(6.0e-7,200)):
    nmv=round(lam*1e9);N('photon',4,f'Use E = 1.20 × 10⁻⁴ ÷ λ, with E in kJ/mol and λ in meters. What is the energy of light with a wavelength of {nmv} nm?',f'E = 1.20 × 10⁻⁴ ÷ λ를 써요. E는 kJ/mol, λ는 m예요. 파장이 {nmv} nm인 빛의 에너지는 얼마일까요?',e,'kJ/mol','nm를 m로 바꾸는 것부터 하세요. 1 nm는 10⁻⁹ m예요.',[f'{nmv} nm = {nmv/100:g} × 10⁻⁷ m예요.',f'1.20 × 10⁻⁴ ÷ ({nmv/100:g} × 10⁻⁷) = {e} kJ/mol이에요.'],l=max(2,round(e*.01)))
for a,b in((200,400),(300,600),(250,750),(200,800),(350,700),(150,600)):
    k=b//a;C('photon',3,f'How does the energy of one photon of {a} nm light compare with one photon of {b} nm light?',f'{a} nm인 빛의 photon 하나를 {b} nm인 빛의 photon 하나와 견주면 에너지가 어떨까요?',[[f'{k} times as large',f'{k}배로 크다'],[f'1/{k} as large',f'{k}분의 1이다','파장이 짧을수록 에너지가 커요.'],['The same','똑같다','파장이 다르면 에너지도 달라요.']],'파장과 에너지는 반대로 움직여요.',['E = hc ÷ λ라 파장에 거꾸로 비례해요.',f'파장이 {k}분의 1이니 에너지는 {k}배예요.'])
fam('hrms','정밀 질량으로 분자식 찾기',35,[[35,10]])
EX=dict(C=12.0,H=1.007825,N=14.003074,O=15.994915)
def ms(f):return sum(EX[a]*int(n or 1) for a,n in re.findall(r'([A-Z])(\d*)',f))
for g in(('C4H4O','C5H8','C3H4N2'),('C5H8O','C6H12','C4H4O2'),('C6H10O','C7H14','C5H6O2'),('C7H8O','C8H12','C6H4O2'),('C4H8O','C5H12','C3H4O2'),('C8H8O','C9H12','C7H4O2'),('C6H12O','C7H16','C5H8O2'),('C5H10O','C6H14','C4H6O2')):
    assert len({round(ms(x)) for x in g})==1,g
    for t in g[:3]:
        ma=ms(t);C('hrms',5,f'A high-resolution mass spectrum shows a molecular ion at {ma:.4f}. Which formula fits? (C = 12.0000, H = 1.0078, N = 14.0031, O = 15.9949)',f'정밀 질량 분석에서 분자 이온이 {ma:.4f}에 나왔어요. 어느 분자식일까요? (C = 12.0000, H = 1.0078, N = 14.0031, O = 15.9949)',[[t]]+[[x,'',f'{ms(x):.4f}이에요.' if 0 else f'계산하면 {ms(x):.4f}예요.'] for x in g if x!=t],'후보마다 소수점 아래까지 더하세요.',[f'세 분자식은 정수로 모두 {round(ma)}예요.',f'소수점까지 더하면 {t}가 {ma:.4f}로 맞아요.'])
# 받침에 맞는 조사
def bat(w):
    c=w[-1]
    if c.isdigit():return 2 if c in'178' else 1 if c in'036' else 0
    if re.fullmatch('[A-Z]+',w):return 2 if c in'LR' else 1 if c in'MN' else 0
    w=w.lower()
    if w.endswith('l') or w.endswith('le') and len(w)>4:return 2
    if re.search(r'(in|on|an|en|un|m|n|c|ng|ine|one|ene|ane|yne|ein|ic|k)$',w):return 1
    return 0
def jo(t):
    if not isinstance(t,str) or t.startswith('§') or t.startswith('@'):return t
    def f(m):
        w,x=m[1],m[2];b=bat(w)
        P={'은':'은는','는':'은는','이':'이가','가':'이가','을':'을를','를':'을를','과':'과와','와':'과와'}
        if x in P:return w+P[x][0 if b else 1]
        if x in('로','으로'):return w+('으로' if b==1 else '로')
        if x in('이라','라'):return w+('이라' if b else '라')
        return w+('이에요' if b else '예요')
    return re.sub(r"([A-Za-z][A-Za-z\-]*|\d)(은|는|이|가|을|를|과|와|으로|로|이라|라|이에요|예요)(?=[\s.,!?]|$)",f,t)
for L in F.values():
    for o in L:
        o['ko']=jo(o['ko']);o['h']=jo(o['h']);o['e']=[jo(x) for x in o['e']]
        for z in o.get('o',[]):z[2]=jo(z[2])
# 겹침 확인, 쓰기
TY={'choice':0,'number':1,'draw':2,'tap':3,'rank':3}
p=A+'vbn.js';s=open(p).read();i=s.index('const VF=')+9;D,e=json.JSONDecoder().raw_decode(s[i:]);by={}
for k,L in F.items():
    seen=set();M=[]
    for o in L:
        key=(o['q'],str(o.get('m')),str(o.get('m2')))
        if key in seen:continue
        seen.add(key);M.append(o)
    for n,o in enumerate(M):o['id']=f'V{k}-{n}'
    F[k]=M;nme,u,us=META[k];D[k]=[nme,u,us,len(M),''.join(chr(65+(o['s']-1)*4+TY[o['t']]) for o in M)];by.setdefault(u,{})[k]=M
s=s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[i+e:];open(p,'w').write(s)
sys.path.insert(0,'/home/claude/haru-ochem.github.io/tools/v14')
for u,V in by.items():
    f=f'{A}vb/{u}.js'
    if u<47:
        b=open(f).read();a=b.index(']=')+2;old,e=json.JSONDecoder().raw_decode(b[a:]);old.update(V);open(f,'w').write(b[:a]+json.dumps(old,ensure_ascii=False,separators=(',',':'))+b[a+e:])
    else:open(f,'w').write(f'(window.VBD??={{}})[{u-1}]='+json.dumps(V,ensure_ascii=False,separators=(',',':'))+';\n')
print({k:len(v) for k,v in F.items()},sum(map(len,F.values())),'모두',sum(v[3] for v in D.values()))
json.dump(F,open('/home/claude/v22/vb22.json','w'),ensure_ascii=False)
