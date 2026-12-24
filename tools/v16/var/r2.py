from r1 import *
# ───── 25·26·31 radical, halide, alcohol ─────
Rn('nbs','NBS: 옆자리에 Br',[(25,2),(25,6),(33,4)],'NBS, light',lambda S:rxo('[CX4;H1,H2,H3:1][c:2]>>[C:1](Br)[c:2]',S),['CC1=CC=CC=C1','CCC1=CC=CC=C1','CC1=CC=C(Cl)C=C1','CC1=CC=C(OC)C=C1','CC(C)C1=CC=CC=C1','CC1=CC=C(C(C)(C)C)C=C1','C1CC2=CC=CC=C2C1','CC1=CC=CC(F)=C1'],[(lambda S:rxo('[cH:1]>>[c:1]Br',S),'고리에 Br을 붙이려면 FeBr3가 필요해요.'),(lambda S:rxo('[CX4;H2,H3:1][c:2]>>[C:1](Br)(Br)[c:2]',S),'Br은 하나만 들어가요.'),(lambda S:rxo('[CH3:3][CX4:1][c:2]>>[C:3](Br)[C:1][c:2]',S),'고리에서 한 칸 먼 탄소예요. 그 radical은 고리의 도움을 받지 못해요.'),(lambda S:rxo('[CX4;H1,H2,H3:1][c:2]>>[C:1](O)[c:2]',S),'O를 줄 시약이 없어요.')],
 [('Br2, FeBr3','Br이 benzene 고리에 붙어요.'),('HBr','고리와 CH3에는 반응하지 않아요.'),('KMnO4, heat','곁가지가 COOH로 산화돼요.'),('NaBr, H2O','반응하지 않아요.')],
 ['빛이 Br radical을 만들고, 이 radical이 가장 떼기 쉬운 H를 떼어요.','benzene 바로 옆 탄소(benzyl)의 H예요. radical이 고리로 퍼져 안정해요.','그 자리에 Br이 하나 들어가요.'],h='H를 뗀 뒤 가장 안정한 radical은 어디일까요?')
def rbr(S):
    m=M(S);b=max((degC(m,a.GetIdx()),-a.GetIdx()) for a in m.GetAtoms() if a.GetSymbol()=='C' and a.GetTotalNumHs()>0);w=Chem.RWMol(m);x=w.AddAtom(Chem.Atom('Br'));w.AddBond(-b[1],x,Chem.BondType.SINGLE);q=w.GetMol();Chem.SanitizeMol(q);return Chem.MolToSmiles(q)
def atdeg(k,X='Br'):
    def f(S):
        m=M(S)
        for a in m.GetAtoms():
            if a.GetSymbol()=='C' and a.GetTotalNumHs()>0 and degC(m,a.GetIdx())==k:
                w=Chem.RWMol(m);x=w.AddAtom(Chem.Atom(X));w.AddBond(a.GetIdx(),x,Chem.BondType.SINGLE);q=w.GetMol();Chem.SanitizeMol(q);return Chem.MolToSmiles(q)
    return f
Rn('radbr','alkane의 bromination',[(25,2),(25,6)],'Br2, light',rbr,['CC(C)C','CC(C)CC','CC1CCCCC1','CC1CCCC1','CC(C)CC(C)(C)C','CC1CCC1','CCC(CC)CC'],[(atdeg(1),'1차 H가 바뀐 그림이에요. Br은 까다로워 여기를 거의 고르지 않아요.'),(atdeg(2),'2차 H가 바뀐 그림이에요. 3차 자리가 훨씬 빨라요.'),(lambda S:atdeg(3)(atdeg(3)(S)) if atdeg(3)(S) else None,'Br은 하나만 들어가요.'),(lambda S:atdeg(3,'O')(S),'O를 줄 시약이 없어요.')],
 [('HBr','alkane은 산과 반응하지 않아요.'),('Br2, dark','빛이나 열이 없으면 radical이 생기지 않아요.'),('NaBr, H2O','반응하지 않아요.')],
 ['빛이 Br2를 Br radical 둘로 쪼개요.','Br radical은 까다로워서 가장 안정한 radical이 생기는 H를 골라요.','3차 탄소의 H가 떨어지고 그 자리에 Br이 붙어요.'],h='1차, 2차, 3차 H를 나눠 보세요.')
def oh(X):return f'[CX4:1][OX2H]>>[C:1]{X}'
O1=['CCCCO','CC(C)CO','OCC1=CC=CC=C1','OCC1CCCCC1','CCCO','CCC(C)O','OC1CCCCC1','CC(C)CCO']
Rn('pbr3','alcohol을 bromide로',[(26,4),(26,0)],'PBr3',oh('Br'),O1,[(oh('P(Br)Br'),'P는 산소를 데리고 떠나요. 분자에 남지 않아요.'),(oh(''),'OH가 H로 바뀐 그림이에요. 들어온 Br이 없어요.'),(lambda S:rxo('[CX4;H1,H2:2][CX4:1][OX2H]>>[C:2]=[C:1]',S),'PBr3에서는 제거가 아니라 치환이 일어나요.'),(lambda S:rxo('[CX4:1][OX2H]>>[C:1]OBr',S),'O–H가 아니라 C–O가 끊어져요.')],
 [('NaBr, H2O','OH⁻는 나쁜 이탈기라 Br⁻만으로는 밀어내지 못해요.'),('SOCl2, pyridine','Br이 아니라 Cl이 붙어요.'),('Br2, CH2Cl2','C=C에 붙는 시약이에요.'),('TsCl, pyridine','OH가 OTs로 바뀌어요.')],
 ['alcohol의 O가 P를 쳐서 OH가 좋은 이탈기로 바뀌어요.','Br⁻가 뒤에서 탄소를 쳐요. SN2예요.','OH 자리에 Br이 들어가요. 탄소 뼈대는 그대로예요.'])
