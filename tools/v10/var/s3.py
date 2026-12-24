from s2 import *
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers
# ───── 9 산과 염기 ─────
PK=[('HI','HI',-10),('HBr','HBr',-9),('HCl','HCl',-7),('H2SO4','H2SO4',-3),('H3O+','H3O⁺',-1.7),('CF3COOH','CF3COOH',0.5),('CCl3COOH','CCl3COOH',0.6),('HF','HF',3.2),('HCOOH','HCOOH',3.8),('PhCOOH','PhCOOH',4.2),('CH3COOH','CH3COOH',4.76),('pyridinium','pyridinium',5.2),('H2CO3','H2CO3',6.4),('acetylacetone','2,4-pentanedione',9),('HCN','HCN',9.2),('NH4+','NH4⁺',9.2),('PhOH','PhOH',10),('CH3SH','CH3SH',10.3),('CH3NH3+','CH3NH3⁺',10.6),('CH3OH','CH3OH',15.5),('H2O','H2O',15.7),('CH3CH2OH','CH3CH2OH',16),('acetone','acetone',19.3),('ethyl acetate','ethyl acetate',25),('HC≡CH','HC≡CH',25),('H2','H2',35),('NH3','NH3',38),('CH2=CH2','CH2=CH2',44),('CH4','CH4',50)]
CB={'HI':'I⁻','HBr':'Br⁻','HCl':'Cl⁻','HF':'F⁻','HCOOH':'HCOO⁻','PhCOOH':'PhCOO⁻','CH3COOH':'CH3COO⁻','HCN':'CN⁻','NH4+':'NH3','PhOH':'PhO⁻','CH3SH':'CH3S⁻','CH3NH3+':'CH3NH2','CH3OH':'CH3O⁻','H2O':'HO⁻','CH3CH2OH':'CH3CH2O⁻','HC≡CH':'HC≡C⁻','NH3':'NH2⁻','H2':'H⁻','H3O+':'H2O','CF3COOH':'CF3COO⁻','CH4':'CH3⁻','H2SO4':'HSO4⁻'}
PD={k:(n,p) for k,n,p in PK};num=lambda x:str(x).replace('-','−')
f=F('acideq','산-염기 평형의 방향',[(9,3),(9,6),(9,0),(9,4),(24,0)])
AB=[k for k in CB if k not in('H2SO4','HBr')]
for i,a in enumerate(AB):
    for b in AB:
        if a==b:continue
        d=PD[b][1]-PD[a][1]
        if abs(d)<2 or f.r.random()>.34 or max(PD[a][1],PD[b][1])>50:continue
        base=CB[b];r=d>0
        q=f'{PD[a][0]} + {base} ⇌ {CB[a]} + {PD[b][0]}'
        f.ch(f'Which side is favored? {q}','평형은 어느 쪽으로 기울까요?',[('Products (right)','오른쪽 (생성물)') if r else ('Reactants (left)','왼쪽 (반응물)'),('Reactants (left)','왼쪽 (반응물)','더 약한 산은 오른쪽에 있어요.') if r else ('Products (right)','오른쪽 (생성물)','더 약한 산은 왼쪽에 있어요.'),('Neither, K = 1','치우치지 않아요 (K = 1)',f'pKa가 {num(PD[a][1])}와 {num(PD[b][1])}로 달라요.')],[f'왼쪽 산 {PD[a][0]}의 pKa는 {num(PD[a][1])}이에요.',f'오른쪽 산 {PD[b][0]}의 pKa는 {num(PD[b][1])}이에요.','평형은 약한 산(pKa가 큰 쪽)이 있는 쪽으로 기울어요.'],lv=3,h='양쪽의 산을 찾아 pKa를 견주세요.')
        if r and d==int(d) or r and f.r.random()<.5:
            f.num(f'log K for: {q}',f'이 반응의 log K는 얼마일까요? 소수 첫째 자리까지 적으세요.',round(d,1),'',['log K = (생긴 산의 pKa) − (처음 산의 pKa)예요.',f'{num(PD[b][1])} − ({num(PD[a][1])}) = {num(round(d,1))}이에요.' if PD[a][1]<0 else f'{num(PD[b][1])} − {num(PD[a][1])} = {num(round(d,1))}이에요.','K가 1보다 크니 오른쪽으로 가요.'],lv=4,tol=0.11)
f=F('conj','짝산과 짝염기',[(9,1),(9,0)])
for a,c in CB.items():
    o=[x for k,x in CB.items() if k!=a];
    f.ch(f'What is the conjugate base of {PD[a][0]}?',f'{PD[a][0]}의 짝염기는 무엇일까요?',[(c,)]+[(x,None,'이것은 다른 산의 짝염기예요.') for x in f.r.sample(o,3)],['산에서 H⁺ 하나만 떼면 짝염기예요.',f'전하도 하나 줄어요. {PD[a][0]} → {c}'],lv=1)
    if a not in('HI','HBr','HCl','H2SO4'):f.ch(f'What is the conjugate acid of {c}?',f'{c}의 짝산은 무엇일까요?',[(PD[a][0],)]+[(x,None,'이것의 짝염기는 다른 것이에요.') for x in f.r.sample([PD[k][0] for k in CB if k!=a],3)],['염기에 H⁺ 하나를 붙이면 짝산이에요.',f'전하도 하나 늘어요. {c}에 H⁺를 더하면 {PD[a][0]}이에요.'],lv=1)
f=F('pkrank','산의 세기 차례',[(9,2),(9,7),(9,5)])
for _ in range(60):
    g=f.r.sample(PK,4);g.sort(key=lambda x:x[2])
    if min(g[i+1][2]-g[i][2] for i in range(3))<1.5:continue
    f.rank('Rank these acids from strongest to weakest.','센 산부터 순서대로 누르세요.',[x[1] for x in g],['가장 센 산','가장 약한 산'],['pKa가 작을수록 센 산이에요.',', '.join(f'{x[1]} {num(x[2])}' for x in g)+'이에요.'],lv=3,h='pKa를 떠올려 작은 것부터 누르세요.')
