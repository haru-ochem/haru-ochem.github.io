from s3 import *
# ───── 17 에너지 ─────
f=F('dG','ΔG, ΔH, ΔS 계산',[(17,5),(17,1),(17,4)])
for H,S in((-40,-100),(-80,+50),(+30,+150),(+25,-60),(-10,+20),(-120,-200),(+50,+100),(-55,-90),(+12,+80),(-20,-110),(-15,-45),(+40,+130),(-95,-300),(+60,+200),(-5,+30),(+18,-40),(-70,-240),(+22,+70),(-33,+12),(+8,-25),(-110,-350),(+75,+180)):
    g=round(H-298*S/1000,1);A=lambda x:('+' if x>0 else '')+num(x)
    f.num(f'ΔH° = {A(H)} kJ/mol, ΔS° = {A(S)} J/(mol·K). ΔG° at 298 K?',f'ΔH°가 {A(H)} kJ/mol, ΔS°가 {A(S)} J/(mol·K)예요. 298 K에서 ΔG°는 몇 kJ/mol일까요?',g,'kJ/mol',['ΔG° = ΔH° − TΔS°예요. ΔS는 1000으로 나눠 kJ로 바꿔요.',f'{A(H)} − 298 × ({A(S/1000)}) = {A(g)}이에요.','음수면 생성물 쪽으로 가요.' if g<0 else '양수라 반응물 쪽에 머물러요.'],lv=3,tol=.3)
    r='always' if H<0<S else 'never' if S<0<H else 'low' if H<0 else 'high'
    O={'always':('At every temperature','모든 온도에서'),'never':('At no temperature','어느 온도에서도 안 돼요'),'low':('Only at low temperature','낮은 온도에서만'),'high':('Only at high temperature','높은 온도에서만')}
    W={'always':'ΔH와 −TΔS가 둘 다 음수일 때예요.','never':'ΔH와 −TΔS가 둘 다 양수일 때예요.','low':'ΔH도 ΔS도 음수일 때예요.','high':'ΔH도 ΔS도 양수일 때예요.'}
    f.ch(f'ΔH° {A(H)} kJ/mol, ΔS° {A(S)} J/(mol·K). When is the reaction favorable (ΔG < 0)?',f'ΔH° {A(H)}, ΔS° {A(S)}예요. 언제 ΔG가 음수가 될까요?',[O[r]]+[(*O[k],W[k]) for k in O if k!=r],['ΔG = ΔH − TΔS예요. T가 커질수록 ΔS가 큰 힘을 가져요.',f'ΔH는 {"음수라 돕고" if H<0 else "양수라 막고"}, ΔS는 {"양수라 도와요" if S>0 else "음수라 막아요"}.'],lv=4)
for g in(-34.2,-22.8,-11.4,-5.7,5.7,11.4,17.1,-17.1):
    k=round(-g/5.7)
    f.ch(f'ΔG° = {num(g)} kJ/mol at 298 K. What is K? (ΔG° = −5.7 log K)',f'298 K에서 ΔG°가 {num(g)} kJ/mol이에요. K는 얼마일까요? ΔG° = −5.7 log K예요.',[(f'10^{k}'.replace('-','−'),)]+[(f'10^{x}'.replace('-','−'),None,y) for x,y in((-k,'부호가 바뀌었어요.'),(k+(1 if k>0 else -1),'나눗셈을 다시 해 보세요.'),(2*k,'5.7로 나누어야 해요.'))],[f'log K = −ΔG° ÷ 5.7 = {num(k)}이에요.',f'K = 10^{num(k)}예요. '+('1보다 크니 생성물이 많아요.' if k>0 else '1보다 작으니 반응물이 많아요.')],lv=3)