Rn('socl2','alcohol을 chloride로',[(26,4),(26,0)],'SOCl2, pyridine',oh('Cl'),O1,[(oh('S(=O)Cl'),'S는 SO2로 날아가요. 분자에 남지 않아요.'),(oh(''),'들어온 Cl이 없어요.'),(lambda S:rxo('[CX4;H1,H2:2][CX4:1][OX2H]>>[C:2]=[C:1]',S),'제거가 아니라 치환이 일어나요.')],
 [('NaCl, H2O','OH⁻는 나쁜 이탈기라 Cl⁻만으로는 밀어내지 못해요.'),('PBr3','Br이 붙어요.'),('Cl2, light','C–H에 Cl이 들어가요.'),('TsCl, pyridine','OH가 OTs로 바뀌어요.')],
 ['O가 S를 쳐서 OH가 좋은 이탈기로 바뀌어요.','Cl⁻가 뒤에서 탄소를 쳐서 밀어내요.','SO2와 HCl이 기체로 날아가 되돌아가지 않아요.'])
Rn('tscl','OH를 tosylate로',[(26,0),(31,4)],'TsCl, pyridine',oh('OS(=O)(=O)C1=CC=C(C)C=C1'),O1[:7],[(oh('Cl'),'Cl은 이 반응에서 탄소에 붙지 않아요. S가 O에 붙어요.'),(oh('S(=O)(=O)C1=CC=C(C)C=C1'),'O가 남아야 해요. 끊기는 것은 O–H예요.'),(lambda S:rxo('[CX4;H1,H2:2][CX4:1][OX2H]>>[C:2]=[C:1]',S),'pyridine은 약한 염기라 제거를 일으키지 않아요.')],
 [('SOCl2, pyridine','OH가 Cl로 바뀌어요.'),('PBr3','OH가 Br로 바뀌어요.'),('H2SO4, heat','물이 빠져 alkene이 돼요.')],
 ['alcohol의 O가 TsCl의 S를 치고 Cl이 떠나요.','C–O 결합은 끊기지 않아 탄소의 입체가 그대로예요.','OTs는 아주 좋은 이탈기라 다음 단계에서 쉽게 떠나요.'])
A1=['CCCCO','CC(C)CO','OCC1=CC=CC=C1','OCC1CCCCC1','CCCCCO','OCCC1=CC=CC=C1','CC(C)CCO']
A2=['CCC(C)O','OC1CCCCC1','CC(O)C1=CC=CC=C1','CCCC(C)O','CC(C)C(C)O','OC1CCCC1']
CA='[CX4;H2:1][OX2H]>>[C:1]=O';CO2='[CX4;H2:1][OX2H]>>[C:1](=O)O'
Rn('pcc','PCC: aldehyde에서 멈추기',[(31,5),(38,0)],'PCC, CH2Cl2',CA,A1,[(CO2,'PCC에는 물이 없어 aldehyde에서 멈춰요.'),(oh('Cl'),'PCC는 산화제예요. Cl을 붙이지 않아요.'),(lambda S:rxo('[CX4;H1,H2:2][CX4:1][OX2H]>>[C:2]=[C:1]',S),'물이 빠진 그림이에요. 산화가 아니에요.')],
 [('Na2Cr2O7, H2SO4, H2O','carboxylic acid까지 가요.'),('LiAlH4','환원제예요. 방향이 반대예요.'),('H2SO4, heat','물이 빠져 alkene이 돼요.'),('KMnO4, H2O','carboxylic acid까지 가요.')],
 ['OH가 달린 탄소에 H가 둘 있는 1차 alcohol이에요.','PCC는 물이 없는 용매에서 써서 한 걸음만 산화해요.','C–H 하나와 O–H가 사라지고 C=O가 생겨 aldehyde가 돼요.'],h='OH가 달린 탄소의 H를 세요.')
Rn('cr6','chromic acid: 끝까지',[(31,5),(40,3)],'Na2Cr2O7, H2SO4, H2O',CO2,A1,[(CA,'물이 있으면 aldehyde에서 멈추지 않고 더 산화돼요.'),('[CX4;H2:1][OX2H]>>[C:1](=O)OS(=O)(=O)O','황산은 분자에 붙지 않아요.'),(lambda S:rxo('[CX4;H1,H2:2][CX4:1][OX2H]>>[C:2]=[C:1]',S),'물이 빠진 그림이에요. 산화가 아니에요.')],
 [('PCC, CH2Cl2','aldehyde에서 멈춰요.'),('NaBH4','환원제예요.'),('PBr3','OH가 Br로 바뀌어요.')],
 ['OH가 달린 탄소에 H가 둘 있는 1차 alcohol이에요.','먼저 aldehyde가 되고, 물이 붙은 형태가 한 번 더 산화돼요.','H가 다 없어질 때까지 가서 carboxylic acid가 돼요.'])
Rn('ox2','2차 alcohol의 산화',[(31,5),(38,0)],'Na2Cr2O7, H2SO4, H2O','[CX4;H1:1][OX2H]>>[C:1]=O',A2,[(lambda S:dehy(S),'물이 빠진 그림이에요. 산화가 아니에요.'),(lambda S:rxo('[CH3:3][CX4;H1:1]([#6:2])[OX2H]>>O[C:1](=O)[#6:2]',S),'C–C 결합은 끊어지지 않아요.'),(oh(''),'OH가 사라졌어요. 산화는 C=O를 만들어요.'),(lambda S:rxo('[CX4;H1:1][OX2H]>>[C:1](O)O',S),'한 탄소에 OH 둘이면 물이 빠져 C=O가 돼요.')],
 [('NaBH4','ketone을 alcohol로 되돌리는 환원제예요.'),('H2SO4, heat','물이 빠져 alkene이 돼요.'),('H2, Pd/C','산화와 반대 방향이에요.'),('PBr3','OH가 Br로 바뀌어요.')],
 ['OH가 달린 탄소에 H가 하나 있는 2차 alcohol이에요.','그 H와 O–H가 사라지며 C=O가 생겨요.','남은 H가 없어 ketone에서 멈춰요. PCC를 써도 같은 결과예요.'])