AR=[('FCC(=O)O','CC(=O)O','I','F가 전자를 당겨 − 전하를 나눠 가져요. 유발 효과예요.',2.6,4.76),('ClCC(=O)O','ClCCC(=O)O','I','Cl이 COOH에 가까울수록 잘 당겨요.',2.9,4.0),('OC1=CC=CC=C1','OC1CCCCC1','R','− 전하가 benzene 고리로 퍼져요. 공명이에요.',10,16),('CC(=O)O','CCO','R','− 전하가 O 둘에 나뉘어요. 공명이에요.',4.76,16),('CCS','CCO','A','S가 O보다 커서 − 전하가 넓게 퍼져요.',10.5,16),('CCO','CCN','A','O가 N보다 전기음성도가 커서 − 전하를 잘 견뎌요.',16,38),('CC#C','CC=C','O','− 전하가 sp orbital에 있어 핵에 가까워요.',25,44),('CC(=O)CC(C)=O','CC(C)=O','R','− 전하가 O 둘에 나뉘어요.',9,19.3),('OC1=CC=C([N+](=O)[O-])C=C1','OC1=CC=CC=C1','R','NO2가 − 전하를 더 나눠 가져요.',7.2,10),('OC1=CC=CC=C1','CC1=CC=C(O)C=C1','I','CH3는 전자를 밀어 − 전하를 불편하게 해요.',10,10.3),('FC(F)(F)CO','CCO','I','F 셋이 전자를 당겨요.',12.4,16),('CC(C)=O','CCC','R','− 전하가 C=O의 O로 퍼져요.',19.3,50),('ClC(Cl)C(=O)O','ClCC(=O)O','I','Cl이 많을수록 더 세게 당겨요.',1.3,2.9),('CC(=O)CC(=O)OCC','CCOC(C)=O','R','− 전하가 C=O 둘로 퍼져요.',11,25),('CC[NH3+]','CCN','A' if 0 else 'C','+ 전하가 있는 N은 H⁺를 쉽게 내놓아요.',10.6,38),('O=C(O)C1=CC=CC=C1','OC1=CC=CC=C1','R','− 전하가 전기음성도가 큰 O 둘에 똑같이 나뉘어요.',4.2,10),('BrCC(=O)O','CCC(=O)O','I','Br이 전자를 당겨요.',2.9,4.9),('FCC(=O)O','ClCC(=O)O','I','F가 Cl보다 더 세게 당겨요.',2.6,2.9)]
ARN={'A':('Atom: the negative charge sits on a different atom','원자: − 전하가 앉는 원자가 달라요'),'R':('Resonance: the charge is spread out','공명: 전하가 퍼져요'),'I':('Induction: nearby atoms pull or push electrons','유발 효과: 옆 원자가 전자를 당기거나 밀어요'),'O':('Orbital: the charge sits in an orbital with more s character','orbital: 전하가 s 성격이 큰 orbital에 있어요')}
ARW={'A':'− 전하가 앉는 원자는 같아요.' ,'R':'공명으로 퍼지는 정도의 차이가 아니에요.','I':'전자를 당기는 옆 원자 때문이 아니에요.','O':'혼성의 차이 때문이 아니에요.'}
f=F('ario','ARIO로 산의 세기 견주기',[(9,7),(40,1),(40,7),(36,1) if 0 else (37,9),(37,3)])
for a,b,k,w,p,q in AR:
    f.yn('Which compound is the stronger acid?','더 센 산은 어느 것일까요?',[('§'+a,),('§'+b,None,f'pKa가 {num(q)}로 더 커요. 약한 산이에요.')],['H⁺가 떠난 뒤의 − 전하가 편한 쪽이 센 산이에요.' if k!='C' else 'H⁺를 내놓은 뒤의 모습을 견주세요.',w,f'pKa는 {num(p)}와 {num(q)}예요.'],lv=3,h='짝염기의 − 전하가 어디 있는지 보세요.')
    if k in ARN:f.ch('Which factor explains why the first compound is the stronger acid?','왼쪽이 더 센 산인 까닭은 무엇일까요?',[ARN[k]]+[(*ARN[x],ARW[x]) for x in ARN if x!=k],['짝염기를 그려 − 전하가 있는 곳을 보세요.','원자(A), 공명(R), 유발(I), orbital(O) 차례로 다른 점을 찾아요.',w],lv=4,pair=[kek(a),kek(b)])
f=F('acidH','가장 산성인 H 찾기',[(9,7),(43,2),(43,6)])
AH_=[('OCCS',3,'S'),('CC(=O)CC(C)=O',3,'C'),('CC(=O)CCO',5,'O'),('OC(=O)C1=CC=C(O)C=C1',0,'O'),('C#CCO',3,'O'),('CCC(C)=O',None,'C'),('NCCO',3,'O'),('CC(=O)CC(=O)OCC',3,'C'),('N#CCC#N',2,'C'),('OCC1=CC=C(O)C=C1',6,'O'),('C#CCC',0,'C'),('CCOC(=O)CC(=O)OCC',5,'C'),('OC(=O)CCO',0,'O'),('CC(=O)NCCO',6,'O'),('SCCC(=O)O',5,'O'),('O=CCC1=CC=CC=C1',2,'C'),('O=C1CCCC(=O)C1',7,'C')]
for s,i,e in AH_:
    if i is None:continue
    m=M(s);a=m.GetAtomWithIdx(i);assert a.GetTotalNumHs()>0 and a.GetSymbol()==e,(s,i,a.GetSymbol(),a.GetTotalNumHs())
    f.tap('Tap the atom that holds the most acidic hydrogen.','가장 산성인 H가 붙어 있는 원자를 누르세요.',s,[i],{'*':'이 원자의 H는 떼어 내도 − 전하가 덜 편해요.'},['H⁺를 떼었을 때 − 전하가 가장 편한 자리를 찾아요.',{'S':'S는 O보다 커서 − 전하를 넓게 퍼뜨려요.','O':'O는 전기음성도가 커요.'+(' COOH라면 − 전하가 O 둘에 나뉘기까지 해요.' if hasc(s,'[CX3](=O)[OX2H]') else ''),'C':'이 탄소의 − 전하는 '+('C=O 둘(또는 C≡N 둘)로 퍼져요.' if hasc(s,'[CX4;!H0]([C]=,#[O,N])[C]=,#[O,N]') else '옆의 C=O로 퍼져요.' if 'O' in s else 'sp orbital에 있어 핵에 가까워요.')}[e]],lv=4,h='떼어 낸 뒤의 − 전하를 그려 보세요.')