f=F('bde','결합 에너지로 ΔH 구하기',[(17,5),(25,1),(25,4),(25,5)])
B_={'CH3–H':439,'C2H5–H':421,'(CH3)2CH–H':410,'(CH3)3C–H':400,'Cl–Cl':242,'Br–Br':194,'H–Cl':431,'H–Br':366,'H–I':298,'I–I':152,'F–F':159,'H–F':570,'CH3–Cl':350,'CH3–Br':294,'CH3–I':239,'CH3–F':460,'C2H5–Cl':352,'C2H5–Br':293,'(CH3)2CH–Cl':355,'(CH3)2CH–Br':299,'(CH3)3C–Cl':352,'(CH3)3C–Br':293,'H–H':436}
for R in('CH3','C2H5','(CH3)2CH','(CH3)3C'):
    for X in('Cl','Br','I','F'):
        if f'{R}–{X}' not in B_:continue
        a,b,c,d=B_[f'{R}–H'],B_[f'{X}–{X}'],B_[f'{R}–{X}'],B_[f'H–{X}'];t=a+b-c-d
        f.num(f'ΔH for {R}–H + {X}2 → {R}–{X} + H{X}? (bonds: {a}, {b}, {c}, {d} kJ/mol)',f'{R}–H {a}, {X}–{X} {b}, {R}–{X} {c}, H–{X} {d} kJ/mol이에요. 이 반응의 ΔH는 얼마일까요?',t,'kJ/mol',['ΔH = 끊은 결합의 합 − 새로 생긴 결합의 합이에요.',f'({a} + {b}) − ({c} + {d}) = {num(t)}이에요.','음수라 열이 나요.' if t<0 else '양수라 열을 먹어요.'],lv=3)
        f.num(f'ΔH of the first propagation step {R}–H + {X}• → {R}• + H–{X}? ({a} and {d} kJ/mol)',f'첫 전파 단계 {R}–H + {X}• → {R}• + H–{X}의 ΔH는 얼마일까요? {R}–H {a}, H–{X} {d} kJ/mol이에요.',a-d,'kJ/mol',['끊는 결합은 C–H, 생기는 결합은 H–X예요.',f'{a} − {d} = {num(a-d)}이에요.'],lv=3)
f=F('ediag','에너지 그림 읽기',[(17,3),(17,6),(17,2),(13,5),(14,3)])
for i,(e1,m1,e2,d) in enumerate([(80,50,95,-20),(100,60,75,-40),(60,30,50,-55),(90,40,120,10),(70,20,55,-30),(110,85,100,-15),(45,15,65,-25),(95,70,85,25),(130,90,105,-60),(75,35,90,-5),(55,25,70,-45),(120,70,105,15),(85,60,95,-10),(65,40,50,-70),(140,100,125,30),(50,10,75,-35),(105,55,130,-80),(35,20,60,5)]):
    q=f'A two-step reaction: reactants 0, first top {e1}, intermediate {m1}, second top {e2}, products {num(d)} kJ/mol.';k=f'두 걸음 반응이에요. 반응물 0, 첫 꼭대기 {e1}, 중간체 {m1}, 둘째 꼭대기 {e2}, 생성물 {num(d)} kJ/mol이에요.'
    f.num(q+' What is the activation energy of step 1?',k+' 1단계의 활성화 에너지는?',e1,'kJ/mol',['활성화 에너지는 그 걸음이 시작하는 골짜기에서 꼭대기까지의 높이예요.',f'{e1} − 0 = {e1}이에요.'],lv=2)
    f.num(q+' What is the activation energy of step 2?',k+' 2단계의 활성화 에너지는?',e2-m1,'kJ/mol',['2단계는 중간체의 골짜기에서 시작해요.',f'{e2} − {m1} = {e2-m1}이에요.'],lv=3,h='2단계의 출발점은 어디인가요?')
    f.num(q+' What is the overall ΔG°?',k+' 전체 ΔG°는?',d,'kJ/mol',['ΔG°는 생성물에서 반응물을 뺀 값이에요. 꼭대기와는 상관없어요.',f'{num(d)} − 0 = {num(d)}예요.'],lv=2)
    r=1 if e1>e2 else 2
    f.yn(q+' Which step is rate-determining?',k+' 속도를 정하는 걸음은 어느 쪽일까요?',[(f'Step {r}',f'{r}단계'),(f'Step {3-r}',f'{3-r}단계','꼭대기가 더 낮아요.')],['반응물에서 보아 가장 높은 꼭대기가 있는 걸음이 전체 속도를 정해요.',f'{e1}과 {e2} 가운데 {max(e1,e2)}이 더 높으니 {r}단계예요.'],lv=3)
for n in(1,2,3,4):
    f.num(f'A reaction has {n} step{"s" if n>1 else ""}. How many transition states?',f'{n}단계 반응이에요. 전이상태는 몇 개일까요?',n,'',['꼭대기 하나가 전이상태 하나예요.',f'걸음마다 하나씩, {n}개예요.'],lv=1)
    f.num(f'A reaction has {n} step{"s" if n>1 else ""}. How many intermediates?',f'{n}단계 반응이에요. 중간체는 몇 개일까요?',n-1,'',['꼭대기 사이의 골짜기가 중간체예요.',f'꼭대기 {n}개 사이에는 골짜기가 {n-1}개예요.'],lv=2)
