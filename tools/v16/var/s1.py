from vlib import *
R0=random.Random(7)
sy=lambda m,i:m.GetAtomWithIdx(i).GetSymbol()
SK='CCCO CC(C)CO CC(=O)C CCCC=O C=CCCC CC#CC CCC(C)C C1CCCCC1 CC1CCCC1 CC(C)(C)C CCOCC CC(C)=O CCC(=O)O CC(=O)OCC CCN(CC)CC CC=C(C)C C1CCC=CC1 CC(C)CC(C)C CCC#N CC(C)Br OCCO C1CC1 CC1=CC=CC=C1 C1=CC=CC=C1 O=C1CCCCC1 CC(O)CC C=CC=C CCCCCC CC(C)C(=O)O C#CCC CCC(=O)CC C1CCOC1 CC(=O)N CCSC C=C(C)C(=O)OC OC1CCCCC1 CC(C)(C)O C=CC=O CC1CCC(O)CC1 COC1=CC=CC=C1 NC1=CC=CC=C1 O=CC1=CC=CC=C1 CC(C)CCBr ClCCCl CC(Cl)CC CCC(CC)CC C1CCC2CCCCC2C1 CC(C)NC(C)C C#CC1CCCCC1 CC=CC(=O)C CCCCCCC CC(C)CCC CCC(C)CO CC(C)C(C)O CC(C)CC=O CCCC(C)=O CC(C)OC CCOC(C)C C1CCC1 CC1CC1 CC1(C)CCCCC1 CC(C)=CC CCC=CCC C#CCCC CC#CCC CC(C)C#C C=C(C)CC N#CCCC CC(C)C#N CCCN CCNCC CN(C)CC C1CCNCC1 C1CCNC1 NCCN CC(N)CC OCCCO CC(O)CO COCCO COC(C)=O CC(C)OC(C)=O COC(=O)CC O=CCC(C)C O=C1CCCC1 CC1CCCC1=O CCC(C)Cl CC(C)CCl BrCCBr FC(F)CC CC(Cl)Cl ClC1CCCCC1 CC1CCCCC1C CCC1CCCCC1 CC(C)C1CCCCC1 C1CC2CCC1C2 C1CCC2(CC1)CC2 CC1=CCCCC1 C=C1CCCCC1 C1=CCCC1 C=CCC=C CC=CC=C C=CCO C=CC(C)=O CC(=O)CC(C)=O OC(=O)CC(=O)O NC(C)C(=O)O CC(O)C(=O)O OCC(O)CO CC1=CC=C(C)C=C1 CCC1=CC=CC=C1 OC1=CC=CC=C1 OCC1=CC=CC=C1 CC(=O)C1=CC=CC=C1 OC(=O)C1=CC=CC=C1 N#CC1=CC=CC=C1 ClC1=CC=CC=C1 C=CC1=CC=CC=C1 C1=CC=NC=C1 CSSC CCS CC(=O)SC CC(=O)Cl CC(C)(C)OC C1CCOCC1 C1COCCO1 CC(=O)N(C)C CCNC(C)=O CCCCCCO CC(C)=CCC=C(C)C CC(C)CC(C)=O'.split()
# 1 원자가
f=F('val','원자의 결합 수',[(1,0),(1,1),(1,3)])
for a,n,k in(('C',4,'탄소'),('N',3,'질소'),('O',2,'산소'),('H',1,'수소'),('F',1,'fluorine'),('Cl',1,'chlorine'),('S',2,'황'),('Br',1,'bromine'),('P',3,'인'),('I',1,'iodine'),('B',3,'붕소')):
    v={'C':4,'N':5,'O':6,'H':1,'F':7,'Cl':7,'S':6,'Br':7,'P':5,'I':7,'B':3}[a]
    f.num(f'How many bonds does neutral {a} usually form?',f'전하가 없는 {k}는 보통 결합을 몇 개 만들까요?'.replace('소는','소는').replace('인는','인은').replace('황는','황은').replace('ine는','ine은'),n,'bonds',[f'{a}의 원자가 전자는 {v}개예요.',f'{"2개" if a=="H" else "8개"}가 되려면 {(2 if a=="H" else 8)-v if a!="B" else 3}개를 나눠 쓰면 돼요.' if a!='B' else '전자 3개를 하나씩 나눠 써서 결합이 3개예요. 8개를 다 채우지 못해요.',f'그래서 결합은 {n}개예요.'],lv=1)
f2=F('hcount','사슬에서 수소 수',[(1,3),(2,2),(3,1),(2,6)])
for s in SK:
    m=M(s);h=sum(a.GetTotalNumHs() for a in m.GetAtoms());cs=[(a.GetTotalNumHs()) for a in m.GetAtoms() if a.GetSymbol()=='C'];c=collections.Counter(cs)
    f2.num('How many hydrogens are in this molecule?','이 분자에는 수소가 모두 몇 개 있을까요?',h,'H',['탄소마다 4에서 그려진 결합 수를 빼면 숨은 H 수예요.',', '.join(f'H가 {k}개인 탄소 {v}개' for k,v in sorted(c.items(),reverse=True))+'예요.'+(''.join(f' {x.GetSymbol()}에 붙은 H {x.GetTotalNumHs()}개도 더해요.' for x in m.GetAtoms() if x.GetSymbol() not in'C' and x.GetTotalNumHs())),f'모두 더하면 {h}개예요.'],lv=2 if len(cs)<6 else 3,m=s,h='탄소마다 결합이 4개예요.')
f3=F('ccount','탄소 수 읽기',[(2,1),(2,0),(2,6)])
for s in SK:
    n=nC(s)
    f3.num('How many carbons are in this skeletal structure?','이 뼈대 구조에는 탄소가 몇 개 있을까요?',n,'C',['선이 꺾이는 곳과 끝나는 곳이 모두 탄소예요.','글자가 적힌 자리는 탄소가 아니니 빼요.' if any(a.GetSymbol()!='C' for a in M(s).GetAtoms()) else '이 분자에는 다른 원자가 없어요.',f'세어 보면 {n}개예요.'],lv=1,m=s)