f=F('ph','pH와 이온의 모습',[(9,9),(40,2),(46,1)])
for n,s,ion,p,ac in(('acetic acid','CC(=O)O','CC(=O)[O-]',4.76,1),('phenol','OC1=CC=CC=C1','[O-]C1=CC=CC=C1',10,1),('benzoic acid','O=C(O)C1=CC=CC=C1','O=C([O-])C1=CC=CC=C1',4.2,1),('methylamine','CN','C[NH3+]',10.6,0),('aniline','NC1=CC=CC=C1','[NH3+]C1=CC=CC=C1',4.6,0),('pyridine','C1=CC=NC=C1','C1=CC=[NH+]C=C1',5.2,0),('cyclohexylamine','NC1CCCCC1','[NH3+]C1CCCCC1',10.6,0),('ibuprofen','CC(C)CC1=CC=C(C(C)C(=O)O)C=C1','CC(C)CC1=CC=C(C(C)C(=O)[O-])C=C1',4.9,1)):
    for pH in(2,7.4,13):
        if abs(pH-p)<1.5:continue
        h=pH<p;x=(s if h else ion) if ac else (ion if h else s);y=ion if x==s else s
        f.yn(f'{n[0].upper()+n[1:]} (pKa {p}) is in water at pH {pH}. Which form dominates?' if ac else f'The conjugate acid of {n} has pKa {p}. Which form dominates at pH {pH}?',f'{n}의 '+('' if ac else '짝산의 ')+f'pKa는 {p}예요. pH {pH}에서는 어떤 모습이 많을까요?',[('§'+x,),('§'+y,None,f'pH가 pKa보다 {"작을" if y==(ion if ac else s) and h else "클"} 때는 이 모습이 적어요.' if 0 else ('H⁺가 떨어진 모습이에요. pH가 pKa보다 클 때 많아요.' if h else 'H⁺가 붙은 모습이에요. pH가 pKa보다 작을 때 많아요.'))],[f'pH {pH}와 pKa {p}를 견줘요.','pH가 pKa보다 작으면 H⁺가 붙은 모습, 크면 떨어진 모습이 많아요.','여기서는 '+('붙은' if h else '떨어진')+' 모습이 많아요.'],lv=3)
    for d in(1,2):
        if ac:f.num(f'{n[0].upper()+n[1:]} has pKa {p}. At pH {round(p+d,2)}, how many ionized molecules are there per un-ionized one?',f'{n}의 pKa는 {p}예요. pH {round(p+d,2)}에서 이온인 것은 이온이 아닌 것의 몇 배일까요?',10**d,'×',['pH = pKa + log(이온/이온 아닌 것)이에요.',f'차이가 {d}이니 10을 {d}번 곱해 {10**d}배예요.'],lv=4)
f=F('lewis','Lewis 산과 염기',[(9,8),(29,2),(13,2),(13,7)])
LA=[('BF3','B가 전자 6개라 빈자리가 있어요'),('AlCl3','Al이 전자 6개라 빈자리가 있어요'),('CH3⁺','C가 전자 6개예요'),('H⁺','전자가 하나도 없어요'),('FeBr3','빈 orbital이 있어요'),('ZnCl2','빈 orbital이 있어요'),('Mg²⁺','빈 orbital이 있어요')];LB=[('NH3','N에 비공유 전자쌍이 있어요'),('H2O','O에 비공유 전자쌍이 있어요'),('(CH3)2O','O에 비공유 전자쌍이 있어요'),('CN⁻','C에 비공유 전자쌍이 있어요'),('Br⁻','비공유 전자쌍이 넷이에요'),('CH3S⁻','S에 비공유 전자쌍이 있어요'),('(CH3)3N','N에 비공유 전자쌍이 있어요')]
for A,B,n,nk,q in((LA,LB,'Lewis acid','Lewis 산','전자쌍을 받아요'),(LB,LA,'Lewis base','Lewis 염기','전자쌍을 줘요')):
    for a,w in A:
        f.ch(f'Which one is a {n}?',f'{nk}은 어느 것일까요?'.replace('염기은','염기는'),[(a,)]+[(b,None,f'{x}. {"주는" if A is LA else "받는"} 쪽이에요.') for b,x in f.r.sample(B,3)],[f'{nk}{"은" if A is LA else "는"} {q}.',f'{a}: {w}.'],lv=2,key=[n,a])
for a,b in itertools.product([('BF3','F[B](F)F'),('AlCl3','Cl[Al](Cl)Cl')],[('CCOCC','O'),('CN(C)C','N'),('C1=CC=NC=C1','N'),('CC(C)=O','O'),('CC#N','N'),('CSC','S')]):
    m=M(b[0]);i=[x.GetIdx() for x in m.GetAtoms() if x.GetSymbol()==b[1]]
    f.tap(f'Tap the atom that donates electrons to {a[0]}.',f'{a[0]}에 전자쌍을 주는 원자를 누르세요.',b[0],i,{'*':'이 원자에는 줄 비공유 전자쌍이 없어요.'},[f'{a[0]}는 빈자리가 있는 Lewis 산이에요.',f'이 분자에서 비공유 전자쌍을 가진 {b[1]}가 전자쌍을 줘요.'],lv=2)
# ───── 11·18 형태 ─────
f=F('confE','비틀림 에너지 더하기',[(11,6),(11,1),(11,2),(11,5)])
EC=[('H–H','eclipsed',4),('CH3–H','eclipsed',6),('CH3–CH3','eclipsed',11),('CH3–CH3','gauche',3.8)]
def econf(nm,L,q,ko,lv):
    t=round(sum(c*e for c,e,_ in L),1)
    f.num(q,ko,t,'kJ/mol',['가려진(eclipsed) H–H 4.0, CH3–H 6.0, CH3–CH3 11.0, 엇갈린 자리의 CH3–CH3 gauche 3.8 kJ/mol이에요.',' + '.join(f'{c}×{e} ({n})' for c,e,n in L)+f' = {t}이에요.'],lv=lv,tol=0.11)
for c in(([(3,4,'H–H')],'ethane, fully eclipsed','ethane이 모두 가려졌을 때',2),([(2,4,'H–H'),(1,6,'CH3–H')],'propane, fully eclipsed','propane이 모두 가려졌을 때',3),([(1,3.8,'gauche')],'butane, gauche (C2–C3)','butane이 gauche일 때',2),([(1,4,'H–H'),(2,6,'CH3–H')],'butane, CH3 eclipsing H (C2–C3)','butane에서 CH3가 H와 가려졌을 때',3),([(2,4,'H–H'),(1,11,'CH3–CH3')],'butane, CH3 eclipsing CH3 (C2–C3)','butane에서 CH3끼리 가려졌을 때',3),([(2,3.8,'gauche')],'2-methylbutane staggered with two gauche contacts (C2–C3)','2-methylbutane의 엇갈린 형태에 gauche가 둘일 때',3),([(1,4,'H–H'),(1,6,'CH3–H'),(1,11,'CH3–CH3')],'2-methylbutane, one CH3–CH3 eclipsed (C2–C3)','2-methylbutane에서 CH3끼리 하나가 가려졌을 때',4),([(3,6,'CH3–H')],'2-methylbutane, every CH3 eclipsing H (C2–C3)','2-methylbutane에서 CH3 셋이 모두 H와 가려졌을 때',4),([(2,6,'CH3–H'),(1,11,'CH3–CH3')],'2,2-dimethylbutane or 2,3-dimethylbutane, one CH3–CH3 and two CH3–H eclipsed','2,3-dimethylbutane에서 CH3–CH3 하나, CH3–H 둘이 가려졌을 때',4),([(3,3.8,'gauche')],'2,3-dimethylbutane staggered with three gauche contacts','2,3-dimethylbutane의 엇갈린 형태에 gauche가 셋일 때',4),([(1,4,'H–H'),(2,11,'CH3–CH3')],'2,3-dimethylbutane, two CH3–CH3 pairs eclipsed','2,3-dimethylbutane에서 CH3–CH3 둘이 가려졌을 때',4)):
    econf('',c[0],f'Strain energy of {c[1]}?',f'{c[2]} 무리한 에너지는 몇 kJ/mol일까요?',c[3])