f=F('rtype','반응의 네 종류',[(17,0),(13,5)])
for a,b,k in(('CC=C','CC(C)Br',0),('CC(C)Br','CC=C',1),('CCCBr','CCCO',2),('CC(O)=C','CC(C)=O',3),('C=CCC','CC=CC',3),('CCO','C=C',1),('C1=CC=CC=C1','BrC1=CC=CC=C1',2),('C=C','CC',0),('CC(=O)Cl','CC(=O)OC',2),('C1CC1','CC=C',3),('CC(C)=O','CC(C)(O)C#N',0),('CCC(C)(C)O','CC=C(C)C',1),('CI','C[N+](C)(C)C',2),('CC#C','CC(Br)=C',0),('C=C','CCO',0),('CCCl','C=C',1),('CC(C)(C)Br','CC(C)=C',1),('CCI','CCOC',2),('CC=C','CC1CO1',0),('CC1=CC=CC=C1','BrCC1=CC=CC=C1',2),('CCOC(C)=O','CC(=O)O',2),('C=CC=C','C=CC(C)Br',0),('CC(C)=CC','CC=C(C)C' if 0 else 'CCC(C)=C',3),('OC1=CCCCC1','O=C1CCCCC1',3),('CC=O','CC(O)C',0),('C1=CCCCC1','C1CCCCC1',0),('CC(O)C','CC=C',1),('CC(=O)O','CC(=O)Cl',2)):
    T4=[('Addition','첨가'),('Elimination','제거'),('Substitution','치환'),('Rearrangement','자리옮김')];W4=['두 물질이 합쳐져 π 결합이 줄 때예요.','하나가 둘로 나뉘어 π 결합이 늘 때예요.','한 부분이 다른 것으로 바뀔 때예요.','원자는 그대로인데 이어진 차례만 바뀔 때예요.']
    f.ch('What type of reaction is this?','이것은 어떤 반응일까요?',[T4[k]]+[(*T4[i],W4[i]) for i in range(4) if i!=k],['출발 물질과 생성물의 π 결합 수와 붙은 기를 견줘요.',['두 물질이 합쳐지고 π 결합이 줄었으니 첨가예요.','작은 분자가 빠지고 π 결합이 늘었으니 제거예요.','한 부분만 다른 것으로 바뀌었으니 치환이에요.','원자 수는 그대로이고 이어진 차례만 바뀌었으니 자리옮김이에요.'][k]],lv=2,pair=[kek(a),kek(b)])
# ───── 13 화살표: 주는 쪽, 받는 쪽 ─────
f=F('nuel','주는 원자, 받는 원자 누르기',[(13,7),(13,2),(13,6),(13,3),(13,0),(14,1),(16,1),(38,1)])
NE=[('CCCBr',2,'E','Br이 전자를 당겨 이 탄소가 +를 띠어요.'),('CC(C)=O',1,'E','O가 전자를 당겨 C=O의 탄소가 +를 띠어요.'),('CC(=O)Cl',1,'E','O와 Cl이 함께 당겨요.'),('CC#N',1,'E','N이 전자를 당겨 C≡N의 탄소가 +를 띠어요.'),('C1CO1',[0,1],'E','O가 당기고 고리가 무리해서 두 탄소가 +를 띠어요.'),('C[C+](C)C',1,'E','전자가 6개뿐이에요.'),('CC(=O)OC',1,'E','C=O의 탄소예요.'),('O=CC1=CC=CC=C1',1,'E','C=O의 탄소예요.'),('CI',0,'E','I가 떠날 준비가 된 탄소예요.'),('CN',1,'N','N에 비공유 전자쌍이 있어요.'),('CO',1,'N','O에 비공유 전자쌍이 있어요.'),('C[O-]',1,'N','O에 − 전하와 전자쌍이 있어요.'),('[C-]#N',0,'N','C에 − 전하와 전자쌍이 있어요.'),('CC#[C-]',2,'N','C에 − 전하와 전자쌍이 있어요.'),('CC[S-]',2,'N','S에 − 전하와 전자쌍이 있어요.'),('C1CCNCC1',3,'N','N에 비공유 전자쌍이 있어요.'),('CC(=O)[CH2-]',3,'N','C의 − 전하가 새 C–C를 만들어요.'),('OCCBr',2,'E','Br이 붙은 탄소가 +를 더 크게 띠어요.'),('NCCO',0,'N','N이 O보다 전자쌍을 쉽게 내줘요.'),('C=CC(C)=O',[0,3-1],'E','C=O의 탄소와 β 탄소 두 곳이 +를 띠어요.'),('O=C1CCCCC1',1,'E','C=O의 탄소예요.'),('N#CC1=CC=CC=C1',1,'E','C≡N의 탄소예요.')]
for s,i,k,w in NE:
    i=i if isinstance(i,list) else [i]
    if s=='C=CC(C)=O':i=[0,2]
    f.tap('Tap the most electrophilic atom.' if k=='E' and len(i)==1 else 'Tap one electrophilic carbon.' if k=='E' else 'Tap the most nucleophilic atom.','전자를 가장 잘 받는 원자를 누르세요.' if k=='E' and len(i)==1 else '전자를 받는 탄소를 하나 누르세요.' if k=='E' else '전자를 가장 잘 주는 원자를 누르세요.',s,i,{'*':'이 원자는 '+('+를 거의 띠지 않아요.' if k=='E' else '내줄 전자쌍이 없거나 더 꽉 쥐고 있어요.')},[('전기음성도가 큰 원자 옆이나 전자가 모자란 곳을 찾아요.' if k=='E' else '비공유 전자쌍이나 − 전하가 있는 원자를 찾아요.'),w],lv=2 if len(s)<9 else 3)