Rn('will','Williamson ether 합성',[(31,6),(31,2)],'1) NaH; 2) CH3I','[OX2H:1]>>[O:1]C',O1+['OC1=CC=CC=C1','CC(C)O'],[('[#6:2][OX2H:1]>>[#6:2]C','O가 사라졌어요. O가 CH3I의 탄소를 쳐요.'),('[#6:2][OX2H:1]>>[#6:2]I','I⁻는 떠나는 쪽이에요.'),('[OX2H:1]>>[O:1]CC','붙는 탄소는 CH3I의 하나뿐이에요.')],
 [('CH3OH, H2SO4, heat','서로 다른 ether가 섞여 나와요.'),('CH3MgBr, ether','R⁻가 O–H의 H를 받아 methane이 돼요.'),('PBr3','OH가 Br로 바뀌어요.'),('1) TsCl, pyridine; 2) CH3I','OTs에는 CH3I를 칠 전자쌍이 없어요.')],
 ['NaH의 H⁻가 O–H의 H를 떼어 alkoxide를 만들어요.','alkoxide의 O가 CH3I를 SN2로 쳐요.','I⁻가 떠나고 C–O–CH3가 생겨 ether가 돼요.'])
def ep(S,a,b,ac):
    m=M(S);r=rx(f'[C;R:1]1[C;R:2]O1>>[C:1]({a})[C:2]({b})' if a else '',S);O=[]
    for x,y in((0,1),(0,2),(1,2)):
        p=(f'[CX4;H{x}:1]1[CX4;H{y}:2]O1>>[C:1]({a})[C:2]({b})',) if ac else (f'[CX4;H{x}:1]1[CX4;H{y}:2]O1>>[C:1]({b})[C:2]({a})',)
        z=rx(p[0],S)
        if z:return can(z[0],False)
EP=['CC1CO1','CC1(C)CO1','CCC1CO1','C1CCC2(CC1)CO2','CC12CCCCC1O2','CC1OC1(C)C','C1OC1CC1=CC=CC=C1']
Rn('epob','epoxide: 염기로 열기',[(31,6),(31,3)],'CH3ONa, CH3OH',lambda S:ep(S,'OC','O',0),EP,[(lambda S:ep(S,'OC','O',1),'산성 조건의 결과예요. 센 친핵체는 덜 막힌 탄소를 쳐요.'),(lambda S:ep(S,'O','O',0),'OH가 둘이에요. 물이 아니라 CH3O⁻가 쳤어요.'),(lambda S:ep(S,'CO','O',0),'C가 아니라 O가 탄소를 쳐요.')],
 [('CH3OH, H2SO4','산이 있으면 더 치환된 탄소에 OCH3가 붙어요.'),('H2O, H2SO4','OH가 둘 붙어요.'),('CH3MgBr, ether; then H3O+','CH3가 탄소로 붙어요.'),('NaBH4','보통 조건에서 epoxide를 열지 못해요.')],
 ['산이 없으니 센 친핵체 CH3O⁻가 직접 쳐요. SN2예요.','삼각 고리의 두 탄소 중 덜 막힌 쪽을 쳐요.','C–O가 끊어져 O⁻가 되고, H⁺를 받아 옆 탄소에 OH가 남아요.'],lv=4,h='산성인지 염기성인지 먼저 보세요.')
Rn('epoa','epoxide: 산으로 열기',[(31,6),(31,3)],'CH3OH, H2SO4',lambda S:ep(S,'OC','O',1),[e for e in EP if e not in('CC1CO1','CCC1CO1','C1OC1CC1=CC=CC=C1')]+['CC1(CO1)C1=CC=CC=C1','CCC1(C)CO1'],[(lambda S:ep(S,'OC','O',0),'염기성 조건의 결과예요. 산이 있으면 + 전하가 많이 실린 쪽을 쳐요.'),(lambda S:ep(S,'O','O',0),'물이 아니라 CH3OH가 쳤어요.'),(lambda S:ep(S,'CO','O',1),'C가 아니라 O가 탄소를 쳐요.')],
 [('CH3ONa, CH3OH','센 친핵체가 덜 막힌 탄소를 쳐요. OCH3 자리가 반대예요.'),('H2O, H2SO4','OH가 둘 붙어요.'),('CH3MgBr, ether; then H3O+','CH3가 탄소로 붙어요.')],
 ['산이 epoxide의 O에 H⁺를 달아 C–O가 느슨해져요.','+ 전하는 더 치환된 탄소(3차)에 더 실려요.','CH3OH가 그 탄소를 뒤에서 쳐요. OH는 덜 치환된 탄소에 남아요.'],lv=5,h='산성이면 + 전하가 어디에 실리는지 보세요.')