for a,b,w in((('gauche butane',3.8),('CH3–H eclipsed butane',16),'엇갈린 것은 gauche라도 가려진 것보다 편해요.'),(('anti butane',0),('gauche butane',3.8),'큰 두 가지가 가장 멀어요.'),(('CH3–H eclipsed butane',16),('CH3–CH3 eclipsed butane',19),'CH3끼리 가려지는 것이 가장 힘들어요.'),(('staggered ethane',0),('eclipsed ethane',12),'C–H 결합이 서로 비켜서 있어요.'),(('staggered propane',0),('eclipsed propane',14),'결합이 서로 비켜서 있어요.')):
    f.yn('Which conformation is lower in energy?','어느 형태가 더 편할까요(에너지가 낮을까요)?',[(a[0],),(b[0],None,f'{b[1]} kJ/mol만큼 무리해요.')],[w,f'{a[0]} {a[1]}, {b[0]} {b[1]} kJ/mol이에요.'],lv=2)
    f.num(f'Energy barrier from {a[0]} up to {b[0]}?',f'{a[0]}에서 {ro(b[0])} 가려면 몇 kJ/mol이 필요할까요?',round(b[1]-a[1],1),'kJ/mol',[f'{b[1]} − {a[1]} = {round(b[1]-a[1],1)} kJ/mol이에요.'],lv=2,tol=0.11)
AV={'F':0.5*2,'Cl':2.2,'Br':2.2,'OH':4.2,'CH3':7.6,'CH2CH3':8.0,'CH(CH3)2':9.2,'C(CH3)3':22.8,'C6H5':12.6}
AS={'F':'F','Cl':'Cl','Br':'Br','OH':'O','CH3':'C','CH2CH3':'CC','CH(CH3)2':'C(C)C','C(CH3)3':'C(C)(C)C','C6H5':'C9=CC=CC=C9'}
AV['F']=1.0
f=F('chair','의자형: 축과 적도',[(11,7),(11,3),(18,2),(18,3),(18,5),(18,1)])
for g,e in AV.items():
    f.num(f'How much strain does one axial {g} add on cyclohexane? (1,3-diaxial H–{g} = {e/2:g} kJ/mol each)',f'cyclohexane에서 축에 선 {g} 하나는 몇 kJ/mol만큼 무리할까요? H와 한 번 부딪칠 때 {e/2:g} kJ/mol이에요.',e,'kJ/mol',['축에 서면 같은 쪽의 축 H 둘과 부딪쳐요(1,3-diaxial).',f'2 × {e/2:g} = {e:g} kJ/mol이에요.'],lv=2,tol=0.05)
def pos(r,c):
    """자리 차이 r(1,2 1,3 1,4)와 cis/trans → 두 의자형의 (a,e) 짝"""
    up=(r%2==0)  # 1,3은 같은 방향 축끼리 cis
    same=(c=='cis')==up
    return [('ax','ax'),('eq','eq')] if same else [('ax','eq'),('eq','ax')]
KA={'ax':'축','eq':'적도'}
for r,rn in((1,'1,2'),(2,'1,3'),(3,'1,4')):
    for c in('cis','trans'):
        P=pos(r,c);same=P[0][0]==P[0][1]
        q=f'{c}-{rn}'
        f.ch(f'In {q}-disubstituted cyclohexane, how are the two groups placed on the chair?',f'{q} 두 치환 cyclohexane의 의자형에서 두 가지는 어떻게 놓일까요?',[(('Both axial or both equatorial','둘 다 축이거나 둘 다 적도') if same else ('One axial and one equatorial','하나는 축, 하나는 적도')),(('One axial and one equatorial','하나는 축, 하나는 적도','위아래와 축·적도를 다시 따져 보세요.') if same else ('Both axial or both equatorial','둘 다 축이거나 둘 다 적도','위아래와 축·적도를 다시 따져 보세요.')),('Always both axial','언제나 둘 다 축','뒤집으면 축은 적도로 바뀌어요.')],['축은 한 탄소 건널 때마다 위, 아래로 번갈아요.',f'{rn} 자리의 축은 {"같은" if r==2 else "반대"} 쪽이에요. {c}는 가지가 {"같은" if c=="cis" else "반대"} 쪽이라는 뜻이에요.','그래서 '+('둘 다 축 또는 둘 다 적도예요.' if same else '하나는 축, 하나는 적도예요.')],lv=4,h='1번에서 축이 위라면 옆 탄소의 축은 아래예요.')
        for A,B in itertools.combinations_with_replacement(['CH3','CH2CH3','CH(CH3)2','C(CH3)3','Cl','OH'],2):
            if f.r.random()>.8:continue
            e=[round((AV[A] if x=='ax' else 0)+(AV[B] if y=='ax' else 0),1) for x,y in P];lo=e.index(min(e))
            if r==1 or (r==2 and same):extra=1
            else:extra=0
            nmn=f'{c}-1-{A}-{r+1}-{B}'
            sm_=(f'C1({AS[A].replace("9","8")})C({AS[B]})CCCC1' if r==1 else f'C1({AS[A].replace("9","8")})CC({AS[B]})CCC1' if r==2 else f'C1({AS[A].replace("9","8")})CCC({AS[B]})CC1')
            if A!=B and e[0]!=e[1]:
                x,y=P[lo];o=[z for z in(('ax','ax'),('eq','eq'),('ax','eq'),('eq','ax')) if z!=(x,y)]
                f.ch(f'In the most stable chair of the {c}-{rn} isomer, where do {A} and {B} sit?',f'이 분자의 {c} 이성질체가 가장 편한 의자형일 때 {wa(A)} {en(B)} 어디에 있을까요?',[(f'{A} {"axial" if x=="ax" else "equatorial"}, {B} {"axial" if y=="ax" else "equatorial"}',f'{A} {KA[x]}, {B} {KA[y]}')]+[(f'{A} {"axial" if u=="ax" else "equatorial"}, {B} {"axial" if v=="ax" else "equatorial"}',f'{A} {KA[u]}, {B} {KA[v]}',(f'{c}-{rn}에서는 이렇게 놓일 수 없어요.' if (u,v) not in P else '뒤집은 의자형이에요. 큰 가지가 축에 서서 더 힘들어요.')) for u,v in o],[f'{c}-{rn}은 '+('둘 다 축이거나 둘 다 적도예요.' if same else '하나가 축이면 하나는 적도예요.'),'가지가 클수록 적도에 있어야 편해요.' if not same else '둘 다 적도에 있는 쪽이 편해요.',f'그래서 {A} {KA[x]}, {B} {KA[y]}예요.'],lv=4,m=sm_,key=[sm_,c,'w'],h='먼저 가능한 두 의자형을 적으세요.')
            if not extra:
                f.num(f'Energy difference between the two chairs of the {c}-{rn} isomer? (axial {A} = {AV[A]:g}'+(f', axial {B} = {AV[B]:g}' if A!=B else '')+' kJ/mol)',f'{c} 이성질체의 두 의자형은 에너지가 몇 kJ/mol 다를까요? 축에 선 {A} {AV[A]:g}'+(f', {B} {AV[B]:g}' if A!=B else '')+' kJ/mol이에요.',round(abs(e[0]-e[1]),1),'kJ/mol',[f'한쪽 의자형: {A} {KA[P[0][0]]}, {B} {KA[P[0][1]]} → {e[0]:g}',f'뒤집은 의자형: {A} {KA[P[1][0]]}, {B} {KA[P[1][1]]} → {e[1]:g}',f'차이는 {round(abs(e[0]-e[1]),1):g} kJ/mol이에요.'],lv=4,tol=0.11,m=sm_,key=[sm_,c,'e'])