f4=F('form','분자식으로 바꾸기',[(2,6),(3,5),(3,7),(3,0)])
def fst(C,H,r):return f'C{C if C>1 else ""}H{H}'+r
for s in SK:
    m=M(s);C=nC(s);H=sum(a.GetTotalNumHs() for a in m.GetAtoms());r=form(s);t=re.sub(r'^C\d*H\d*','',r)
    if C>9:continue
    f4.ch('What is the molecular formula?','분자식은 무엇일까요?',[(r,),(fst(C,H+2,t),None,'H가 둘 많아요. 고리나 다중결합 하나마다 H가 둘 줄어요.' if D.CalcNumRings(m) or '=' in s or '#' in s else 'H가 둘 많아요. 탄소마다 4에서 결합 수를 빼 보세요.'),(fst(C-1,H,t) if C>1 else None,None,'탄소가 하나 모자라요. 선의 끝도 탄소예요.'),(fst(C,H-2,t),None,'H가 둘 적어요. CH3와 CH2를 다시 세어 보세요.')],[f'꼭짓점과 끝을 세면 탄소는 {C}개예요.',f'탄소마다 숨은 H를 세어 더하면 H는 {H}개예요.',f'나머지 원자를 붙이면 {r}예요.'],lv=2,m=s)
# 2-5 CH3,CH2,CH,C
f=F('chx','CH3, CH2, CH, C 가려내기',[(2,5),(2,2),(35,3)])
NMX=['C','CH','CH2','CH3']
for s in SK:
    m=M(s);c=collections.Counter(a.GetTotalNumHs() for a in m.GetAtoms() if a.GetSymbol()=='C')
    for k in(3,2,1,0):
        n=c.get(k,0)
        if not n:continue
        if f.r.random()<.55:f.num(f'How many {NMX[k]} carbons (bearing {"no" if k==0 else k} H) are there?',f'H가 {"하나도 없는" if k==0 else f"{k}개 붙은"} 탄소는 몇 개일까요?',n,'C',[f'탄소에 그려진 결합이 {4-k}개면 숨은 H는 {k}개예요. 이중결합은 둘로 세요.',f'그런 탄소는 {n}개예요.'],lv=2,m=s,key=[s,k])
        elif len(c)>1:
            w=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and a.GetTotalNumHs()==k]
            f.tap(f'Tap one {NMX[k]} carbon.',f'H가 {"하나도 없는" if k==0 else f"{k}개 붙은"} 탄소를 하나 누르세요.',s,w,{**{str(a.GetIdx()):(f'여기는 {NMX[a.GetTotalNumHs()]}예요. 결합 {4-a.GetTotalNumHs()}개가 그려져 있어요.' if a.GetSymbol()=='C' else f'여기는 {a.GetSymbol()}예요. 탄소가 아니에요.') for a in m.GetAtoms() if a.GetIdx() not in w},'*':'탄소마다 그려진 결합을 세어 보세요.'},[f'그려진 결합이 {4-k}개인 탄소를 찾으면 돼요. 이중결합은 둘로 세요.',f'4 − {4-k} = {k}이니 H가 {k}개예요.'],lv=2)
# 전자
LP=[('O','H2O','물',2,'O'),('N','NH3','ammonia',1,'NH3'),('O=C=O','CO2','이산화 탄소',4,''),('CO','CH3OH','methanol',2,''),('C=O','CH2O','formaldehyde',2,''),('CN','CH3NH2','methylamine',1,''),('CCl','CH3Cl','chloromethane',3,''),('CC(=O)O','CH3COOH','acetic acid',4,''),('CC(N)=O','CH3CONH2','acetamide',3,''),('COC','CH3OCH3','dimethyl ether',2,''),('CF','CH3F','fluoromethane',3,''),('CC#N','CH3CN','acetonitrile',1,''),('ClCCl','CH2Cl2','dichloromethane',6,''),('CC(C)=O','(CH3)2CO','acetone',2,''),('NCCO','','2-aminoethanol',3,''),('CSC','(CH3)2S','dimethyl sulfide',2,''),('COC(C)=O','','methyl acetate',4,''),('CC(Br)C','','2-bromopropane',3,''),('N#CCC=O','','',3,''),('CCOCCO','','',4,''),('CN(C)C=O','','DMF',3,''),('CS(C)=O','','DMSO',3,''),('OCC(O)CO','','glycerol',6,''),('C1COCCN1','','morpholine',3,''),('CC(=O)CC(C)=O','','',4,''),('FC(F)(F)CO','','',11,''),('NC(N)=O','','urea',4,''),('COC1=CC=CC=C1','','anisole',2,''),('CC=O','','',0,''),('CC(C)O','','',0,''),('COCCO','','',0,''),('NCCN','','',0,''),('CC(N)C(=O)O','','',0,''),('OCC=O','','',0,''),('BrCCBr','','',0,''),('CCOC=O','','',0,''),('CN','','',0,''),('CC(O)C(=O)O','','',0,''),('FCCF','','',0,''),('N#CCO','','',0,''),('CC(=O)N(C)C','','',0,''),('C1CCOC1','','',0,''),('C1CCNCC1','','',0,''),('OC1=CC=CC=C1','','',0,''),('NC1=CC=CC=C1','','',0,''),('O=CC=O','','',0,''),('OC(=O)C(=O)O','','',0,''),('CSCCO','','',0,''),('SCCS','','',0,''),('ClCC(=O)O','','',0,''),('CC(C)=NC','','',0,''),('C1=CC=NC=C1','','',0,''),('COC(=O)OC','','',0,''),('NCC(=O)O','','',0,''),('CC(Cl)C(C)=O','','',0,''),('CCOCCOCC','','',0,'')]
f=F('lone','비공유 전자쌍 세기',[(1,2),(1,7),(1,8)]);LPN={'O':2,'N':1,'S':2,'F':3,'Cl':3,'Br':3,'I':3}
for s,_,nm,n,_2 in LP:
    m=M(s);c=collections.Counter(a.GetSymbol() for a in m.GetAtoms() if a.GetSymbol()!='C');t=sum(LPN[k]*v for k,v in c.items());
    if s=='CS(C)=O':t=3
    f.num('How many lone pairs are in this molecule?','이 분자에는 비공유 전자쌍이 모두 몇 개 있을까요?',t,'pairs',['전하가 없으면 '+', '.join(f'{k}는 {LPN[k] if not(s=="CS(C)=O" and k=="S") else 1}쌍'.replace('Cl는','Cl은').replace('Br는','Br은') for k in c)+'이에요. 탄소와 수소에는 없어요.','+'.join(f'{LPN[k] if not(s=="CS(C)=O" and k=="S") else 1}×{v}' for k,v in c.items())+f' = {t}쌍이에요.'],lv=2 if len(m.GetAtoms())<6 else 3,m=s,h='O는 2쌍, N은 1쌍, halogen은 3쌍이에요.')
    ve=sum({'C':4,'N':5,'O':6,'S':6,'F':7,'Cl':7,'Br':7,'H':1}[a.GetSymbol()]+a.GetTotalNumHs() for a in m.GetAtoms())
    f.num('How many valence electrons are in this molecule?','이 분자의 원자가 전자는 모두 몇 개일까요?',ve,'e⁻',['원자마다 원자가 전자 수를 더해요. H 1, C 4, N 5, O와 S 6, halogen 7이에요.',f'{form(s)}의 원자를 모두 더하면 {ve}개예요.'],lv=3,m=s,key=[s,'ve'])