Rn('hbreth','ether를 HBr로 끊기',[(31,6),(37,4)],'HBr (excess), heat',lambda S:rx1('[CX4:1][O:2][CX4:3]>>[C:1]Br.Br[C:3]',S) if not hasc(S,'c') else rxo('[c:1][O:2][CX4:3]>>[c:1][O:2].Br[C:3]',S),['CCOCC','CCCOC','COC1=CC=CC=C1','CCOC1=CC=CC=C1','CC(C)OC','CCCOC1=CC=CC=C1','COC1=CC=C(C)C=C1','CCCCOC'],[(lambda S:rxo('[c:1][O:2][CX4:3]>>[c:1]Br.Br[C:3]',S),'고리 탄소는 SN2를 하지 못해 phenol의 OH로 남아요.'),(lambda S:rxo('[CX4:1][O:2][CX4:3]>>[C:1][O:2].[C:3]Br',S),'HBr이 넉넉하면 alcohol도 bromide로 바뀌어요.'),(lambda S:rxo('[#6:1][O:2][CX4:3]>>[#6:1][O:2].[C:3][O]',S),'물이 아니라 Br⁻가 탄소를 쳐요.'),(lambda S:rxo('[#6:1][O:2][CX4:3]>>[#6:1][C:3]',S),'O만 빠져나가지는 않아요.')],
 [('NaOH, H2O, heat','ether는 염기에 끄떡없어요.'),('NaBr, H2O','산이 없으면 RO⁻가 떠나지 못해요.'),('LiAlH4','보통 ether는 환원되지 않아요.')],
 lambda S,P:['HBr이 ether의 O에 H⁺를 달아 떠나기 쉽게 만들어요.','Br⁻가 덜 막힌 sp3 탄소를 쳐서 C–O를 끊어요.','benzene 고리에 붙은 C–O는 끊어지지 않아 phenol이 남아요.' if 'c' in can(S) else '남은 alcohol도 HBr과 한 번 더 반응해 bromide가 돼요.'],lv=4)
# Grignard
CK=['CCC(C)=O','O=C1CCCCC1','CC(=O)C1=CC=CC=C1','CC(C)C=O','O=CC1=CC=CC=C1','CCC=O','CCC(=O)CC','O=C1CCCC1','CC(=O)CC(C)C']
RG={'CH3MgBr':'C','CH3CH2MgBr':'CC','PhMgBr':'C1=CC=CC=C1'}
for rg,r in RG.items():
    g=lambda X:f'[CX3:1]([#6,#1:2])=[OX1:3]>>[C:1]([*:2]){X}[O:3]'
    Rn('grig'+str(len(r)),'Grignard로 alcohol 만들기',[(37,1),(37,7),(38,5)],f'1) {rg}, ether; 2) H3O+',(lambda r:lambda S:rxo(f'[CX3;!$(C(=O)O):1]=[OX1:3]>>[C:1]({r})[O:3]',S))(r),CK,[(lambda S:rxo('[CX3:1]=[OX1:3]>>[C:1][O:3]',S),'H가 붙은 그림이에요. 그것은 NaBH4의 결과예요.'),(lambda S,r=r:rxo(f'[CX3:1]=[OX1:3]>>[C:1][O:3]{r}',S),'R은 O가 아니라 C에 붙어요.'),(lambda S,r=r:rxo(f'[CX3:1]=[OX1:3]>>[C:1]({r})',S),'O가 사라졌어요. H3O+가 O⁻에 H⁺를 줘 OH가 남아요.'),(lambda S,r=r:rxo(f'[CX3;H1:1]=[OX1:3]>>[C:1]({r})=[O:3]',S),'C=O가 남아 있어요. 붙은 뒤에는 단일결합이에요.')],
     [('1) NaBH4, CH3OH; 2) H3O+','H가 붙어 탄소가 늘지 않아요.'),(f'1) {rg}, H2O; 2) H3O+','물이 Grignard 시약을 먼저 망가뜨려요.'),('PCC, CH2Cl2','alcohol을 산화하는 시약이에요.')],
     lambda S,P,rg=rg:[f'{rg}의 탄소는 − 성격을 띤 센 친핵체예요.','C=O의 탄소는 +를 띠어 이 탄소를 받아들여요.','π 전자가 O로 올라가 O⁻가 되고, H3O+가 OH로 바꿔요.',(lambda d:f'OH가 달린 탄소에 탄소가 {d}개라 {d}차 alcohol이에요.')((lambda m:degC(m,m.GetSubstructMatch(Chem.MolFromSmarts('[CX4][OX2H]'))[0]))(M(P)))],h='C=O의 탄소에 R이 붙어요.')
Rn('mgx','Grignard와 물, 또는 D2O',[(26,2),(26,5),(30,4)],'1) Mg, ether; 2) D2O',lambda S:rxo('[#6:1][Br,Cl,I]>>[#6:1][2H]',S),['CCCCBr','BrC1CCCCC1','BrC1=CC=CC=C1','CC(C)CBr','BrCC1=CC=CC=C1','CC1=CC=C(Br)C=C1','CCC(C)Br'],[(lambda S:rxo('[#6:1][Br,Cl,I]>>[#6:1]O[2H]',S),'OD가 아니라 D가 탄소에 붙어요.'),(lambda S:rxo('[#6:1][Br,Cl,I]>>[#6:1]',S),'H가 붙은 그림이에요. D2O를 썼으니 D가 붙어요.'),(lambda S:rxo('[CX4;H1,H2:2][CX4:1][Br]>>[C:2]([2H])[C:1]',S),'D는 Br이 있던 바로 그 탄소에 붙어요.'),(lambda S:S,'Br이 그대로 남은 출발 물질이에요.')],
 [('D2O, heat','Mg가 없으면 C–Br은 D로 바뀌지 않아요.'),('1) Mg, ether; 2) H2O','D가 아니라 H가 붙어요.'),('NaOD, D2O','치환이나 제거가 일어나요.')],
 ['Mg가 C–Br 사이로 들어가 탄소가 − 성격을 띠어요.','이 탄소는 아주 센 염기라 D2O에서 D⁺를 받아요.','Br이 있던 바로 그 자리에 D가 붙어요.'],f='pbs')