f=F('ringst','고리의 무리',[(18,0),(18,4),(18,6)])
RS_=[(3,'cyclopropane',115,60),(4,'cyclobutane',110,90),(5,'cyclopentane',26,108),(6,'cyclohexane',0,120),(7,'cycloheptane',26,128.6),(8,'cyclooctane',40,135)]
for n,k,e,a in RS_:
    f.num(f'Interior angle of a flat regular {n}-membered ring?',f'납작한 정{"삼사오육칠팔"[n-3]}각형의 안쪽 각은 몇 도일까요?',a,'°',['안쪽 각 = (n−2)×180÷n이에요.',f'({n}−2)×180÷{n} = {a:g}°예요.','sp3의 109.5°에서 멀수록 각이 무리해요.'],lv=2,tol=0.1)
    if e:f.num(f'{k[0].upper()+k[1:]} has a total ring strain of {e} kJ/mol. How much is that per CH2?',f'{k}의 고리 무리는 모두 {e} kJ/mol이에요. CH2 하나에 얼마일까요?',round(e/n,1),'kJ/mol',[f'{e} ÷ {n} = {round(e/n,1):g} kJ/mol이에요.'],lv=2,tol=0.11)
for a,b in itertools.combinations(RS_,2):
    if abs(a[2]-b[2])<4:continue
    hi,lo=(a,b) if a[2]>b[2] else (b,a)
    f.yn('Which ring is more strained?','어느 고리가 더 무리하고 있을까요?',[(hi[1],),(lo[1],None,f'무리는 {lo[2]} kJ/mol뿐이에요.')],[f'{hi[1]} {hi[2]}, {lo[1]} {lo[2]} kJ/mol이에요.','작은 고리는 각이 좁고 결합이 가려져 힘들어요.' if hi[0]<5 else '6보다 큰 고리는 결합이 조금씩 가려져 힘들어요.'],lv=2)
for q,ko,a,w,L in(('Which decalin isomer cannot ring-flip?','고리를 뒤집을 수 없는 decalin은 무엇일까요?',('trans-decalin',),[('cis-decalin',None,'cis는 두 고리가 함께 뒤집힐 수 있어요.')],['trans-decalin은 고리를 잇는 결합이 모두 적도예요.','뒤집으면 축이 되는데, 반대로 뻗은 축 둘은 고리로 이을 수 없어요.']),('Which decalin isomer is more stable?','더 안정한 decalin은 무엇일까요?',('trans-decalin',),[('cis-decalin',None,'cis에는 gauche 부딪힘이 셋 있어 11 kJ/mol쯤 높아요.')],['trans는 서로 이은 결합이 모두 적도라 부딪힘이 없어요.']),('Steroids usually have which kind of ring fusion?','steroid의 고리는 보통 어떻게 붙어 있을까요?',('mostly trans','대부분 trans'),[('mostly cis','대부분 cis','cis면 판이 꺾여요. 대부분은 trans라 납작하고 단단해요.')],['trans로 붙은 고리는 뒤집히지 않아 모양이 단단해요.'])):
    f.yn(q,ko,[a]+w,L,lv=3)
# ───── 12·19·20 입체 ─────
def cip(s):
    m=M(s);Chem.AssignStereochemistry(m,True,True)
    from rdkit.Chem import rdCIPLabeler;rdCIPLabeler.AssignCIPLabels(m);return m,[(a.GetIdx(),a.GetProp('_CIPCode')) for a in m.GetAtoms() if a.HasProp('_CIPCode')]
PRI=[('Br','Br'),('Cl','Cl'),('OH','O'),('NH2','N'),('CH3','C'),('CH2CH3','CC'),('H',None),('SH','S'),('F','F'),('COOH','C(=O)O'),('CH2OH','CO'),('CHO','C=O'),('CH=CH2','C=C'),('CH(CH3)2','C(C)C'),('CH2Br','CBr'),('C6H5','c1ccccc1'),('OCH3','OC'),('CN','C#N'),('CH2Cl','CCl'),('C(CH3)3','C(C)(C)C'),('I','I'),('CH2NH2','CN'),('D','[2H]')]
f=F('cip','CIP 순위 매기기',[(12,1),(12,7),(20,1)])
ORD=['I','Br','Cl','SH','F','OCH3','OH','NH2','CH2Br','CH2Cl','COOH','CHO','CH2OH','CN','CH2NH2','C6H5','C(CH3)3','CH=CH2','CH(CH3)2','CH2CH3','CH3','D','H']
# RDKit으로 차례 확인
def higher(a,b):
    A,B=[dict(PRI)[x] for x in(a,b)]
    return ORD.index(a)<ORD.index(b)
WHY=lambda a,b:'바로 붙은 원자의 원자번호를 견줘요.' if dict(PRI)[a] and dict(PRI)[b] and dict(PRI)[a].strip('[]c')[:1].upper()!=dict(PRI)[b].strip('[]c')[:1].upper() or 'H' in(a,b) else '바로 붙은 원자가 같으니 그다음 원자들을 견줘요.'
for _ in range(60):
    g=f.r.sample(ORD,4);g.sort(key=ORD.index)
    if {'C6H5','C(CH3)3'}<=set(g) :pass
    if len(f.L)<56:f.rank('Rank these groups by CIP priority, highest first.','CIP 순위가 높은 것부터 누르세요.',g,['1순위','4순위'],['바로 붙은 원자의 원자번호가 클수록 높아요.','같으면 한 칸씩 더 나가 처음 달라지는 곳에서 정해요. 이중결합은 같은 원자가 둘 붙은 것으로 세요.',' > '.join(g)+'예요.'],lv=3,h='바로 붙은 원자부터 보세요.')