AX=[('CH3Br + CN⁻','the lone pair on C of CN⁻ → the carbon of CH3Br','CN⁻의 C 전자쌍에서 CH3Br의 탄소로'),('(CH3)2C=O + H⁻','the H⁻ lone pair → the C=O carbon','H⁻의 전자쌍에서 C=O의 탄소로'),('CH2=CH2 + HBr','the C=C π bond → H of HBr','C=C의 π 전자에서 HBr의 H로'),('CH3OH + H⁺','a lone pair on O → H⁺','O의 전자쌍에서 H⁺로'),('(CH3)3C–Br ionizing','the C–Br bond → Br','C–Br 결합에서 Br로'),('CH3COCl + NH3','the lone pair on N → the C=O carbon','N의 전자쌍에서 C=O의 탄소로'),('HO⁻ + CH3COOH','a lone pair on O of HO⁻ → the acidic H','HO⁻의 전자쌍에서 산성 H로'),('benzene + Br⁺','a ring π bond → Br⁺','고리의 π 전자에서 Br⁺로'),('HC≡C⁻ + CH3CH2Br','the lone pair on C⁻ → the carbon bearing Br','C⁻의 전자쌍에서 Br이 달린 탄소로')]
fa=F('arrow','첫 화살표 고르기',[(13,0),(13,6),(13,3),(13,1),(16,5)])
for i,(r,a,ak) in enumerate(AX):
    s_,t_=a.split(' → ');sk,tk=ak.split('에서 ')
    fa.ch(f'Where does the first curved arrow go in {r}?',f'{r}에서 첫 화살표는 어디에서 어디로 갈까요?'.replace('ionizing','이온화'),[(f'From {s_} to {t_}',ak),(f'From {t_} to {s_}',f'{tk[:-1] if tk.endswith("로") else tk}에서 {sk} 쪽으로'.replace('으에서','에서'),'방향이 거꾸로예요. 전자가 많은 곳에서 모자란 곳으로 가요.'),('From a hydrogen atom to the solvent','H 원자에서 용매로','화살표는 전자쌍의 길이에요. 원자가 움직이는 길이 아니에요.')],['화살표는 전자쌍이나 결합에서 시작해요.','끝은 전자를 받을 원자, 또는 새 결합이 생길 자리예요.',f'그래서 {ak} 가요.'],lv=3,h='전자쌍이 있는 곳에서 시작하세요.')
# ───── 14 속도식, 순서 ─────
f=F('rate','속도식 계산',[(14,1),(14,3),(14,8),(14,9),(15,1),(15,3)])
for mech,ko,o in(('SN2','SN2',(1,1)),('SN1','SN1',(1,0)),('E2','E2',(1,1)),('E1','E1',(1,0))):
    for a,b in((2,1),(1,2),(3,1),(1,3),(2,2),(2,3),(4,1),(0.5,1),(1,0.5),(3,2)):
        r=a**o[0]*b**o[1]
        f.num(f'In an {mech} reaction, [R–X] is multiplied by {a:g} and [Nu or base] by {b:g}. By what factor does the rate change?',(f'{ko} 반응에서 친핵체(염기) 농도는 그대로 두고 R–X 농도만 {a:g}배로 하면 속도는 몇 배가 될까요?' if b==1 else f'{ko} 반응에서 R–X 농도는 그대로 두고 친핵체(염기) 농도만 {b:g}배로 하면 속도는 몇 배가 될까요?' if a==1 else f'{ko} 반응에서 R–X 농도를 {a:g}배, 친핵체(염기) 농도를 {b:g}배로 하면 속도는 몇 배가 될까요?'),round(r,2),'×',[f'속도 = k[R–X]{"[Nu]" if o[1] else ""}예요. '+('느린 걸음에 둘 다 있어요.' if o[1] else '느린 걸음에는 R–X만 있어요.'),f'{a:g} × {b:g} = {r:g}배예요.' if o[1] else f'친핵체는 상관없으니 {r:g}배예요.'],lv=3,h='느린 걸음에 누가 있나요?')