Rn('coup','Suzuki로 탄소 잇기',[(26,3),(26,6)],'PhB(OH)2, Pd catalyst, K2CO3',lambda S:rxo('[c,CX3:1][Br,I]>>[*:1]c1ccccc1',S),['BrC1=CC=CC=C1','CC1=CC=C(Br)C=C1','COC1=CC=C(Br)C=C1','C=CBr','N#CC1=CC=C(Br)C=C1','CC(=O)C1=CC=C(I)C=C1','BrC1=CC=CN=C1'],[(lambda S:rxo('[c,CX3:1][Br,I]>>[*:1]B(O)O',S),'B는 Pd에 탄소를 넘기고 떨어져 나가요.'),(lambda S:rxo('[c,CX3:1][Br,I]>>[*:1]Oc1ccccc1',S),'O가 아니라 탄소끼리 직접 이어져요.'),(lambda S:rxo('[c,CX3:1][Br,I]>>[*:1]',S),'Br이 H로 바뀐 그림이에요. 새 C–C가 없어요.')],
 [('PhBr, H2O','Br끼리는 서로 치지 못해요.'),('PhH, FeBr3','aryl halide에서는 양이온이 생기지 않아요.'),('PhOH, NaOH','sp2 탄소에서는 SN2가 일어나지 않아요.')],
 ['Pd가 C–Br 사이로 들어가요.','PhB(OH)2의 Ph가 Pd로 옮겨 가요.','Pd 위의 두 탄소가 서로 이어지고 Pd는 다시 돌아가 일해요.'],lv=4)
# ───── 33·36 방향족 ─────
AK=['C1=CC=CC=C1']
OP=['CC1=CC=CC=C1','COC1=CC=CC=C1','CC(C)(C)C1=CC=CC=C1','ClC1=CC=CC=C1','CC(=O)NC1=CC=CC=C1','CCC1=CC=CC=C1','OC1=CC=CC=C1']
MT=['O=[N+]([O-])C1=CC=CC=C1','N#CC1=CC=CC=C1','CC(=O)C1=CC=CC=C1','O=C(O)C1=CC=CC=C1','COC(=O)C1=CC=CC=C1','O=CC1=CC=CC=C1','FC(F)(F)C1=CC=CC=C1']
def ear(p,X):return {'p':f'[*;!#1:9][c:1]1[cH:2][cH:3][cH:4][cH:5][cH:6]1>>[*:9][c:1]1[c:2][c:3][c:4]({X})[c:5][c:6]1','m':f'[*;!#1:9][c:1]1[cH:2][cH:3][cH:4][cH:5][cH:6]1>>[*:9][c:1]1[c:2][c:3]({X})[c:4][c:5][c:6]1','o':f'[*;!#1:9][c:1]1[cH:2][cH:3][cH:4][cH:5][cH:6]1>>[*:9][c:1]1[c:2]({X})[c:3][c:4][c:5][c:6]1','i':f'[*;!#1:9][c:1]1[cH:2][cH:3][cH:4][cH:5][cH:6]1>>[c:1]1({X})[c:2][c:3][c:4][c:5][c:6]1'}[p]
NM={'Br2, FeBr3':('Br','Br⁺','Br'),'HNO3, H2SO4':('[N+](=O)[O-]','NO2⁺','NO2'),'Cl2, AlCl3':('Cl','Cl⁺','Cl'),'fuming H2SO4 (SO3)':('S(=O)(=O)O','SO3','SO3H')}
EA=[('CH3Br, AlCl3','CH3가 붙어요.'),('Br2, light','고리가 아니라 곁가지에 반응해요.'),('NaBr, H2O','반응하지 않아요.'),('H2, Pd/C','보통 조건에서 benzene 고리는 끄떡없어요.')]
for i,(rg,(X,E,nm)) in enumerate(NM.items()):
    al=[(k,f'{v[2]}가 붙어요.') for k,v in NM.items() if k!=rg]+EA[1:]
    Rn(f'easp{i}','치환: ortho/para로 이끄는 가지',[(33,3),(36,7),(36,3)],rg,(lambda X:lambda S:rxo(ear('p',X),S))(X),[o for o in OP if not(i in(1,3) and o[:3]=='OC1')],[(ear('m',X),'이 가지는 ortho와 para로 이끌어요. meta는 아주 적어요.'),(ear('i',X),'가지가 떨어져 나간 그림이에요. 바뀌는 것은 고리의 H예요.'),(lambda S,X=X:rxo(f'[CH3:1][c:2]>>[C:1]({X})[c:2]',S),'곁가지에 붙은 그림이에요. Lewis 산이 있으면 고리에서 반응해요.'),(lambda S,X=X:rxo('[c:1]1[cH:2][cH:3][cH:4][cH:5][cH:6]1>>[c:1]1[c:2][c:3](%s)[c:4](%s)[c:5][c:6]1'%(X,X),S),f'{nm}는 하나만 들어가요.')],al,
     lambda S,P,E=E:[f'{E}가 고리의 전자를 찾아와요.','고리에 붙은 원자를 보세요. '+{'C':'alkyl은 전자를 밀어 줘 ortho와 para가 빨라져요.','O':'O의 전자쌍이 고리로 흘러 ortho와 para가 진해져요.','N':'N의 전자쌍이 고리로 흘러 ortho와 para가 진해져요.','Cl':'halogen은 고리를 느리게 하지만 전자쌍 덕분에 ortho와 para로 이끌어요.','Br':'halogen은 고리를 느리게 하지만 전자쌍 덕분에 ortho와 para로 이끌어요.','F':'halogen은 고리를 느리게 하지만 전자쌍 덕분에 ortho와 para로 이끌어요.','I':'halogen은 고리를 느리게 하지만 전자쌍 덕분에 ortho와 para로 이끌어요.'}[[y.GetSymbol() for a in M(S).GetAtoms() if a.GetIsAromatic() for y in a.GetNeighbors() if not y.GetIsAromatic()][0]],'para가 덜 막혀 주로 생겨요. ortho도 조금 나와요.'],h='이미 있는 가지가 전자를 주는지 빼는지 보세요.',f='pbd')
    Rn(f'easm{i}','치환: meta로 이끄는 가지',[(33,3),(36,7),(36,8)],rg,(lambda X:lambda S:rxo(ear('m',X),S))(X),MT,[(ear('p',X),'이 가지는 전자를 빼요. para로 붙으면 + 전하가 가지 바로 옆에 실려 불안정해요.'),(ear('o',X),'ortho도 para처럼 + 전하가 가지 옆에 실려 느려요.'),(ear('i',X),'가지는 그대로 남아요. 바뀌는 것은 고리의 H예요.')],al,
     lambda S,P,E=E:['고리에 붙은 원자가 + 성격을 띠거나 전기음성도가 큰 원자와 다중결합을 이뤄요.','이런 가지는 고리의 전자를 빼앗아 특히 ortho와 para를 옅게 만들어요.','그나마 덜 나빠지는 meta 자리에 붙어요. 반응도 느려요.'],h='고리에 바로 붙은 원자를 보세요.',f='pbd')