for a,b in(('CH2Br','C(CH3)3'),('CHO','CH2OH'),('CH=CH2','CH(CH3)2'),('COOH','CHO'),('CN','CH2NH2'),('CH2CH3','CH3'),('OH','NH2'),('Cl','SH'),('CH2Cl','COOH'),('CH(CH3)2','CH2CH3'),('D','H'),('OCH3','OH'),('F','OH'),('C6H5','CH=CH2'),('CH2OH','C(CH3)3'),('C(CH3)3','CH=CH2')):
    f.yn('Which group has higher CIP priority?','CIP 순위가 더 높은 것은 무엇일까요?',[(a,),(b,None,'첫 번째로 달라지는 곳에서 원자번호가 더 작아요.')],[WHY(a,b),{'CH2Br':'첫 탄소의 이웃이 (Br, H, H)와 (C, C, C)예요. 첫 자리에서 Br이 이겨요.','CHO':'C=O는 O가 둘 붙은 것으로 세요. (O, O, H)가 (O, H, H)를 이겨요.','CH=CH2':'C=C는 C가 둘 붙은 것으로 세요. (C, C, H)로 같으면 한 칸 더 나가서 정해요.','D':'같은 원소면 무거운 동위원소가 높아요.','CH2Cl':'(Cl, H, H)와 (O, O, O)예요. 첫 자리에서 Cl이 이겨요.','C6H5':'고리의 탄소는 (C, C, C)예요. CH=CH2는 (C, C, H)예요.','CH2OH':'(O, H, H)와 (C, C, C)예요. 첫 자리에서 O가 이겨요.','C(CH3)3':'(C, C, C)와 (C, C, H)예요.'}.get(a,'원자번호나 처음 달라지는 곳을 견주면 이쪽이 높아요.')],lv=3)
RSX=['CC[C@H](C)O','CC[C@H](C)Br','C[C@H](N)C(=O)O','O[C@H](C)C1=CC=CC=C1','CC(C)[C@H](C)O','ClC[C@H](C)O','C[C@H](O)C(=O)O','CC[C@H](C)Cl','C[C@H](Br)CC1=CC=CC=C1','C=C[C@H](C)O','N#C[C@H](C)O','C[C@H](F)C(=O)O','CC[C@](C)(O)C=C','OC[C@H](N)C(=O)O','CC(C)C[C@H](N)C(=O)O','C[C@H](S)CC','COC[C@H](C)O','CC[C@@H](N)C1=CC=CC=C1','CC[C@H](CO)Br','C[C@H](Cl)C=O','CC(C)[C@H](C)Br','CCC[C@H](C)N','C[C@H](O)CC=C','OC[C@H](C)Br','C[C@H](C#N)CC','CC[C@H](C)C(=O)O','C[C@H](O)C=O','C[C@H](Br)C(=O)O','CC[C@H](F)C','C[C@H](CO)CC','C[C@H](CC=O)O','CCC[C@H](O)CC','N[C@H](C)CC=C','C[C@H](OC)CC','C[C@H](C1CCCCC1)O','C[C@H](CCl)CC','CC(C)(C)[C@H](C)O','C[C@H](SC)CC','OC(=O)C[C@H](C)O','C#C[C@H](C)O','CC[C@@](C)(Br)CO','C[C@@](O)(CC)C=O','C[C@H](I)CC']
f=F('rs','R과 S 정하기',[(12,2),(12,6),(12,0),(12,4)])
for s in RSX:
    for z in(s,flip_(s) if 0 else s.replace('@@','!').replace('@','@@').replace('!','@')):
        m,c=cip(z);assert len(c)==1,(z,c);i,k=c[0]
        a=m.GetAtomWithIdx(i);
        nb=[(n.GetSymbol()) for n in a.GetNeighbors()]
        f.yn('Is this stereocenter R or S?','이 중심은 R일까요, S일까요?',[(k,),('S' if k=='R' else 'R',None,'돌아가는 방향이 반대예요. 4순위가 앞을 보면 뒤집어 읽어야 해요.')],['중심에 붙은 넷에 순위를 매겨요. 원자번호가 큰 것이 1순위예요.','4순위(대개 H)를 뒤로 보내고 1 → 2 → 3으로 돌려요.',f'{"시계" if k=="R" else "반시계"} 방향이라 {k}예요.'],lv=3 if a.GetTotalNumHs() else 4,m=z,h='H가 뒤(점선)에 있으면 보이는 대로, 앞(쐐기)에 있으면 반대로 읽어요.')
CC_=['CC(O)CC','CCC(C)CC','CC(Br)CCC','CC(O)C(C)O','CC1CCCCC1','CC1CCCC(C)C1','NC(C)C(=O)O','CC(C)CO','CCC(O)C(C)C','OC1CCCC1C','CC(Cl)C(Cl)C','CC(O)CC(C)=O','OCC(O)CO','CC1CC(O)CCC1','CC(C)C1CCC(C)CC1O','ClC(Br)C','CCCC(CC)C','OC(C1=CC=CC=C1)C','BrC1CCC(Br)CC1','CC(C(=O)O)C1=CC=C(CC(C)C)C=C1','OCC(O)C(O)C(O)C=O','CC(N)C(O)C','CCC(CC)CC','O=C1CCCC1C','CCC(O)CC','CC(C)C(C)O','CC(O)C(=O)O','CC(C)CC(N)C(=O)O','OC1CCCCC1O','CC1CCC(=O)C1','CC(O)C1CCCCC1','ClCC(Cl)C','CC(C)CC(C)C','CCCC(C)O','CC1CC1','CC1CC1C','OC1CCCC1','NC(CC1=CC=CC=C1)C(=O)O','CC(Br)CC(Br)C','C=CC(C)O','C=CC(O)C=C','CC(C)(O)C(C)O','CC1(C)CCCC(O)C1','CC(F)C(F)C','CNC(C)C(O)C1=CC=CC=C1','CC1=CCC(C(C)=C)CC1','OC(C(O)C(=O)O)C(=O)O','CC(CC)C(C)CC']
f=F('center','chiral center 세기',[(12,5),(12,4),(12,3),(12,8)])
for s in CC_:
    m=M(s);c=[i for i,_ in Chem.FindMolChiralCenters(m,includeUnassigned=True,useLegacyImplementation=False)]
    # 고리의 pseudo 중심은 뺌
    real=[]
    for i in c:
        a=m.GetAtomWithIdx(i);rk=list(Chem.CanonicalRankAtoms(m,breakTies=False));n=[rk[x.GetIdx()] for x in a.GetNeighbors()]
        if len(set(n))==len(n):real.append(i)
    n=len(real)
    f.num('How many chiral centers are in this molecule?','이 분자에는 chiral center가 몇 개 있을까요?',n,'',['서로 다른 넷이 붙은 sp3 탄소를 찾아요. CH2, CH3, C=C의 탄소는 빼요.','고리에서는 양쪽 길이 다른지도 보세요.' if m.GetRingInfo().NumRings() else '사슬 전체를 하나의 가지로 견줘요.',f'그런 탄소는 {n}개예요.'],lv=3,m=s)
    if n:f.tap('Tap ALL chiral centers.' if n>1 else 'Tap the chiral center.','chiral center를 모두 누르세요.' if n>1 else 'chiral center를 누르세요.',s,real,{'*':'이 원자에는 똑같은 것이 둘 이상 붙어 있거나 sp3가 아니에요.'},['넷이 모두 다른 탄소를 찾아요.',f'이 분자에는 {n}개 있어요.'],lv=3,need='all' if n>1 else 'any')