f=F('order14','빠른 차례: 기질, 이탈기, 친핵체',[(14,8),(14,7),(14,9),(14,5),(26,0),(27,0)])
def rk(q,ko,g,hl,L,lv=3):f.rank(q,ko,g,hl,L,lv=lv)
f_=f
rk('Rank these halides by SN2 rate, fastest first.','SN2가 빠른 것부터 누르세요.',['CH3Br','CH3CH2Br','(CH3)2CHBr','(CH3)3CBr'],['가장 빨라요','가장 느려요'],['SN2는 뒤에서 들어가야 해서 덜 막힐수록 빨라요.','methyl, 1차, 2차, 3차 차례예요. 3차는 거의 안 돼요.'])
rk('Rank these halides by SN1 rate, fastest first.','SN1이 빠른 것부터 누르세요.',['(CH3)3CBr','(CH3)2CHBr','CH3CH2Br','CH3Br'],['가장 빨라요','가장 느려요'],['SN1은 carbocation이 안정할수록 빨라요.','3차, 2차, 1차, methyl 차례예요.'])
rk('Rank these leaving groups, best first.','잘 떠나는 이탈기부터 누르세요.',['I⁻','Br⁻','Cl⁻','F⁻'],['가장 잘 떠나요','가장 안 떠나요'],['약한 염기일수록 잘 떠나요.','HI가 가장 센 산이니 I⁻가 가장 약한 염기예요.'],2)
rk('Rank these leaving groups, best first.','잘 떠나는 이탈기부터 누르세요.',['TsO⁻','Cl⁻','HO⁻','NH2⁻'],['가장 잘 떠나요','가장 안 떠나요'],['짝산의 pKa가 작을수록 잘 떠나요.','TsOH −1대, HCl −7, H2O 15.7, NH3 38이에요. TsO⁻와 Cl⁻는 둘 다 좋고 TsO⁻가 조금 더 빨라요.'])
rk('Rank these nucleophiles in methanol, best first.','methanol에서 좋은 친핵체부터 누르세요.',['I⁻','Br⁻','Cl⁻','F⁻'],['가장 좋아요','가장 약해요'],['protic 용매는 작은 음이온을 H로 꽉 감싸요.','큰 I⁻는 덜 감싸여 빨라요.'])
rk('Rank these nucleophiles in DMSO, best first.','DMSO에서 좋은 친핵체부터 누르세요.',['F⁻','Cl⁻','Br⁻','I⁻'],['가장 좋아요','가장 약해요'],['DMSO는 음이온을 감싸지 않아요.','벌거벗은 음이온은 염기성이 셀수록 빨라요.'],4)
rk('Rank these nucleophiles, best first.','좋은 친핵체부터 누르세요.',['HO⁻','CH3COO⁻','H2O'],['가장 좋아요','가장 약해요'],['같은 O끼리는 염기성이 셀수록 좋은 친핵체예요.','− 전하가 있는 쪽이 중성보다 세고, CH3COO⁻는 전하가 퍼져 약해요.'],2)
rk('Rank these halides by SN2 rate, fastest first.','SN2가 빠른 것부터 누르세요.',['PhCH2Br','CH3CH2CH2Br','(CH3)3CCH2Br'],['가장 빨라요','가장 느려요'],['benzyl은 전이상태를 고리가 도와 가장 빨라요.','neopentyl은 1차지만 옆이 꽉 막혀 아주 느려요.'],4)
rk('Rank by SN1 rate, fastest first.','SN1이 빠른 것부터 누르세요.',['Ph3CCl','PhCH2Cl','(CH3)2CHCl','CH3Cl'],['가장 빨라요','가장 느려요'],['+ 전하가 고리로 퍼질수록 빨라요.','고리 셋, 고리 하나, 2차, methyl 차례예요.'],4)
GE=[('CH3Br',4),('CH3CH2Br',3),('(CH3)2CHBr',2),('(CH3)3CBr',1)]
for a,b in itertools.combinations(GE,2):
    for mech in('SN2','SN1'):
        x,y=(a,b) if mech=='SN2' else (b,a)
        f.yn(f'Which halide reacts faster by {mech}?',f'{mech}이 더 빠른 것은 무엇일까요?',[(x[0],),(y[0],None,'탄소 둘레가 더 막혀 있어요.' if mech=='SN2' else 'carbocation이 덜 안정해요.')],['SN2는 덜 막힌 쪽이 빨라요.' if mech=='SN2' else 'SN1은 carbocation이 안정한 쪽이 빨라요.','methyl > 1차 > 2차 > 3차예요.' if mech=='SN2' else '3차 > 2차 > 1차 > methyl이에요.'],lv=2)