f=F('config','전자 배치',[(1,5),(1,4)])
EL=[('H',1,'1s1'),('He',2,'1s2'),('Li',3,'1s2 2s1'),('Be',4,'1s2 2s2'),('B',5,'1s2 2s2 2p1'),('C',6,'1s2 2s2 2p2'),('N',7,'1s2 2s2 2p3'),('O',8,'1s2 2s2 2p4'),('F',9,'1s2 2s2 2p5'),('Ne',10,'1s2 2s2 2p6'),('Na',11,'1s2 2s2 2p6 3s1'),('Mg',12,'1s2 2s2 2p6 3s2'),('P',15,'1s2 2s2 2p6 3s2 3p3'),('S',16,'1s2 2s2 2p6 3s2 3p4'),('Cl',17,'1s2 2s2 2p6 3s2 3p5')]
sup=lambda t:re.sub(r'([spd])(\d)',lambda x:x[1]+'⁰¹²³⁴⁵⁶'[int(x[2])],t)
UN={'H':1,'He':0,'Li':1,'Be':0,'B':1,'C':2,'N':3,'O':2,'F':1,'Ne':0,'Na':1,'Mg':0,'P':3,'S':2,'Cl':1}
VE={'H':1,'He':2,'Li':1,'Be':2,'B':3,'C':4,'N':5,'O':6,'F':7,'Ne':8,'Na':1,'Mg':2,'P':5,'S':6,'Cl':7}
for a,z,c in EL:
    near=[e for e in EL if e[0]!=a and abs(e[1]-z)<=3];f.r.shuffle(near)
    if z>2:f.ch(f'What is the electron configuration of {a} (Z = {z})?',f'{a}(전자 {z}개)의 전자 배치는 무엇일까요?',[(sup(c),)]+[(sup(e[2]),None,f'전자를 더하면 {e[1]}개라 {e[0]}예요.') for e in near[:3]],['1s, 2s, 2p, 3s, 3p 차례로 채워요. s에는 2개, p에는 6개까지 들어가요.',f'위 숫자를 다 더하면 {z}이 돼야 해요.'],lv=2)
    if z>2:f.num(f'How many unpaired electrons does a {a} atom have?',f'{a} 원자에는 짝 없는 전자가 몇 개 있을까요?',UN[a],'e⁻',[f'배치는 {sup(c)}예요.','p 칸 셋에는 하나씩 먼저 들어가고, 그다음에 짝을 지어요(Hund 규칙).' if 'p' in c else 's 칸은 하나예요.',f'짝 없는 전자는 {UN[a]}개예요.'],lv=3)
    if z>2 and a!='Ne':f.num(f'How many valence electrons does {a} have?',f'{a}의 원자가 전자는 몇 개일까요?',VE[a],'e⁻',[f'배치는 {sup(c)}예요.',f'가장 바깥 껍질의 전자만 세면 {VE[a]}개예요.'],lv=1)
for a,z,n in(('C',6,12),('C',6,13),('C',6,14),('N',7,15),('O',8,18),('H',1,2),('Cl',17,35),('Cl',17,37),('Br',35,79),('F',9,19),('P',15,31)):
    f.num(f'How many neutrons are in {n}{a}?'.replace(f'{n}{a}',''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(x)] for x in str(n))+a),f'질량수가 {n}인 {a} 원자에는 중성자가 몇 개 있을까요?',n-z,'neutrons',[f'{a}의 양성자는 언제나 {z}개예요.',f'중성자 = 질량수 − 양성자 = {n} − {z} = {n-z}개예요.'],lv=2)
f=F('ionic','이온 결합과 공유 결합',[(1,6),(29,1)])
for a,k in(('NaCl',0),('KBr',0),('CH4',1),('H2O',1),('LiF',0),('CO2',1),('NH3',1),('CaCl2',0),('Cl2',1),('NaOCH3',2),('CH3Cl',1),('MgO',0),('CH3CO2Na',2),('HCl',1),('NH4Cl',2),('KOH',2)):
    A=[('Ionic only','이온 결합만'),('Covalent only','공유 결합만'),('Both ionic and covalent','둘 다')]
    W=['금속 원자와 비금속 원자 사이에서 전자가 통째로 넘어갈 때예요.','비금속끼리 전자를 나눠 쓸 때예요.','다원자 이온이 다른 이온과 만날 때예요.']
    f.ch(f'What kind of bonding does {a} have?',f'{a}에는 어떤 결합이 있을까요?',[A[k]]+[(*A[i],W[i]) for i in range(3) if i!=k],['금속과 비금속이 만나면 이온 결합, 비금속끼리면 공유 결합이에요.',['금속 이온과 비금속 이온이 전하로 끌려요.','비금속 원자끼리 전자를 나눠 써요.','묶음 이온 안은 공유 결합, 이온끼리는 이온 결합이에요.'][k]],lv=2)