for i,(rg,r) in enumerate((('CH3COCl, AlCl3','C(C)=O'),('CH3CH2COCl, AlCl3','C(CC)=O'),('PhCOCl, AlCl3','C(=O)c9ccccc9'))):
    Rn(f'fca{i}','Friedel–Crafts acylation',[(33,7),(36,8)],rg,(lambda r:lambda S:rxo(ear('p',r),S) or rxo(f'[cH:1]>>[c:1]{r}',S))(r),['C1=CC=CC=C1','CC1=CC=CC=C1','COC1=CC=CC=C1','ClC1=CC=CC=C1','CC(C)(C)C1=CC=CC=C1'],[(lambda S,r=r:rxo(ear('m',r),S),'이 가지는 ortho와 para로 이끌어요.'),(lambda S,r=r:rxo(f'[cH:1]>>[c:1]O{r}',S),'O가 아니라 C=O의 탄소가 고리에 붙어요.'),(lambda S:rxo(ear('p','CC'),S) or rxo('[cH:1]>>[c:1]CC',S),'C=O가 없어요. 이것을 얻으려면 환원을 더 해야 해요.'),(lambda S:rxo(ear('p','Cl'),S) or rxo('[cH:1]>>[c:1]Cl',S),'Cl⁻는 떠나는 쪽이에요.')],
     [('CH3CH2Cl, AlCl3','alkyl이 붙어요. C=O가 없어요.'),('Cl2, AlCl3','Cl이 붙어요.'),('CH3COOH, NaOH','고리와 반응할 친전자체가 없어요.')],
     ['AlCl3가 Cl을 떼어 acylium ion(R–C≡O⁺)을 만들어요.','고리의 전자가 이 탄소를 쳐요.','H⁺가 빠지고 방향족이 돌아와 aryl ketone이 돼요. 한 번 붙으면 고리가 느려져 더 붙지 않아요.'],f='pbs')
Rn('bzox','곁가지를 COOH로',[(33,4),(36,7)],'KMnO4, H2O, heat',lambda S:rx1('[CX4;!H0:1]([#6,#1:3])[c:2]>>[C:1](=O)(O)[c:2]',S) if False else rxo('[CH3:1][c:2]>>O=C(O)[c:2]',rxo('[CX4;H1,H2:1]([CH3])([#6:4])[c:2]>>[C:1][c:2]',S) or rxo('[CX4;H2:1]([#6:4])[c:2]>>[C:1][c:2]',S) or S),['CC1=CC=CC=C1','CCC1=CC=CC=C1','CC(C)C1=CC=CC=C1','CC1=CC=C([N+](=O)[O-])C=C1','CCC1=CC=C(Cl)C=C1','CC1=CC=C(Br)C=C1','CC1=CC=CC(F)=C1'],[(lambda S:rxo('[CX4;H1,H2,H3:1][c:2]>>O=C[c:2]',S) if hasc(S,'[CH3]c') else rxo('[CX4;H1:1]([CH3:3])([CH3:4])[c:2]>>[C:3][C:1](=O)[c:2]',S) or rxo('[CX4;H2:1]([#6:4])[c:2]>>[#6:4][C:1](=O)[c:2]',S),'중간에 멈추지 않아요. 끝까지 산화돼요.'),(lambda S:rxo('[CX4;H1,H2,H3:1][c:2]>>[C:1](O)[c:2]',S),'alcohol도 더 산화돼요.'),(lambda S:rxo('[CX4;H1,H2,H3:1][c:2]>>O[c:2]',S),'고리에 붙은 탄소 하나는 COOH의 탄소로 남아요.')],
 [('PCC, CH2Cl2','C–H는 건드리지 못해요.'),('H2, Pd/C','환원제예요.'),('Br2, FeBr3','고리에 Br이 붙어요.'),('NBS, light','benzyl 자리에 Br이 하나 들어가요.')],
 ['KMnO4는 고리 바로 옆 탄소를 공격해요. 그 탄소에 H가 하나는 있어야 해요.','곁가지가 길어도 고리 옆 탄소 하나만 남고 나머지는 잘려요.','남은 탄소가 COOH가 돼요.'],h='고리 옆 탄소에 H가 있나요?')
Rn('no2red','nitro를 amine으로',[(36,8),(46,2)],'1) SnCl2, HCl; 2) NaOH','[N+](=O)([O-])[c:1]>>N[c:1]',['O=[N+]([O-])C1=CC=CC=C1','CC1=CC=C([N+](=O)[O-])C=C1','O=[N+]([O-])C1=CC=C(Cl)C=C1','COC1=CC=C([N+](=O)[O-])C=C1','CC1=CC=CC([N+](=O)[O-])=C1','O=[N+]([O-])C1=CC=CC(Br)=C1'],[('[N+](=O)([O-])[c:1]>>[c:1]','N이 통째로 사라졌어요. 떨어지는 것은 O 둘이에요.'),('[N+](=O)([O-])[c:1]>>O[c:1]','OH가 아니에요. N은 고리에 붙어 있어요.'),('[N+](=O)([O-])[c:1]>>N(O)[c:1]','O가 하나 남았어요. 끝까지 환원돼요.')],
 [('NaBH4, CH3OH','보통 조건에서 nitro를 amine으로 바꾸지 못해요.'),('HNO3, H2SO4','nitro를 붙이는 조건이에요.'),('KMnO4, heat','산화제예요.')],
 ['SnCl2와 산이 NO2의 O 둘을 물로 빼내요.','N은 고리에 그대로 붙어 있어요.','NaOH가 암모늄 염에서 H⁺를 떼어 NH2로 만들어요.'])