SV=[('DMSO',1,'DMSO'),('acetone',1,'acetone'),('DMF',1,'DMF'),('CH3CN',1,'acetonitrile'),('CH3OH',0,'methanol'),('H2O',0,'물'),('CH3CH2OH',0,'ethanol'),('CH3COOH',0,'acetic acid')]
for n,ap,k in SV:
    f.yn(f'Does {n} favor SN1 or SN2?',f'{k}은 SN1과 SN2 가운데 어느 쪽을 도울까요?',[('SN2',) if ap else ('SN1',),('SN1' if ap else 'SN2',None,'O–H가 있는 용매가 도와줘요.' if ap else 'O–H가 친핵체를 감싸 느리게 해요.')],[f'{k}에는 '+('O–H나 N–H가 없어요. polar aprotic 용매예요.' if ap else 'O–H가 있어요. protic 용매예요.'),'친핵체를 벌거벗겨 SN2를 빠르게 해요.' if ap else '이탈기와 carbocation을 감싸 SN1을 도와요.'],lv=2,key=['sv',n])
# carbocation, radical 안정성
f=F('cat','carbocation과 radical의 안정성',[(16,4),(16,5),(13,8),(25,0),(25,6),(25,2),(14,9),(32,0)])
CC4=[('[CH3+]',0,'methyl'),('C[CH2+]',1,'1차'),('C[CH+]C',2,'2차'),('C[C+](C)C',3,'3차'),('C=C[CH2+]',2.2,'allyl'),('[CH2+]C1=CC=CC=C1',2.3,'benzyl'),('C[CH+]C=C',2.9,'2차 allyl'),('C[CH+]C1=CC=CC=C1',3.1,'2차 benzyl'),('C[C+]1CCCCC1',3,'3차')]
for rad in(0,1):
    for a,b in itertools.combinations(CC4,2):
        if abs(a[1]-b[1])<.75 or f.r.random()>.8:continue
        hi,lo=(a,b) if a[1]>b[1] else (b,a);T=lambda s:re.sub(r'\[CH(\d?)\+\]',lambda x:f'[CH{x[1]}]',s).replace('[C+]','[C]') if rad else s
        f.yn('Which '+('radical' if rad else 'carbocation')+' is more stable?','더 안정한 '+('radical' if rad else 'carbocation')+'은 어느 것일까요?',[('§'+T(hi[0]),),('§'+T(lo[0]),None,f'{lo[2]}이에요. 도와줄 이웃이 적어요.')],[f'{hi[2]}과 {lo[2]}을 견줘요.'.replace('차과','차와').replace('차을','차를'),'옆 탄소가 많을수록, 또 π 결합으로 퍼질수록 안정해요.'],lv=2,key=[rad,hi[0],lo[0]])
# ───── 25 radical ─────
f=F('monoc','몇 가지로 바뀔 수 있을까',[(25,6),(25,2)])
for s in ['CCC','CCCC','CC(C)C','CC(C)(C)C','CCCCC','CC(C)CC','C1CCCCC1','CC1CCCCC1','CC(C)C(C)C','CCC(C)CC','C1CCCC1','CC(C)CC(C)(C)C','CC1CCCC1']:
    m=M(s);rk_=list(Chem.CanonicalRankAtoms(m,breakTies=False));n=len({rk_[a.GetIdx()] for a in m.GetAtoms() if a.GetTotalNumHs()})
    f.num('How many constitutional monochloro products can form with Cl2 and light?','Cl2와 빛으로 Cl을 하나 넣으면 구조 이성질체가 몇 가지 나올까요?',n,'',['서로 다른 종류의 H가 몇 가지인지 세면 돼요.',f'대칭으로 같은 탄소는 하나로 세요. {n}가지예요.'],lv=3,m=s)
REL={1:1,2:3.9,3:5.2}
for s,L in(('CCC',[(6,1),(2,2)]),('CC(C)C',[(9,1),(1,3)]),('CCCC',[(6,1),(4,2)]),('CC(C)C(C)C',[(12,1),(2,3)])):
    t=sum(n*REL[k] for n,k in L)
    for n,k in L:
        f.num(f'With relative rates 1° : 2° : 3° = 1 : 3.9 : 5.2, what percent of the monochloride comes from the {k}° H atoms?',f'H 하나의 속도가 1차 1, 2차 3.9, 3차 5.2예요. {k}차 자리에 Cl이 들어간 것은 몇 %일까요?',round(100*n*REL[k]/t),'%',['H의 수 × 상대 속도로 몫을 구해요.',', '.join(f'{b}차: {a}×{REL[b]} = {a*REL[b]:g}' for a,b in L),f'{n*REL[k]:g} ÷ {t:g} = {round(100*n*REL[k]/t)}%예요.'],lv=5,m=s,tol=1.5,key=[s,k])