f=F('stcount','입체 이성질체 수',[(12,8),(19,2),(19,6),(20,4)])
for s in ['CC(O)CC','CC(O)C(O)C','CC(O)C(O)CC','CC(Cl)C(Cl)C','OC(=O)C(O)C(O)C(=O)O','CC(Br)C(C)CC','CC1CCCCC1C','CC1CCC(C)CC1','CC1CCCC(C)C1','CC=CC(C)O','CC=CC','CC(O)CC(C)O','OCC(O)C(O)C=O','CC1CC1C','CC(N)C(=O)O','CC=CC=CC','CC(Br)C(Br)CC','OC1CCCC1O','CC1CCCC1O','OCC(O)C(O)CO','CCC(C)C=CC']:
    I=list(EnumerateStereoisomers(M(s)));S_=sorted({Chem.MolToSmiles(x) for x in I});n=len(S_);k=len(Chem.FindMolChiralCenters(M(s),includeUnassigned=True,useLegacyImplementation=False));d=len([1 for b in Chem.FindPotentialStereo(M(s)) if 'Bond' in str(b.type)]);
    meso=sum(1 for x in S_ if can(x.replace('@@','!').replace('@','@@').replace('!','@'))==can(x) and '@' in x)
    f.num('How many stereoisomers exist in total?','입체 이성질체는 모두 몇 개일까요?',n,'',[f'중심이 {k}개'+(f', cis/trans가 갈리는 C=C가 {d}개' if d else '')+f'라 많아야 2^{k+d} = {2**(k+d)}개예요.',(f'거울면이 있어 겹치는 것이 있으니 {n}개예요.' if n<2**(k+d) else f'겹치는 것이 없어 {n}개 모두 달라요.')],lv=4,m=s,h='2ⁿ에서 겹치는 meso를 빼요.')
f=F('rel','거울상, 부분입체, 같은 것',[(12,3),(12,8),(19,6),(19,2),(18,1)])
RL=['CC[C@H](C)O','C[C@H](O)[C@H](O)C','C[C@H](O)[C@@H](O)C','C[C@H](O)[C@H](Cl)C','C[C@@H](O)[C@H](Cl)C','C[C@H]1CCCC[C@H]1C','C[C@H]1CCCC[C@@H]1C','C[C@H]1CC[C@H](C)CC1','C[C@H](Br)[C@H](Br)CC','C[C@@H](Br)[C@H](Br)CC','C[C@H](N)C(=O)O','OC[C@H](O)C=O','C[C@H]1CCC[C@H]1O','C[C@H]1CCC[C@@H]1O','OC(=O)[C@H](O)[C@@H](O)C(=O)O','C/C=C/C','C/C=C\\C']
inv=lambda s:s.replace('@@','!').replace('@','@@').replace('!','@')
def relq(a,b):
    A,B=can(a),can(b)
    if can(a,False)!=can(b,False):return 'const'
    if A==B:return 'same'
    if can(inv(a))==B:return 'en'
    return 'dia'
RT_={'en':('Enantiomers','거울상 이성질체'),'dia':('Diastereomers','부분입체 이성질체'),'same':('The same compound','같은 분자'),'const':('Constitutional isomers','구조 이성질체')}
RWY={'en':'모든 중심이 뒤집혀야 거울상이에요.','dia':'일부 중심만 다를 때예요.','same':'모든 중심이 같거나 meso일 때예요.','const':'원자가 이어진 차례는 똑같아요.'}
def two(a,b):
    r=relq(a,b)
    L=['두 분자의 중심마다 R과 S를 매겨 견줘요.' if '@' in a else 'C=C의 큰 가지가 같은 쪽인지 봐요.',{'en':'모든 중심이 서로 반대예요. 겹치지 않는 거울상이에요.','dia':'다른 곳이 일부뿐이에요. 거울상이 아닌 입체 이성질체예요.','same':'돌리면 겹쳐요. '+('안에 거울면이 있는 meso 화합물이에요.' if can(inv(a))==can(a) and '@' in a else '같은 분자예요.'),'const':''}[r]]
    f.ch('How are these two compounds related?','두 분자는 어떤 사이일까요?',[RT_[r]]+[(*RT_[k],RWY[k]) for k in RT_ if k!=r],L,lv=4,pair=[kek(a),kek(b)],h='중심마다 R, S를 매겨 견주세요.')
for a in RL:
    if '@' in a:two(a,inv(a))
    for b in RL:
        if a<b and can(a,False)==can(b,False):two(a,b);two(a,inv(b)) if '@' in b else None
for a in('C[C@H](O)CC','C[C@H](N)C(=O)O','OC[C@H](O)C=O'):two(a,can(a)+'') if 0 else None
f=F('meso','meso 알아보기',[(19,6),(19,2)])
for s in ['C[C@H](O)[C@@H](O)C','C[C@H](O)[C@H](O)C','OC(=O)[C@H](O)[C@@H](O)C(=O)O','OC(=O)[C@H](O)[C@H](O)C(=O)O','C[C@H]1CCCC[C@@H]1C','C[C@H]1CCCC[C@H]1C','C[C@H]1CCC[C@@H](C)C1','C[C@H]1CCC[C@H](C)C1','C[C@H](Br)[C@@H](Br)CC','O[C@H]1CCC[C@@H]1O','O[C@H]1CCC[C@H]1O','C[C@H](Cl)C[C@@H](C)Cl','C[C@H](Cl)C[C@H](C)Cl','C[C@H]1C[C@@H]1C','CC[C@H](Br)[C@@H](Br)CC','CC[C@H](Br)[C@H](Br)CC','C[C@H](O)[C@H](N)C']:
    y=can(inv(s))==can(s)
    f.yn('Is this compound meso?','이 분자는 meso일까요?',[('Yes, it is achiral overall','네, meso예요') if y else ('No, it is chiral','아니요, chiral해요'),('No, it is chiral','아니요, chiral해요','가운데에 거울면이 있어 두 중심이 서로 지워요.') if y else ('Yes, it is achiral overall','네, meso예요','어떻게 돌려도 안에 거울면이 생기지 않아요.')],['두 중심에 똑같은 넷이 붙어 있나요?','그렇다면 한쪽이 R, 다른 쪽이 S일 때 거울면이 생겨요.' ,'이 분자는 '+('R과 S라 서로 지워요. 빛을 돌리지 않아요.' if y else '거울면이 없어 빛을 돌려요.')],lv=3,m=s)