Rn('clem','C=O를 CH2로: 고리 옆 ketone',[(36,8),(39,1)],'Zn(Hg), HCl, heat',lambda S:rxo('[CX3;$(C(=O)[#6]):1](=O)[c:2]>>[C:1][c:2]',S),['CC(=O)C1=CC=CC=C1','CCC(=O)C1=CC=CC=C1','CC(=O)C1=CC=C(C)C=C1','CCCC(=O)C1=CC=CC=C1','CC(=O)C1=CC=C(OC)C=C1','O=C(C1=CC=CC=C1)C1=CC=CC=C1'],[('[CX3:1](=[O:3])[c:2]>>[C:1]([O:3])[c:2]','alcohol에서 멈춘 그림이에요. 그것은 NaBH4의 결과예요.'),('[CX3:1](=[O:3])[c:2]>>[c:2]','C=O의 탄소는 남아요. 빠지는 것은 O예요.'),('[CX3:1](=O)[c:2]>>[C:1](Cl)[c:2]','Cl은 붙지 않아요.')],
 [('NaBH4, CH3OH','alcohol까지만 가요.'),('LiAlH4','alcohol까지만 가요.'),('PCC, CH2Cl2','산화제예요.')],
 ['Zn(Hg)와 진한 HCl은 C=O의 O를 통째로 빼내요.','C=O 자리가 CH2가 돼요.','acylation과 이어 쓰면 자리옮김 없이 곧은 사슬을 붙일 수 있어요.'])
SN=['O=[N+]([O-])C1=CC=C(Cl)C=C1','O=[N+]([O-])C1=CC=C(F)C=C1','N#CC1=CC=C(F)C=C1','O=[N+]([O-])C1=CC=CC=C1Cl','O=[N+]([O-])C1=CC=C(Cl)C([N+](=O)[O-])=C1']
for i,(rg,X,n) in enumerate((('CH3ONa, heat','OC','OCH3'),('CH3NH2, heat','NC','NHCH3'),('NaOH, heat; then H3O+','O','OH'))):
    Rn(f'snar{i}','친핵체가 고리를 칠 때',[(36,4)],rg,f'[c:1][Cl,F]>>[c:1]{X}',SN,[(f'[N+](=O)([O-])[c:1]>>[c:1]{X}','NO2는 떠나지 않아요. − 전하를 받아 주는 쪽이에요.'),(f'[cH:2][c:1][Cl,F]>>[c:2]({X})[c:1]','halide가 떨어지고 자리가 옆으로 옮겨 간 그림이에요. 이 조건에서는 halide 자리에 그대로 들어가요.'),(lambda S,X=X:rxo(f'[cH:2][c:3][N+:4]>>[c:2]({X})[c:3][N+:4]',S) or rxo(f'[cH:2][c:3][C:4]#N>>[c:2]({X})[c:3][C:4]#N',S),'H가 아니라 halide가 떠나요.')],
     [('H2SO4, heat','친핵체가 없어요.'),('Br2, FeBr3','친전자체를 붙이는 조건이에요.'),('Mg, ether','Grignard 조건이에요. NO2가 있으면 쓸 수 없어요.')],
     [f'halide가 붙은 탄소를 친핵체가 쳐서 {n}가 들어와요.','고리에 − 전하가 생기고, ortho나 para의 NO2 또는 CN이 받아 줘요.','halide가 떠나며 방향족이 돌아와요. 첫 걸음이 느려 F가 있으면 오히려 빨라요.'],lv=4,h='− 전하를 받아 줄 가지가 ortho나 para에 있는지 보세요.')
# ───── 32 diene ─────
DN=[('C=CC=C','1,3-butadiene'),('C1=CCC=C1','cyclopentadiene'),('C=C(C)C(C)=C','2,3-dimethyl-1,3-butadiene'),('C1=CCCC=C1','1,3-cyclohexadiene'),('CC=CC=CC','2,4-hexadiene')]
DP=[('C=CC=O','CHO'),('C=CC(=O)OC','CO2CH3'),('C=CC#N','CN'),('COC(=O)C#CC(=O)OC','CO2CH3 둘'),('O=C1C=CC(=O)O1','고리 무수물'),('O=C1C=CC(=O)C=C1','quinone') if 0 else ('N#CC=CC#N','CN 둘'),('COC(=O)C=CC(=O)OC','CO2CH3 둘'),('CC(=O)C#C','COCH3') if 0 else ('C=C[N+](=O)[O-]','NO2')]
f=F('da','Diels–Alder',[(32,6),(32,3)])
DA='[C:1]=[C:2][C:3]=[C:4].[C:5]=,#[C:6]>>[C:1]1[C:2]=[C:3][C:4][C:5]~[C:6]1'
def dada(a,b):
    al='C#CC' in b;r=rx('[C:1]=[C:2][C:3]=[C:4].'+('[C:5]#[C:6]>>[C:1]1[C:2]=[C:3][C:4][C:5]=[C:6]1' if al else '[C:5]=[C:6]>>[C:1]1[C:2]=[C:3][C:4][C:5][C:6]1'),a,b);assert r,(a,b)
    return can(r[0],False)