# 3 이성질체
f=F('isorel','두 그림의 관계: 같은 것, 이성질체, 다른 것',[(3,2),(3,4),(3,6)])
IG=[['CCCCC','CCC(C)C','CC(C)(C)C'],['CCCO','CC(C)O','COCC'],['CCC=O','CC(C)=O','C=CCO','C1COC1' if 0 else 'CC1CO1'],['CCCCCl','CCC(C)Cl','CC(C)CCl','CC(C)(C)Cl'],['CC(=O)OC','CCC(=O)O','CCOC=O','OCC(C)=O'],['CCCN','CC(C)N','CCNC','CN(C)C'],['C=CCC','CC(C)=C','C1CCC1','CC1CC1','CC=CC' if 0 else 'C1CCC1'],['CCCCCC','CCCC(C)C','CCC(C)CC','CC(C)C(C)C','CCC(C)(C)C'],['C#CCC','CC#CC','C=CC=C','C1=CCC1'],['CCCCO','CCC(C)O','CC(C)CO','CCOCC','CC(C)(C)O']]
for g in IG:
    g=list(dict.fromkeys(can(x) for x in g))
    for a,b in itertools.combinations(g,2):
        f.ch('How are these two molecules related?','두 분자는 어떤 사이일까요?',[('Constitutional isomers','구조 이성질체'),('The same compound','같은 분자','이어진 차례가 달라요.'),('Not isomers (different formulas)','이성질체가 아님 (분자식이 다름)',f'둘 다 {form(a)}예요.')],[f'분자식부터 세요. 둘 다 {form(a)}예요.','원자가 이어진 차례가 다르면 구조 이성질체예요.'],lv=3,pair=[kek(a),kek(b)],h='분자식을 먼저 세세요.')
    for a in g[:2]:
        o=[x for h in IG for x in h if form(x)!=form(a) and abs(nC(x)-nC(a))<=1];b=f.r.choice(o)
        f.ch('How are these two molecules related?','두 분자는 어떤 사이일까요?',[('Not isomers (different formulas)','이성질체가 아님 (분자식이 다름)'),('Constitutional isomers','구조 이성질체',f'분자식이 {form(a)}와 {form(b)}로 달라요.'),('The same compound','같은 분자','분자식부터 달라요.')],[f'왼쪽은 {form(a)}, 오른쪽은 {form(b)}예요.','분자식이 다르면 이성질체가 아니에요.'],lv=2,pair=[kek(a),kek(b)],h='분자식을 먼저 세세요.')
f=F('isocnt','이성질체 수 세기',[(3,3),(3,6)])
for n,k,l in(('C4H10',2,'곧은 사슬과 가지 하나'),('C5H12',3,'pentane, 2-methylbutane, 2,2-dimethylpropane'),('C6H14',5,'곧은 것 1, methyl 하나 2, methyl 둘 2'),('C3H7Cl',2,'1번과 2번 자리'),('C4H9Cl',4,'곧은 사슬에서 2, 가지 사슬에서 2'),('C3H8O',3,'alcohol 2, ether 1'),('C2H6O',2,'alcohol 1, ether 1'),('C4H9OH (alcohols only)',4,'곧은 사슬에서 2, 가지 사슬에서 2'),('C3H6Cl2',4,'1,1 1,2 1,3 2,2'),('C7H16',9,'가지를 하나씩 줄여 가며 세면 9'),('C2H4Cl2',2,'1,1과 1,2'),('C4H8 (constitutional isomers, rings included)',5,'alkene 3, 고리 2'),('C5H11Cl' if 0 else 'C3H9N',4,'1차 amine 2, 2차 1, 3차 1')):
    f.num(f'How many constitutional isomers have the formula {n}?',f'분자식이 {n.split(" (")[0]}인 구조 이성질체는 '+('alcohol만 세면 ' if 'alcohols' in n else '고리까지 세면 ' if 'rings' in n else '')+'모두 몇 개일까요?',k,'isomers',['가장 긴 사슬부터 그리고, 탄소를 하나씩 줄여 가지로 옮기세요.',f'{l}. 모두 {k}개예요.','뒤집거나 돌려서 같아지는 것은 하나로 세요.'],lv=4)
f=F('ihd','불포화도',[(3,7),(20,0),(34,5)])
def ihd(C,H,N=0,X=0):return (2*C+2+N-H-X)//2
for s in SK+['OC(=O)C1=CC=CC=C1','C1=CC2=CC=CC=C2C=C1','CC(=O)C1=CC=CC=C1','C1CCC2(CC1)CCCC2','CN1C=NC2=C1C(=O)N(C)C(=O)N2C','CC(C)=CCCC(C)=CCO']:
    m=M(s);r=D.CalcNumRings(m);c=collections.Counter(a.GetSymbol() for a in m.GetAtoms());H=sum(a.GetTotalNumHs() for a in m.GetAtoms());X=sum(c[x] for x in('F','Cl','Br'));v=ihd(c['C'],H,c['N'],X);pi=v-r
    f.num('What is the degree of unsaturation?','이 분자의 불포화도(IHD)는 얼마일까요?',v,'',[f'고리 {r}개와 π 결합 {pi}개를 세요. 삼중결합은 π가 둘이에요.' if v else '고리도 π 결합도 없어요.',f'{r} + {pi} = {v}이에요.' if v else '그래서 0이에요.'],lv=2,m=s)