f=F('poly1','alkene 고분자',[(25,3),(42,4),(42,7)])
MO=[('C=C','polyethylene','CC'),('C=CC','polypropylene','CC(C)'),('C=CCl','poly(vinyl chloride)','CC(Cl)'),('C=CC1=CC=CC=C1','polystyrene','CC(c1ccccc1)'),('FC(F)=C(F)F','Teflon','C(F)(F)C(F)(F)'),('C=CC#N','polyacrylonitrile','CC(C#N)'),('C=C(C)C(=O)OC','poly(methyl methacrylate)','CC(C)(C(=O)OC)'),('C=C(C)C','polyisobutylene','CC(C)(C)'),('C=CO','poly(vinyl alcohol)','CC(O)')]
for s,n,u in MO[:8]:
    seg=can('C'+u+u+'C') if u!='CC' else 'CCCCCC'
    f.ch(f'Which monomer makes {n}?',f'{n}을 만드는 단량체는 무엇일까요?',[('§'+s,)]+[('§'+t[0],None,f'{t[1]}의 단량체예요.') for t in f.r.sample([t for t in MO[:8] if t[0]!=s],3)],['사슬에서 두 탄소마다 되풀이되는 부분을 찾아요.','그 두 탄소 사이를 C=C로 되돌리면 단량체예요.'],lv=2)
    f.ch('Which monomer gives a chain containing this segment?','이런 사슬을 주는 단량체는 무엇일까요?',[('§'+s,)]+[('§'+t[0],None,'가지가 달라요.') for t in f.r.sample([t for t in MO[:8] if t[0]!=s],3)],['되풀이되는 두 탄소를 잘라 내세요.',f'그 사이를 C=C로 바꾸면 {n}의 단량체예요.'],lv=3,m=seg)
    mw=round(Descriptors.MolWt(M(s)))
    f.num(f'A {n} chain has 500 repeat units of mass {mw}. What is its molar mass?',f'질량 {mw}인 단위가 500개 이어진 {n}의 분자량은 얼마일까요?',mw*500,'g/mol',['첨가 중합은 떨어져 나가는 것이 없어요.',f'{mw} × 500 = {mw*500}이에요.'],lv=2)
# ───── 29 분자 사이 힘 ─────
f=F('imf','끓는점과 분자 사이 힘',[(29,7),(29,3),(8,9),(31,4)])
BP=[('CCCC',-0.5,'분산력뿐이에요.'),('CCO',78,'O–H가 있어 수소결합을 해요.'),('COC',-24,'O는 있지만 O–H가 없어요.'),('CCC',-42,'분산력뿐이에요.'),('CC=O',20,'C=O의 쌍극자가 있어요.'),('CCCCC',36,'분산력뿐이에요.'),('CC(C)(C)C',9.5,'공처럼 둥글어 닿는 면이 좁아요.'),('CCCCO',118,'O–H가 있고 사슬도 길어요.'),('CCOCC',35,'O–H가 없어요.'),('CCCN',48,'N–H 수소결합은 O–H보다 약해요.'),('CC(C)=O',56,'C=O의 쌍극자가 커요.'),('CC(=O)O',118,'O–H로 둘씩 짝을 지어요.'),('CCCCCC',69,'분산력이지만 사슬이 길어요.'),('CN(C)C',3,'N–H가 없어 수소결합을 못 해요.'),('OCCO',197,'O–H가 둘이에요.'),('CCCO',97,'O–H가 있어요.'),('CCCl',12,'쌍극자가 있어요.')]
for a,b in itertools.combinations(BP,2):
    if abs(a[1]-b[1])<18 or f.r.random()>.85:continue
    hi,lo=(a,b) if a[1]>b[1] else (b,a)
    if nC(hi[0])<nC(lo[0])-1 or hi[2].startswith('분산') and not lo[2][:2] in('분산','공처'):continue
    f.yn('Which compound boils at the higher temperature?','끓는점이 더 높은 것은 어느 것일까요?',[('§'+hi[0],),('§'+lo[0],None,f'{num(lo[1])} °C에서 끓어요. {lo[2]}')],['수소결합, 쌍극자, 분산력(크기와 모양) 차례로 견줘요.',hi[2]+f' {num(hi[1])} °C에서 끓어요.'],lv=2,h='O–H나 N–H가 있는지 먼저 보세요.')
for s,h_ in(('CCO',1),('COC',0),('CN',1),('CN(C)C',0),('CC(=O)O',1),('CC(C)=O',0),('CC(N)=O',1),('CCS',0),('CC(=O)OC',0),('OC1=CC=CC=C1',1),('CCF',0),('CNC',1)):
    f.yn('Can molecules of this compound hydrogen-bond to each other?','이 분자끼리 수소결합을 할 수 있을까요?',[('Yes','네, 할 수 있어요') if h_ else ('No','아니요, 못 해요'),('No','아니요, 못 해요','O–H나 N–H가 있어요.') if h_ else ('Yes','네, 할 수 있어요','H가 O나 N에 직접 붙어 있어야 해요.')],['수소결합을 주려면 H가 O, N, F에 직접 붙어 있어야 해요.','이 분자에는 '+('그런 H가 있어요.' if h_ else '그런 H가 없어요.')],lv=2,m=s)