for a,na in DN:
    for b,nb in DP:
        p=dada(a,b);al='C#CC' in b
        W=[(can(rx('[C:1][C:2]=[C:3][C:4]>>[C:1]=[C:2][C:3][C:4]',p)[0]),'C=C의 자리가 달라요. 새 C=C는 diene의 가운데 두 탄소 사이에 생겨요.'),(rxo('[C;R;!$(C=O):1]=[C;R;!$(C=O):2]>>[C:1][C:2]',p),'고리 안에 C=C가 하나 남아야 해요.'),(rxo('[C:1]=[C:2][C:3]=[C:4].[C:5]=,#[C:6]>>[C:1]1[C:2]([C:3]=[C:4])[C:5][C:6]1',a,b),'사각 고리가 생긴 그림이에요. 전자 6개가 돌아 육각 고리가 생겨요.')]
        W=[(can(x,False),y) for x,y in W if x]
        L=['diene의 탄소 넷과 dienophile의 탄소 둘이 만나 육각 고리를 이뤄요.','π 결합 셋이 사라지고 σ 결합 둘과 π 결합 하나가 생겨요.','새 C=C는 diene의 가운데(C2–C3)에 있어요.'+(' dienophile이 alkyne이라 C=C가 하나 더 남아요.' if al else '')]
        f.ch('What is the Diels–Alder product?','Diels–Alder 생성물은 무엇일까요?',[('§'+p,)]+[('§'+x,None,y) for x,y in W],L,lv=4,h='diene의 양 끝과 dienophile을 이으세요.',rxn=[a+'.'+b,'heat'])
        o=[(('§'+x),None,'이 짝으로는 고리에 붙은 가지나 뼈대가 달라져요.') for x in [c+'.'+d for c,_ in DN for d,_ in DP if (c==a)!=(d==b)]];f.r.shuffle(o)
        f.ch('Which diene and dienophile give this product?','이 생성물을 만드는 diene과 dienophile은 무엇일까요?',[('§'+a+'.'+b,)]+o[:3],['고리 안의 C=C를 찾으세요. 그 두 탄소가 diene의 가운데였어요.','C=C 양옆의 탄소까지 넷이 diene이에요. 다음 결합 둘을 자르세요.','남은 탄소 둘이 dienophile이에요. 전자를 빼는 가지가 달려 있어요.'],lv=5,m=p)
f=F('d1214','1,2 첨가와 1,4 첨가',[(32,1),(32,2),(32,5)])
for S,a12,a14,nm in(('C=CC=C','CC(X)C=C','CC=CCX','1,3-butadiene'),('C1=CCCC=C1','XC1CCCC=C1',None,'1,3-cyclohexadiene'),('C=C(C)C(C)=C','CC(X)(C)C(C)=C','CC(C)=C(C)CX','2,3-dimethyl-1,3-butadiene'),('CC=CC=CC','CCC(X)C=CC','CC=CC(X)CC',None)):
    for X in('Br','Cl'):
        if not a14 or not nm:continue
        k,t=a12.replace('X',X),a14.replace('X',X)
        E3=('H'+X.lower() if 0 else 'H'+X)
        bad=[(S,'출발 물질이에요.'),(rxo('[C:1]=[C:2]>>[C:1][C:2]',k),f'C=C가 하나 남아야 해요. H{X}는 한 번만 붙었어요.'),(rxo('[CX4;H3:1][C:2][Br,Cl]>>[C:1](%s)[C:2]'%X,k),f'{X}이 끝 탄소에 붙고 C=C가 옮겨 가지 않은 그림이에요.')]
        for cold in(1,0):
            T='−80 °C' if cold else '40 °C';p,q=(k,t) if cold else (t,k)
            f.ch('What is the major product at this temperature?','이 온도에서 주로 생기는 것은 무엇일까요?',[('§'+p,),('§'+q,None,('뜨거울 때 많은 1,4 생성물이에요.' if cold else '차가울 때 많은 1,2 생성물이에요.'))]+[('§'+x,None,y) for x,y in bad if x],['H⁺가 끝 탄소에 붙어 allyl 양이온이 생겨요. + 전하가 두 탄소에 퍼져 있어요.',f'{X}⁻가 가까운 자리에 붙으면 1,2 생성물, 먼 자리에 붙으면 1,4 생성물이에요.','차가우면 되돌아가지 못해 빨리 생기는 1,2가 남아요. kinetic control이에요.' if cold else '따뜻하면 되돌아갔다 다시 붙어 더 안정한 1,4가 쌓여요. thermodynamic control이에요.'],lv=4,rxn=[S,f'H{X}, {T}'],h='온도를 먼저 보세요.')
            f.ch('Which statement explains the major product?','주생성물을 옳게 설명한 것은 무엇일까요?',[(('Kinetic control: the 1,2-adduct forms faster' if cold else 'Thermodynamic control: the more stable 1,4-adduct builds up'),'kinetic control: 1,2 생성물이 더 빨리 생겨요' if cold else 'thermodynamic control: 더 안정한 1,4 생성물이 쌓여요'),('Thermodynamic control: the more stable 1,4-adduct builds up' if cold else 'Kinetic control: the 1,2-adduct forms faster',None,'차가우면 되돌아가는 반응이 거의 없어요.' if cold else '따뜻하면 첨가가 되돌아가서 평형이 정해요.'),('A radical chain puts the halogen on the end carbon','radical 반응이라 halogen이 끝에 붙어요','과산화물이 없으니 이온 반응이에요.'),('The diene must first become s-cis','diene이 먼저 s-cis가 되어야 해요','s-cis는 Diels–Alder에 필요한 조건이에요.')],['온도가 낮으면 넘기 쉬운 언덕이 정하고, 온도가 높으면 생성물의 안정성이 정해요.','1,2는 가까워서 빨리 생기고, 1,4는 C=C에 가지가 더 많아 안정해요.'],lv=4,rxn=[S,f'H{X}, {T}',p])