for C,H,N,O,X in((4,8,0,0,0),(6,6,0,0,0),(5,10,0,1,0),(7,8,0,0,0),(4,6,0,0,0),(8,8,0,1,0),(6,12,0,0,0),(5,8,0,0,0),(3,5,1,0,0),(5,5,1,0,0),(6,5,0,0,1),(4,9,0,0,1),(9,10,0,2,0),(7,5,1,0,0),(6,10,0,1,0),(10,8,0,0,0),(8,9,1,1,0),(5,9,0,0,1),(3,6,0,2,0),(6,7,1,0,0),(9,8,0,4,0),(8,10,4,2,0),(4,8,0,2,0),(7,6,0,2,0)):
    v=ihd(C,H,N,X);fm=f'C{C}H{H}'+('Br' if X else '')+(f'N{N if N>1 else ""}' if N else '')+(f'O{O if O>1 else ""}' if O else '')
    f.num(f'What is the degree of unsaturation of {fm}?',f'{fm}의 불포화도는 얼마일까요?',v,'',[f'H가 가장 많을 때는 2×{C}+2 = {2*C+2}개예요.'+(f' N 하나마다 1을 더해 {2*C+2+N}개예요.' if N else ''),'halogen은 H처럼 세고, ' if X else 'O는 세지 않아요.' if O else f'실제 H는 {H}개예요.',f'({2*C+2+N} − {H+X}) ÷ 2 = {v}이에요.'],lv=2)
    f.L[-1]['e'][1]=f.L[-1]['e'][1].replace('halogen은 H처럼 세고, ','halogen은 H처럼 세요.');f.L[-1]['k']=' '.join(f.L[-1]['e'])
# 4 σ π
f=F('sigpi','σ와 π 세기',[(4,0),(4,1),(4,5)])
for s in ['C=C','C#C','CC=C','CC#N','C=CC=C','CC(=O)C','C1=CC=CC=C1','C=C=C','CC#CC','C=CC#N','CC(=O)O','C1CCC=CC1','C=CC=O','CC(C)=C','C#CC=C','O=C=O','CC=NC','C1CC1','CCO','CC1=CC=CC=C1','C=CC(=O)C','N#CC#N','C#CC#C','CC(=O)OC','CC(N)=O','CC(C)=O','C=CC=CC','CCC#CC','C=CCO','C#CCO','N#CC=C','O=CC=O','CC(=O)C(C)=O','C=CC=CC=C','C1=CCCC1','C1CCCCC1','CC(=O)Cl','CNC=O','OC1=CC=CC=C1','C=C(C)C=O','CC(C)C#N','C#CC(C)=O','C=CCC=C','C1=CC=CC1','CC=NO','COC=O','CCN','C=CC(=O)OC','CC#CC=O']:
    m=Chem.AddHs(M(s));Chem.Kekulize(m,clearAromaticFlags=True);sg=m.GetNumBonds();pi=int(sum(b.GetBondTypeAsDouble()-1 for b in m.GetBonds()))
    f.num('How many σ bonds are in this molecule? Count C–H bonds too.','σ 결합은 모두 몇 개일까요? C–H도 세세요.',sg,'σ bonds',['단일결합은 σ 1개, 이중결합은 σ 1개와 π 1개, 삼중결합은 σ 1개와 π 2개예요.','이어진 원자 쌍마다 σ는 하나씩이에요. 숨은 H와의 결합도 세요.',f'그래서 σ는 {sg}개예요.'],lv=3,m=s,key=[s,'s'])
    f.num('How many π bonds are in this molecule?','π 결합은 모두 몇 개일까요?',pi,'π bonds',['이중결합마다 π가 1개, 삼중결합마다 2개예요.',f'더하면 {pi}개예요.' if pi else '모두 단일결합이라 π가 없어요.'],lv=2,m=s,key=[s,'p'])
f=F('bondlen','결합 길이와 세기',[(4,2),(4,6),(5,2)])
BL=[('C–C','ethane',154,377),('C=C','ethylene',134,728),('C≡C','acetylene',120,965),('C–H (sp3)','ethane',109,421),('C–H (sp2)','ethylene',109,464),('C–H (sp)','acetylene',106,558),('C–O','methanol',143,377),('C=O','formaldehyde',121,749),('C–N','methylamine',147,356),('C≡N','HCN',116,937)]
for g in(('C–C','C=C','C≡C'),('C–O','C=O'),('C–N','C≡N'),('C–H (sp3)','C–H (sp)'),('C–C','C–H (sp3)'),('C=C','C=O'),('C≡C','C≡N')):
    L=[b for b in BL if b[0] in g]
    for w,i,u,k in(('shortest',2,'pm','짧은'),('strongest',3,'kJ/mol','센')):
        a=(min if i==2 else max)(L,key=lambda b:b[i])
        f.ch(f'Which bond is the {w}?',f'가장 {k} 결합은 무엇일까요?',[(a[0],)]+[(b[0],None,f'{b[1]}의 {b[0]}는 {b[i]} {u}예요.') for b in L if b!=a],[', '.join(f'{b[0]} {b[i]} {u}' for b in L)+'이에요.','같은 원자끼리면 많이 잡을수록 짧고 세요.' if len(L)==3 else 'H는 작아서 바짝 붙어요.' if 'H' in g[-1] and 'H' not in g[0] else 's 성격이 클수록 전자가 핵에 가까워 짧고 세요.' if 'H' in g[0] else 'O와 N은 C보다 작고 전자를 세게 당겨요.'],lv=2 if len(L)>2 else 3,key=[g,w]) if len(L)>2 else f.yn(f'Which bond is the {w}?'.replace('the shortest','shorter').replace('the strongest','stronger'),f'더 {k} 결합은 무엇일까요?',[(a[0],)]+[(b[0],None,f'{b[1]}의 {b[0]}는 {b[i]} {u}예요.') for b in L if b!=a],[', '.join(f'{b[0]} {b[i]} {u}' for b in L)+'이에요.','같은 원자끼리면 많이 잡을수록 짧고 세요.' if 'H' not in g[0]+g[-1] and g[0][0]==g[-1][0] and g[0][-1]==g[-1][-1] else 'H는 작아서 바짝 붙어요.' if 'H' in g[-1] and 'H' not in g[0] else 's 성격이 클수록 전자가 핵에 가까워 짧고 세요.' if 'H' in g[0] else 'O와 N은 C보다 작고 전자를 세게 당겨요.'],lv=2,key=[g,w])