SO=[('OCCO','CCCCCC'),('CCO','CCCCCCCCO'),('CC(=O)O','CCCCCCCC(=O)O'),('OCC(O)CO','CCCCCC'),('C[NH3+]','CCCCN'),('CC(=O)[O-]','CC(=O)OCC'),('CC(C)=O','CCCCCC'),('CN','CCCCCCN')]
for a,b in SO:f.yn('Which one dissolves better in water?','물에 더 잘 녹는 것은 어느 것일까요?',[('§'+a,),('§'+b,None,'탄소 부분이 커서 물과 잘 섞이지 않아요.')],['O–H, N–H, 전하가 있으면 물과 잘 섞여요.','탄소 사슬이 길수록 물을 싫어해요.'],lv=2)
f=F('pol','전기음성도와 극성',[(29,6),(29,1),(29,0)])
EN_={'H':2.1,'C':2.5,'N':3.0,'O':3.5,'F':4.0,'S':2.5,'Cl':3.0,'Br':2.8,'I':2.5,'Li':1.0,'Mg':1.2,'Si':1.8,'B':2.0,'Na':0.9}
for a,b in(('C','O'),('C','N'),('C','F'),('C','Cl'),('C','Mg'),('C','Li'),('H','O'),('H','N'),('C','Br'),('Si','C'),('B','H'),('H','Cl'),('S','O'),('B','O')):
    n,p=(a,b) if EN_[a]>EN_[b] else (b,a)
    f.yn(f'Which atom of a {a}–{b} bond carries the partial negative charge?',f'{a}–{b} 결합에서 부분 − 전하(δ−)를 띠는 원자는 무엇일까요?',[(n,),(p,None,f'전기음성도가 {EN_[p]}으로 더 작아요.')],[f'전기음성도는 {a} {EN_[a]}, {b} {EN_[b]}이에요.','전자는 전기음성도가 큰 쪽으로 쏠려요.'],lv=1,key=['d',a,b])
for g in(('C–F','C–O','C–N','C–C'),('C–Li','C–Mg','C–Cl','C–H'),('O–H','N–H','C–H'),('C–Cl','C–Br','C–I'),('H–F','H–O','H–N','H–C')):
    v=[(x,round(abs(EN_[x.split('–')[0]]-EN_[x.split('–')[1]]),1)) for x in g];v.sort(key=lambda x:-x[1])
    if len({y for _,y in v})<len(v):continue
    f.rank('Rank these bonds from most to least polar.','극성이 큰 결합부터 누르세요.',[x for x,_ in v],['가장 커요','가장 작아요'],['전기음성도의 차이가 클수록 극성이 커요.',', '.join(f'{x} {y}' for x,y in v)+'이에요.'],lv=2)
DP_=[('C(Cl)(Cl)(Cl)Cl',0,'정사면체라 네 쌍극자가 서로 지워요.'),('ClCCl',1,'같은 쪽으로 모인 쌍극자가 남아요.'),('O=C=O',0,'곧은 모양이라 양쪽이 서로 지워요.'),('C=O',1,'한쪽으로만 쏠려요.'),('Cl/C=C/Cl',0,'trans라 서로 반대로 지워요.'),('Cl/C=C\\Cl',1,'cis라 같은 쪽으로 더해져요.'),('CC',0,'차이가 거의 없고 대칭이에요.'),('CC(C)=O',1,'C=O의 쌍극자가 커요.'),('CC#N',1,'C≡N 쪽으로 쏠려요.'),('FB(F)F',0,'평평한 삼각형이라 셋이 서로 지워요.'),('ClC1=CC=C(Cl)C=C1',0,'para라 서로 반대로 지워요.'),('ClC1=CC=CC=C1Cl',1,'ortho라 같은 쪽으로 더해져요.'),('COC',1,'굽은 모양이라 남아요.'),('ClC(Cl)Cl',1,'H 쪽으로 다 지워지지 않아요.')]
for s,y,w in DP_:
    f.yn('Does this molecule have a net dipole moment?','이 분자 전체에 쌍극자가 남을까요?',[('Yes','네, 남아요') if y else ('No','아니요, 서로 지워요'),('No','아니요, 서로 지워요',w) if y else ('Yes','네, 남아요',w)],['결합마다 화살표를 그리고 모두 더해 보세요.',w],lv=3,m=s)