f=F('rot','광회전 계산',[(19,5),(19,1),(19,0),(19,4)])
for sp_,c,l in((+13.5,0.20,1),(-66,0.10,2),(+120,0.05,1),(-24.5,0.40,1),(+52.7,0.10,1),(-92,0.25,2),(+3.8,0.50,1),(-150,0.02,1),(+23.1,0.30,2),(-8.4,0.25,1),(+36,0.15,2),(-112,0.05,2),(+66.5,0.10,1),(-20,0.35,1),(+158,0.01,1),(-39,0.20,2),(+5.8,0.50,2),(+88,0.05,1)):
    a=round(sp_*c*l,2);A=lambda x:('+' if x>0 else '')+num(x)
    f.num(f'A sample (c = {c:g} g/mL, l = {l} dm) rotates light by {A(a)}°. What is [α]?',f'농도 {c:g} g/mL, 관 길이 {l} dm인 용액이 빛을 {A(a)}° 돌려요. [α]는 얼마일까요?',sp_,'°',['[α] = α ÷ (l × c)예요.',f'{A(a)} ÷ ({l} × {c:g}) = {A(sp_)}예요.'],lv=3,tol=abs(sp_)*.012)
    f.num(f'[α] = {A(sp_)}°. What rotation does a {c:g} g/mL solution show in a {l} dm tube?',f'[α]가 {A(sp_)}°예요. 농도 {c:g} g/mL, 관 길이 {l} dm이면 몇 도 돌아갈까요?',a,'°',['α = [α] × l × c예요.',f'{A(sp_)} × {l} × {c:g} = {A(a)}°예요.'],lv=3,tol=max(.02,abs(a)*.012))
for mx,ee in((+20,60),(-40,50),(+13.5,80),(-66,25),(+100,72),(-24,75),(+52,50),(-150,90),(+30,40),(+66,30),(-12,75),(+88,25),(-39,60),(+158,50),(-8,50),(+36,95),(-112,20)):
    o=round(mx*ee/100,2)
    f.num(f'The pure enantiomer has [α] = {A(mx)}°. A mixture shows {A(o)}°. What is its ee?',f'순수한 거울상의 [α]는 {A(mx)}°예요. 섞인 시료는 {A(o)}°예요. ee는 몇 %일까요?',ee,'%',['ee = (시료의 회전 ÷ 순수한 것의 회전) × 100이에요.',f'{A(o)} ÷ {A(mx)} × 100 = {ee}%예요.'],lv=3,tol=1)
    f.num(f'A mixture has {ee}% ee of the R isomer. What percent of it is R?',f'R이 {ee}% ee인 시료예요. 전체에서 R은 몇 %일까요?',50+ee/2,'%',[f'{ee}%는 R만 남는 몫이고, 나머지 {100-ee}%는 반반 섞여 있어요.',f'{ee} + {100-ee}÷2 = {50+ee/2:g}%예요.'],lv=4,tol=.6)
# E/Z
EZ=['C/C=C/CC','C/C=C\\CC','C/C(Cl)=C/C','C/C(Cl)=C\\C','CC/C(C)=C/C','CC/C(C)=C\\C','Cl/C=C/Br','Cl/C=C\\Br','C/C(Br)=C(/C)CC','C/C(Br)=C(\\C)CC','C/C=C/C(=O)O','C/C=C\\C(=O)O','OC/C(C)=C/C','OC/C(C)=C\\C','C/C(F)=C(/Cl)CC','C/C(F)=C(\\Cl)CC','C/C(C1=CC=CC=C1)=C/C','C/C(C1=CC=CC=C1)=C\\C','BrC/C=C/C','BrC/C=C\\C','C/C(C#N)=C/CC','C/C(C#N)=C\\CC','C/C(C(C)C)=C/C','C/C(C(C)C)=C\\C']
f=F('ez','E와 Z 정하기',[(20,1),(20,4)])
from rdkit.Chem import rdCIPLabeler
for s in EZ:
    m=M(s);rdCIPLabeler.AssignCIPLabels(m);k=[b.GetProp('_CIPCode') for b in m.GetBonds() if b.HasProp('_CIPCode')];assert len(k)==1,(s,k);k=k[0]
    f.yn('Is this alkene E or Z?','이 alkene은 E일까요, Z일까요?',[(k,),('Z' if k=='E' else 'E',None,'높은 순위 둘이 '+('같은' if k=='E' else '반대')+' 쪽에 있을 때예요.')],['C=C의 탄소마다 붙은 둘에 CIP 순위를 매겨요.',f'높은 순위끼리 {"반대" if k=="E" else "같은"} 쪽에 있어요.',f'{"반대쪽이면 E" if k=="E" else "같은 쪽이면 Z"}예요.'],lv=3,m=s,h='탄소마다 순위가 높은 쪽에 동그라미를 치세요.')
f=F('alkst','alkene의 안정성',[(20,2),(20,3),(20,5),(15,5)])
AKS=[('C=C',0),('C=CC',1),('C=CCC',1),('CC(C)=C',2),('C/C=C/C',2.2),('C/C=C\\C',2.0),('CC=C(C)C',3),('CC(C)=C(C)C',4),('CC1=CCCCC1',3),('C=C1CCCCC1',2),('C1=CCCCC1',2),('CC1=C(C)CCCC1',4),('C=CC1CCCCC1',1),('CC=C1CCCCC1',3)]
sub=lambda s:(lambda m:sum(n.GetSymbol()=='C' for i in m.GetSubstructMatch(Chem.MolFromSmarts('[CX3]=[CX3]')) for n in m.GetAtomWithIdx(i).GetNeighbors())-2)(M(s))
for a,b in itertools.combinations(AKS,2):
    if abs(a[1]-b[1])<.15 or f.r.random()>.8:continue
    hi,lo=(a,b) if a[1]>b[1] else (b,a)
    ct=sub(hi[0])==sub(lo[0])
    f.yn('Which alkene is more stable?','더 안정한 alkene은 어느 것일까요?',[('§'+hi[0],),('§'+lo[0],None,'가지 둘이 같은 쪽에서 부딪혀요.' if ct else f'C=C에 붙은 탄소가 {sub(lo[0])}개뿐이에요.')],['C=C의 두 탄소에 직접 붙은 탄소 가지를 세요.','수가 같으면 trans가 cis보다 편해요.' if ct else f'{sub(hi[0])}개와 {sub(lo[0])}개예요. 많을수록 안정해요.'],lv=2)
    f.yn('Which alkene releases MORE heat when H2 adds?','H2가 붙을 때 열을 더 많이 내는 alkene은 어느 것일까요?',[('§'+lo[0],),('§'+hi[0],None,'이미 안정해서 내놓을 열이 적어요.')],['처음에 불안정할수록 내려가면서 열을 많이 내요.','가지가 적은 쪽(또는 cis)이 덜 안정하니 열이 더 많이 나요.'],lv=4) if f.r.random()<.4 else None