f.rank('Rank these C–C bonds from shortest to longest.','짧은 결합부터 순서대로 누르세요.',['C≡C','C=C','C–C (benzene)','C–C (ethane)'],['가장 짧아요','가장 길어요'],['많이 잡을수록 짧아요. 120, 134, 139, 154 pm이에요.','benzene의 결합은 단일과 이중의 중간이에요.'],lv=3)
f=F('cistr','cis와 trans가 있는지',[(4,7),(4,3),(20,1)])
CT=[('CC=CC',1),('CC=C',0),('CC(C)=CC',0),('CCC=CC',1),('C=CCC',0),('CCC=CCC',1),('CC(C)=C(C)C',0),('CC=C(C)CC',1),('C=C(C)CC',0),('ClC=CCl',1),('ClC(Cl)=CC',0),('CC(Br)=CC',1),('C1CCC=CC1',0),('CC=CC1=CC=CC=C1',1),('C=CC1=CC=CC=C1',0),('CCC(CC)=CC',0),('CC(Cl)=C(C)Br',1),('CC=CC=C',1),('OC(=O)C=CC(=O)O',1),('CC(C)C=CC',1),('CCCC=CC',1),('CC(C)=CC=C',0),('C=C=C' if 0 else 'CCC(C)=CC',1),('CCC(C)=C(C)C',0),('BrC=CBr',1),('C=C(Br)Br',0),('CC(F)=CCl',1),('C1=CCCC1',0),('CC=C1CCCCC1',0),('CC=CC#N',1),('C=CC#N',0),('CC(C(=O)O)=CC',1),('CC=CCO',1),('C=C(C)C(=O)OC',0),('OCC(C)=CC',1),('CC(C)=CCO',0)]
for s,y in CT:
    f.yn('Can this alkene exist as cis/trans (E/Z) isomers?','이 alkene에는 cis와 trans(E와 Z)가 따로 있을까요?',[('Yes','네, 두 가지가 따로 있어요') if y else ('No','아니요, 한 가지뿐이에요'),('No','아니요, 한 가지뿐이에요','두 탄소 모두 서로 다른 둘을 달고 있어요.') if y else ('Yes','네, 두 가지가 따로 있어요','육각 고리 안에서는 cis만 가능해요.' if '1' in s and 'C1CCC=' in s else '한 탄소에 똑같은 것이 둘 달려 있어요.')],['C=C의 두 탄소를 따로 보세요.','탄소마다 달린 둘이 서로 달라야 cis와 trans가 갈려요.','작은 고리 안의 C=C는 cis로만 있어요.' if 'C1CCC=' in s else '둘 다 다르니 두 가지가 있어요.' if y else '한쪽에 같은 것이 둘이라 뒤집어도 같아요.'],lv=2,m=s)
# 5 혼성
hy=lambda a:{Chem.HybridizationType.SP:'sp',Chem.HybridizationType.SP2:'sp2',Chem.HybridizationType.SP3:'sp3'}.get(a.GetHybridization())
f=F('hyb','혼성 찾기',[(5,1),(5,3),(5,5),(5,2),(5,0),(5,6)])
HS=['CC=C','CC#C','CC(=O)C','C=C=C','CC#N','CC(=O)O','C=CC#C','C=CC=O','CC(C)=C','C1=CC=CC=C1','CC1=CC=CC=C1','C=CCO','C#CCO','CC=CC#N','O=C1CCCCC1','C=C=O','CC(=O)CC#C','C1CCC=CC1','OC1=CC=CC=C1','CC(=O)OCC','C=CC(=O)OC','N#CCC=C','CC=NC','C=C(Cl)CC','CC=CC','C#CC#C','CC(C)C#C','CC(C)=CC=C','O=C1C=CCCC1','C=CC=CC=O','CC(=O)CC=C','C=CC(=O)N','CC(C)=NC','OCC#CC','CC(=O)C1=CC=CC=C1','N#CC1=CC=CC=C1','C#CC1=CC=CC=C1','C=CC1=CC=CC=C1','C1=CCC=CC1','CC=C=C','CCC(=O)OC','CC(C)C=O','C=C(C)C#N','O=C1CCC=C1']
AN={'sp3':'109.5°','sp2':'120°','sp':'180°'}
for s in HS:
    m=M(s);c=collections.Counter(hy(a) for a in m.GetAtoms() if a.GetSymbol()=='C')
    for k,n in c.items():f.num(f'How many {k} carbons are there?',f'{k} 탄소는 몇 개일까요?',n,'C',['이중결합이 하나면 sp2, 삼중결합이 있거나 이중결합이 둘이면 sp, 모두 단일결합이면 sp3예요.',f'세어 보면 {k} 탄소는 {n}개예요.'],lv=2,m=s,key=[s,k],h='탄소마다 몇 군데와 이어졌는지 세세요.')
    if len(c)>1:
        k=f.r.choice(list(c));w=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and hy(a)==k]
        f.tap(f'Tap one {k} carbon.',f'{k} 탄소를 하나 누르세요.',s,w,{**{str(a.GetIdx()):f'이 탄소는 {hy(a)}예요. 이어진 원자가 {a.GetTotalDegree()}개예요.' if a.GetSymbol()=='C' else f'여기는 {a.GetSymbol()}예요.' for a in m.GetAtoms() if a.GetIdx() not in w},'*':'이어진 원자 수를 세어 보세요.'},[f'{k} 탄소는 이어진 원자가 {dict(sp3=4,sp2=3,sp=2)[k]}개예요. H도 세요.','그런 탄소를 누르면 돼요.'],lv=2)
        f.ch(f'What is the ideal bond angle around the {k} carbon in this molecule?',f'이 분자에서 {k} 탄소 둘레의 각도는 얼마에 가까울까요?',[(AN[k],)]+[(v,None,f'{q} 탄소의 각도예요.') for q,v in AN.items() if q!=k]+[('90°',None,'섞지 않은 p orbital끼리의 각도예요.')],[f'{k}는 전자 묶음이 {dict(sp3=4,sp2=3,sp=2)[k]}개예요.',f'서로 가장 멀어지면 {AN[k]}예요.'],lv=2,m=s)
for s,i,k,why in(('CN',1,'sp3','결합 셋과 비공유 전자쌍 하나예요.'),('CC(=O)C',2,'sp2','결합 한 곳과 비공유 전자쌍 둘이에요.'),('CC#N',2,'sp','결합 한 곳과 비공유 전자쌍 하나예요.'),('CO',1,'sp3','결합 둘과 비공유 전자쌍 둘이에요.'),('CC(N)=O',2,'sp2','N의 전자쌍이 C=O로 퍼져서 평평해요.'),('C1=CC=NC=C1',3,'sp2','고리 안의 두 결합과 전자쌍 하나예요.'),('C1=CNC=C1',2,'sp2','N의 전자쌍이 고리의 π로 들어가 평평해요.'),('C[CH2+]' if 0 else 'C[C+](C)C',1,'sp2','묶음이 셋뿐이에요. 빈 p orbital이 남아요.'),('COC',1,'sp3','결합 둘과 비공유 전자쌍 둘이에요.'),('NC1=CC=CC=C1',0,'sp2','N의 전자쌍이 benzene 고리로 퍼져 거의 평평해요.'),('CC(=O)OC',3,'sp2','이 O의 전자쌍 하나가 C=O로 퍼져요.'),('CN=C',1,'sp2','묶음이 셋이에요.')):
    m=M(s);a=m.GetAtomWithIdx(i);n=a.GetSymbol()+('⁺' if a.GetFormalCharge()>0 else '')
    f.ch(f'What is the hybridization of the {"nitrogen" if n=="N" else "oxygen" if n=="O" else "positively charged carbon"}'+(' in the C=O group?' if s=='CC(=O)C' else ' of the OCH3 group?' if s=='CC(=O)OC' else '?'),f'{"C=O의 " if s=="CC(=O)C" else "OCH3의 " if s=="CC(=O)OC" else ""}{n} 원자의 혼성은 무엇일까요?',[(k,)]+[(q,None,f'묶음이 {dict(sp3=4,sp2=3,sp=2)[q]}개일 때예요.') for q in AN if q!=k],['이어진 곳의 수와 비공유 전자쌍 수를 더해요. 공명으로 퍼진 전자쌍은 빼요.',why,f'그래서 {k}예요.'],lv=4,m=s)
# 6 형식전하
FC=[('C[NH3+]',1,1),('C[O-]',1,-1),('C[OH2+]',1,1),('[CH3-]',0,-1),('C[CH2+]',1,1),('C[N+](C)(C)C',1,1),('[NH4+]',0,1),('[OH-]',0,-1),('CC([O-])=O',2,-1),('C[NH-]',1,-1),('C[N+](=O)[O-]',1,1),('C[N+](=O)[O-]',3,-1),('CC#[N+]C' if 0 else 'CC#[O+]',2,1),('CC(C)=[OH+]',3,1),('C[S-]',1,-1),('[H+]' if 0 else 'CC#[C-]',2,-1),('CN=[N+]=[N-]',2,1),('CN=[N+]=[N-]',3,-1),('F[B-](F)(F)F',1,-1),('C[C+](C)C',1,1),('CC(C)=O',3,0),('CN(C)C',1,0),('C[S+](C)C',1,1),('C=[NH2+]',1,1),('Cl[Al-](Cl)(Cl)Cl',1,-1),('CC(=O)[CH2-]',3,-1),('[O-]C1=CC=CC=C1',0,-1),('[CH3]',0,0),('C1=CC=[NH+]C=C1' if 0 else 'C1=CC=[NH+]C=C1',3,1),('CS(C)=O',3,0)]
f=F('fc','형식전하 계산',[(6,1),(6,0),(6,5),(6,6),(6,2),(6,3)])
def lps(a):
    v={'C':4,'N':5,'O':6,'S':6,'B':3,'Al':3}[a.GetSymbol()];b=int(sum(x.GetBondTypeAsDouble() for x in a.GetBonds()))+a.GetTotalNumHs() if not a.GetIsAromatic() else int(a.GetTotalValence());return v,b,v-b-a.GetFormalCharge()
sg=lambda x:f'+{x}' if x>0 else ('−1' if x==-1 else str(x))
for s,i,q in FC:
    m=M(s);Chem.Kekulize(m,clearAromaticFlags=True);a=m.GetAtomWithIdx(i);assert a.GetFormalCharge()==q,(s,i);v,b,n=lps(a);n2=n;n=n-a.GetNumRadicalElectrons();e=n+a.GetNumRadicalElectrons();nm=a.GetSymbol()
    nb=a.GetTotalDegree()
    f.ch(f'{nm} has {b} bonds and {e} nonbonding electrons. What is its formal charge?',f'{nm} 원자에 결합이 {b}개, 결합에 쓰지 않은 전자가 {e}개 있어요. 형식전하는 얼마일까요?',[(sg(q),)]+[(sg(x),None,w) for x,w in((-q if q else 1,'빼는 차례가 바뀌었어요. 원자가 전자에서 빼야 해요.'),(q+1 if q+1 not in(0,q,-q) or q!=0 and q+1==0 else q-1,'결합 수나 전자 수를 하나 잘못 셌어요.'),(0 if q else -1,'원자가 전자 수와 딱 맞을 때만 0이에요.' if q else '전자를 하나 많게 셌어요.')) if x!=q],[f'{nm}의 원자가 전자는 {v}개예요.','형식전하 = 원자가 전자 − 비공유 전자 − 결합 수예요.',f'{v} − {e} − {b} = {sg(q)}이에요.'],lv=2,h='결합은 전자 둘 중 하나만 내 것이에요.')
    if q and s.count('+')+s.count('-')==1:
        # 전하를 지운 그림을 보여 주는 대신 이온을 고르게 함
        f.tap('Tap the atom that carries the formal charge.','형식전하가 있는 원자를 누르세요.',s,[i],{'*':'이 원자는 원자가 전자와 딱 맞아요.'},[f'원자마다 원자가 전자 − 비공유 전자 − 결합 수를 해 보세요.',f'{nm}만 {v} − {e} − {b} = {sg(q)}이에요.'],lv=1) if 0 else None
V_={'C':4,'N':5,'O':6,'S':6,'B':3,'Cl':7,'Br':7,'P':5}
FB=[(a,b,e) for a,B,E in(('C',(2,3,4),(0,1,2)),('N',(1,2,3,4),(0,2,4,6)),('O',(1,2,3),(2,4,6)),('S',(1,2,3),(2,4,6)),('B',(3,4),(0,)),('Cl',(0,1,2),(4,6,8)),('Br',(0,1,2),(4,6,8)),('P',(3,4),(0,2))) for b in B for e in E if abs(V_[a]-e-b)<=1 and 2*b+e<=8]
for a,b,e in FB:
    v=V_[a];q=v-e-b;Q=sg(q)
    f.num(f'{a} has {b} bonds and {e} nonbonding electrons. Enter its formal charge.',f'{a}에 결합 {b}개, 비공유 전자 {e}개가 있어요. 형식전하를 적으세요.',q,'',[f'{a}의 원자가 전자는 {v}개예요.',f'{v} − {e} − {b} = {Q}이에요.'],lv=1)
    if e%2==0:f.num(f'{a} has {b} bonds and a formal charge of {Q}. How many lone pairs does it have?',f'결합이 {b}개이고 형식전하가 {Q}인 {a}에는 비공유 전자쌍이 몇 개 있을까요?',e//2,'pairs',[f'비공유 전자 = 원자가 전자 − 결합 수 − 형식전하예요.',f'{v} − {b} − ({Q}) = {e}개, 그러니 {e//2}쌍이에요.'],lv=3)
    if e%2==0 and b:f.num(f'{a} has {e//2} lone pair{"s" if e!=2 else ""} and a formal charge of {Q}. How many bonds does it make?',f'비공유 전자쌍이 {e//2}개이고 형식전하가 {Q}인 {a}는 결합이 몇 개일까요?',b,'bonds',['결합 수 = 원자가 전자 − 비공유 전자 − 형식전하예요.',f'{v} − {e} − ({Q}) = {b}개예요.'],lv=3)
# 이온 전체의 전하와 원자마다의 전하
for s,n in(('CC(=O)[O-]','acetate'),('C[N+](=O)[O-]','nitromethane'),('C[NH3+]','methylammonium'),('CN=[N+]=[N-]','methyl azide'),('[O-][N+](=O)[O-]','nitrate'),('[O-]C(=O)[O-]','carbonate'),('[N-]=[N+]=[N-]','azide'),('O=[N+]([O-])C1=CC=CC=C1','nitrobenzene'),('C[N+](C)(C)CC([O-])=O','betaine'),('[NH3+]CC([O-])=O','glycine'),('O=[O+][O-]','ozone'),('C[S+](C)[O-]','DMSO'),('[C-]#[O+]','carbon monoxide'),('C=[N+]=[N-]','diazomethane'),('F[B-](F)(F)F','tetrafluoroborate')):
    m=M(s);q=sum(a.GetFormalCharge() for a in m.GetAtoms());p=[a.GetIdx() for a in m.GetAtoms() if a.GetFormalCharge()]
    f.num(f'What is the overall charge of {n}?',f'{n}의 전체 전하는 얼마일까요?',q,'',['원자마다의 형식전하를 모두 더해요.',' + '.join(f'({sg(m.GetAtomWithIdx(i).GetFormalCharge())})' for i in p)+f' = {sg(q)}이에요.'],lv=2,m=s)
    f.num(f'How many atoms in {n} carry a nonzero formal charge?',f'{n}에서 형식전하가 0이 아닌 원자는 몇 개일까요?',len(p),'atoms',['원자마다 원자가 전자 − 비공유 전자 − 결합 수를 구해요.',f'0이 아닌 원자는 {len(p)}개예요.'],lv=2,m=s)
f=F('fcwhich','전하를 가진 묶음 알아보기',[(6,6),(6,2)])
CI=[('CC(=O)[O-]','carboxylate','−1','CC(=O)O','acid'),('C[NH3+]','ammonium','+1','CN','amine'),('C[O-]','alkoxide','−1','CO','alcohol'),('C[C+](C)C','carbocation','+1','CC(C)C','alkane'),('CC#[C-]','acetylide','−1','CC#C','alkyne'),('CC(C)=[OH+]','protonated ketone','+1','CC(C)=O','ketone'),('C[OH2+]','oxonium','+1','CO','alcohol'),('C[N+](C)(C)C','quaternary ammonium','+1','CN(C)C','amine'),('[O-]C1=CC=CC=C1','phenoxide','−1','OC1=CC=CC=C1','phenol'),('CC[S-]','thiolate','−1','CCS','thiol')]
for s,n,q,z,_ in CI:
    f.ch(f'Which structure is a {n} ion?'.replace('a alk','an alk').replace('a ace','an ace').replace('a oxo','an oxo').replace('a amm','an amm'),f'{n} 이온은 어느 것일까요?',[('§'+s,),('§'+z,None,'전하가 없는 짝이에요.')]+[('§'+t[0],None,f'이것은 {t[1]} 이온이에요.') for t in f.r.sample([t for t in CI if t[0]!=s],2)],[f'{n} 이온의 전하는 {q}이에요.','전하가 붙은 원자의 결합 수를 보면 알아볼 수 있어요.'],lv=3)
