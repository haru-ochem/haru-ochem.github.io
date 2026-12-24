from r2 import *
KT=['CCC(C)=O','O=C1CCCCC1','CC(=O)C1=CC=CC=C1','CC(C)C=O','O=CC1=CC=CC=C1','CCCC=O','O=C1CCCC1','CCC(=O)CC','CC(=O)C(C)C']
co='[CX3;!$(C(=O)[O,N,Cl]):1]=[OX1:2]'
ct=lambda S:'C=O 옆에 H가 '+('있어 aldehyde예요.' if hasc(S,'[CX3H1]=O') else '없어 ketone이에요.')
Rn('nabh','NaBH4로 환원',[(37,0),(37,6),(38,5)],'NaBH4, CH3OH',co+'>>[C:1][O:2]',KT+['COC(=O)CCC(C)=O','C=CCCC(C)=O'],[(lambda S:rxo(co+'>>[C:1]',S),'O까지 빠진 그림이에요. 그러려면 Zn(Hg), HCl이나 N2H4, KOH가 필요해요.'),(lambda S:rxo(co+'>>[C:1](OC)[O:2]',S),'용매는 H⁺를 줄 뿐이에요.'),(lambda S:rxo('[CX3:1]=[OX1:2]>>[C:1][O:2]',rxo('C[O:3][C:1](=[O:2])>>[O:3][C:1]',S)) if hasc(S,'COC=O') else rxo('[CX3;H2:3]=[CX3:4]>>[C:3][C:4]',S) if hasc(S,'C=CC') and not hasc(S,'c') else rxo('[CX3;H1:1](=[O:2])[#6:3]>>O[C:1](=[O:2])[#6:3]',S),'이 시약이 건드리지 않는 자리까지 바뀌었어요.' ),(lambda S:rxo('[CX4;H1,H2,H3:3]'+co+'>>[C:3]=[C:1]',S),'물이 빠진 alkene이에요. 산과 열이 있어야 해요.')],
 [('PCC, CH2Cl2','산화제예요. 방향이 반대예요.'),('Zn(Hg), HCl','C=O가 CH2까지 가요.'),('H2SO4, H2O','C=O는 물과 평형을 이룰 뿐 alcohol이 되지 않아요.'),('CH3MgBr, ether; then H3O+','탄소가 하나 늘어요.')],
 lambda S,P:['NaBH4는 H⁻를 건네는 순한 환원제예요. aldehyde와 ketone만 환원해요.',ct(S),'H⁻가 C=O의 탄소에 붙고 용매가 O⁻에 H⁺를 줘 alcohol이 돼요.'+(' ester는 그대로 남아요.' if hasc(S,'COC=O') else ' C=C는 그대로 남아요.' if hasc(S,'C=CCC') and not hasc(S,'c') else '')],h='H⁻가 어디에 붙는지 보세요.')
ES=['CCC(=O)OC','COC(=O)C1=CC=CC=C1','CCOC(=O)CC','CC(C)C(=O)OC','CCOC(=O)CCC','COC(=O)CC1=CC=CC=C1','COC(=O)C1CCCCC1']
es='[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]'
Rn('lahe','LiAlH4: ester를 줄이기',[(37,6),(37,0),(42,6)],'1) LiAlH4, ether; 2) H3O+',lambda S:rxo(es+'>>[C:1][O:2].[O:3][C:4]',S),ES,[(lambda S:rxo(es+'>>[C:1]=[O:2].[O:3][C:4]',S),'aldehyde에서 멈추려면 DIBAL-H를 낮은 온도에서 써야 해요.'),(lambda S:rxo(es+'>>[C:1]([O:2])[O:3][C:4]',S),'OR이 그대로 붙어 있어요. H⁻가 붙은 뒤에는 OR이 떠나요.'),(lambda S:rxo(es+'>>[C:1](=[O:2])O.[O:3][C:4]',S),'물로 쪼갠 결과예요. 환원이 아니에요.'),(lambda S:rxo(es+'>>[C:1][O:3][C:4]',S),'ether가 되지는 않아요.')],
 [('NaBH4, CH3OH','ester에는 힘이 모자라요.'),('H2, Pd/C','보통 조건에서 ester는 끄떡없어요.'),('NaOH, H2O','carboxylate와 alcohol로 쪼개져요.'),('1) DIBAL-H, −78 °C; 2) H3O+','aldehyde에서 멈춰요.')],
 ['LiAlH4는 아주 센 H⁻ 시약이라 ester까지 환원해요.','첫 H⁻가 붙으면 OR이 떠나 aldehyde가 되고, 둘째 H⁻가 또 붙어요.','C=O 쪽은 1차 alcohol이 되고, OR 쪽은 따로 떨어져 alcohol이 돼요.'],h='ester는 H⁻를 두 번 받아요.')
Rn('dibal','DIBAL-H: aldehyde에서 멈추기',[(42,6),(38,0)],'1) DIBAL-H, −78 °C; 2) H3O+',lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1]=[O:2]',S),ES,[(lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1][O:2]',S),'alcohol까지 가는 것은 LiAlH4예요.'),(lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1](=[O:2])O',S),'산이 되는 것은 물로 쪼갤 때예요.'),(lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1][O:3][C:4]',S),'ether가 되지는 않아요.')],
 [('1) LiAlH4, ether; 2) H3O+','1차 alcohol까지 가요.'),('NaBH4, CH3OH','ester와 거의 반응하지 않아요.'),('PCC, CH2Cl2','산화제예요.')],
 ['DIBAL-H는 H⁻를 하나만 주고, −78 °C에서는 중간체가 버텨요.','물을 넣을 때 비로소 OR이 떠나요.','그때는 환원제가 없으니 aldehyde에서 멈춰요.'])
Rn('esgr','ester에 Grignard 둘',[(37,7),(42,6),(42,1)],'1) CH3MgBr (excess); 2) H3O+',lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1](C)(C)[O:2]',S),ES,[(lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1](C)=[O:2]',S),'ketone은 ester보다 활발해서 바로 한 번 더 반응해요.'),(lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1](C)[O:2]',S),'CH3가 하나만 붙었어요. ester에는 둘이 붙어요.'),(lambda S:rxo('[CX3;$(C[#6]):1](=[OX1:2])[OX2:3][CX4:4]>>[C:1](C)([O:2])[O:3][C:4]',S),'OR은 떠나요.')],
 [('CH3MgBr, H2O','물이 시약을 먼저 망가뜨려요.'),('1) LiAlH4, ether; 2) H3O+','H가 둘 붙어 1차 alcohol이 돼요.'),('CH3OH, H2SO4','OR만 바뀌어요.')],
 ['첫 CH3가 C=O에 붙고 OR이 떠나 ketone이 돼요.','ketone이 더 활발하니 둘째 CH3가 바로 붙어요.','같은 CH3가 둘 달린 3차 alcohol이 돼요.'],lv=4)
Rn('acgr','CO2와 Grignard: 산 만들기',[(40,8),(40,3)],'1) Mg, ether; 2) CO2; 3) H3O+',lambda S:rxo('[#6:1][Br]>>[#6:1]C(=O)O',S),['CCCBr','BrC1=CC=CC=C1','BrC1CCCCC1','CC(C)(C)Br','CC1=CC=C(Br)C=C1','CC(C)CBr','BrCC1=CC=CC=C1'],[(lambda S:rxo('[#6:1][Br]>>[#6:1]O',S),'탄소가 늘지 않았어요. CO2의 탄소가 새로 붙어요.'),(lambda S:rxo('[#6:1][Br]>>[#6:1]C=O',S),'aldehyde가 아니라 COOH가 생겨요.'),(lambda S:rxo('[#6:1][Br]>>[#6:1]OC=O',S),'O가 아니라 CO2의 탄소에 붙어요.')],
 [('1) NaCN; 2) H3O+, heat','3차나 aryl halide에서는 CN⁻가 들어가지 못하고, 다른 것은 탄소 수는 같아도 길이 달라요.') if 0 else ('1) Mg, ether; 2) H2O','Br이 H로 바뀌어요.'),('Na2Cr2O7, H2SO4','C–Br은 산화되지 않아요.'),('NaHCO3','염기일 뿐이에요. C–C를 만들지 못해요.')],
 lambda S,P:['Mg가 C–Br 사이로 들어가 탄소가 − 성격을 띠어요.','이 탄소가 CO2의 탄소를 쳐서 carboxylate가 돼요.',f'H3O+를 넣으면 COOH가 돼요. 탄소가 {nC(S)}개에서 {nC(P)}개가 돼요.'])
NI=['CCCC#N','N#CC1=CC=CC=C1','CC(C)C#N','N#CCC1=CC=CC=C1','N#CC1CCCCC1','CCC#N']
Rn('nihyd','nitrile을 물로',[(40,4),(40,8)],'H3O+, H2O, heat','[C:1]#[N:2]>>[C:1](=O)O',NI,[('[C:1]#[N:2]>>[C:1](=O)[N:2]','amide는 중간에 거쳐요. 가열하면 산까지 가요.'),('[C:1]#[N:2]>>[C:1][N:2]','NH2가 되는 것은 LiAlH4를 쓸 때예요.'),('[C:1]#[N:2]>>[C:1]=O','aldehyde가 아니에요. 물만으로는 환원되지 않아요.')],
 [('1) LiAlH4; 2) H2O','1차 amine이 돼요.'),('1) CH3MgBr; 2) H3O+','methyl ketone이 돼요.'),('NaCl, H2O','반응하지 않아요.')],
 ['산이 N에 H⁺를 달아 C≡N의 탄소가 물을 받아들이게 해요.','물이 붙어 먼저 amide가 돼요.','계속 가열하면 NH4⁺가 떨어지고 carboxylic acid가 돼요. 탄소 수는 그대로예요.'])
Rn('nilah','nitrile을 amine으로',[(40,4),(46,7)],'1) LiAlH4, ether; 2) H2O','[C:1]#[N:2]>>[C:1][N:2]',NI,[('[C:1]#[N:2]>>[C:1](=O)O','산이 되는 것은 물로 끝까지 분해할 때예요.'),('[C:1]#[N:2]>>[C:1]=O','aldehyde에서 멈추려면 DIBAL-H를 써야 해요.'),('[C:1]#[N:2]>>[C:1](=O)[N:2]','amide는 물이 붙은 결과예요.')],
 [('H3O+, heat','carboxylic acid가 돼요.'),('NaBH4, CH3OH','nitrile에는 힘이 모자라요.'),('1) CH3MgBr; 2) H3O+','methyl ketone이 돼요.')],
 ['LiAlH4의 H⁻가 C≡N의 탄소에 두 번 붙어요.','N은 떨어지지 않고 NH2로 남아요.','R–CN이 R–CH2–NH2가 돼요. 탄소 수는 그대로예요.'])
Rn('nigr','nitrile에 Grignard',[(40,4)],'1) CH3MgBr, ether; 2) H3O+','[C:1]#[N:2]>>[C:1](C)=O',NI,[('[C:1]#[N:2]>>[C:1](C)(C)O','두 번 붙지 않아요. 물을 넣기 전에는 C=O가 없어요.'),('[C:1]#[N:2]>>[C:1](C)[N:2]','물을 넣으면 C=N이 C=O로 바뀌어요.'),('[C:1]#[N:2]>>[C:1](=O)O','CH3가 빠졌어요.')],
 [('1) LiAlH4; 2) H2O','amine이 돼요.'),('H3O+, heat','carboxylic acid가 돼요.'),('CH3I','nitrile은 친핵성이 아주 약해요.')],
 ['CH3⁻가 C≡N의 탄소에 한 번 붙어 C=N⁻이 돼요.','N⁻에는 더 붙지 못해 여기서 멈춰요.','H3O+가 C=N을 C=O로 바꿔 ketone이 돼요.'],lv=4)
# C=O 첨가
Rn('cyan','cyanohydrin',[(38,4)],'HCN, KCN (cat.)',co+'>>[C:1](C#N)[O:2]',KT[:8],[(co+'>>[C:1]([N+]#[C-])[O:2]','N이 아니라 C가 붙어요.'),(co+'>>[C:1]C#N','O가 사라졌어요. OH로 남아요.'),(co+'>>[C:1]=NO','NH2OH를 쓸 때의 oxime이에요.')],
 [('NaCN, NaOH (excess)','산이 없으면 거꾸로 돌아가기 쉬워요.') if 0 else ('NH3, H+','C=N이 생겨요.'),('NaBH4','H가 붙어요.'),('H2O, H+','OH가 둘 붙은 hydrate와 평형을 이뤄요.')],
 ['CN⁻의 C가 C=O의 탄소를 쳐요.','π 전자가 O로 올라가 O⁻가 돼요.','HCN이 H⁺를 줘 같은 탄소에 OH와 CN이 달린 cyanohydrin이 돼요.'])
Rn('hydra','hydrate',[(38,4)],'H2O, H3O+',co+'>>[C:1](O)[O:2]',['CC=O','CCC=O','CC(C)=O','ClC(Cl)(Cl)C=O','C=O','O=CC1=CC=CC=C1','O=C1CC1'],[(co+'>>[C:1][O:2]','H가 붙은 alcohol이에요. 환원제가 없어요.'),(lambda S:rxo('[CX3;H1,H2:1]=[O:2]>>[C:1](=[O:2])O',S),'산화된 그림이에요. 산화제가 없어요.'),(co+'>>[C:1](OO)','O–O 결합은 생기지 않아요.'),(co+'>>[C:1](OC)[O:2]','CH3OH가 아니라 물을 썼어요.')],
 [('CH3OH, H+','OCH3가 붙어요.'),('NaBH4','H가 붙어요.'),('PCC, CH2Cl2','산화제예요.')],
 ['산이 O에 H⁺를 달아 탄소의 + 성격이 커져요.','물의 O가 그 탄소에 붙어요.','한 탄소에 OH가 둘인 hydrate(gem-diol)가 되고, 물이 빠지면 되돌아가요.'],f='pb')
Rn('acetal','acetal 만들기',[(39,2),(39,7)],'HOCH2CH2OH, H+ (−H2O)',co+'>>[C:1]1OCCO1',KT,[(co+'>>[C:1](O)OCCO','hemiacetal이에요. 물을 빼면 여기서 멈추지 않아요.'),(co+'>>[C:1](OCCO)OCCO','OH 둘을 가진 한 분자가 고리를 만들며 닫혀요.'),(co+'>>[C:1]1CCO1','C–C가 아니라 C–O 결합 둘이 생겨요.')],
 [('HOCH2CH2OH, NaOH','염기로는 OH가 떠나지 못해 acetal이 생기지 않아요.'),('CH3OH, NaBH4','C=O가 환원돼요.'),('H3O+, H2O (excess)','acetal을 푸는 조건이에요.')],
 ['산이 C=O를 깨우고 첫 OH가 붙어 hemiacetal이 돼요.','물이 떠난 자리에 둘째 OH가 붙어요.','C=O의 탄소에 O 둘이 달린 고리 acetal이 돼요. 물을 빼 줘야 앞으로 가요.'],h='C=O의 O는 물로 떠나요.')
Rn('deac','acetal 풀기',[(39,7),(39,2)],'H3O+, H2O',lambda S:rxo('[CX4:1]([OX2:2]C)[OX2:3]C>>[C:1]=[O:2]',S) if not hasc(S,'C1OCCO1') else rxo('[CX4:1]1OCCO1>>[C:1]=O',S),['CCC1(C)OCCO1','C1CCC2(CC1)OCCO2','COC(OC)C1=CC=CC=C1','CC1(C2=CC=CC=C2)OCCO1','CCC(OC)OC','C1CCC2(C1)OCCO2','CC(C)C1OCCO1'],[(lambda S:rxo('[CX4:1]1OCCO1>>[C:1](O)OCCO',S) or rxo('[CX4:1]([OX2:2]C)[OX2:3]C>>[C:1]([O:2])OC',S),'hemiacetal은 물속에서 더 풀려요.'),(lambda S:rxo('[CX4:1]1OCCO1>>[C:1]O',S) or rxo('[CX4:1]([OX2:2]C)[OX2:3]C>>[C:1][O:2]',S),'alcohol이 아니라 원래의 C=O로 돌아와요.'),(lambda S:rxo('[CX4:1]1OCCO1>>[C:1]',S) or rxo('[CX4:1]([OX2:2]C)[OX2:3]C>>[C:1]',S),'O가 모두 사라진 그림이에요.')],
 [('NaOH, H2O','acetal은 염기에 끄떡없어요.'),('NaBH4, CH3OH','acetal은 환원되지 않아요.'),('CH3MgBr, ether','Grignard에도 끄떡없어요. 그래서 보호기로 써요.')],
 ['O 둘이 달린 탄소를 찾으세요. 원래 C=O였던 자리예요.','산이 O에 H⁺를 달고, 물이 넉넉하니 거꾸로 가요.','alcohol이 떨어지고 C=O가 돌아와요.'])
AMN=[('CH3NH2, H+ (cat.)','C','CH3'),('PhNH2, H+ (cat.)','c9ccccc9','Ph')]
for i,(rg,r,n) in enumerate(AMN):
    Rn(f'imine{i}','1차 amine: imine',[(39,6),(39,0)],rg,(lambda r:lambda S:rxo(co+f'>>[C:1]=N{r}',S))(r),KT[:8],[(lambda S,r=r:rxo(co+f'>>[C:1](O)N{r}',S),'중간체예요. 여기서 물이 빠져요.'),(lambda S,r=r:rxo(co+f'>>[C:1]N{r}',S),'C=N이 남아야 해요. NaBH3CN이 있으면 이렇게 돼요.'),(lambda S,r=r:rxo('[CX4;!H0:3]'+co+f'>>[C:3]=[C:1]N{r}',S),'enamine은 2차 amine이 만들어요. 1차 amine은 C=N을 만들어요.'),(lambda S,r=r:rxo('[CX3;H1:1]=[O:2]>>[C:1](=[O:2])N'+r,S),'amide가 되려면 떠날 기가 있어야 해요. aldehyde의 H는 떠나지 못해요.')],
     [('(CH3)2NH, H+ (cat.)','2차 amine이라 enamine이 돼요.'),(rg.split(',')[0]+', NaBH3CN','C=N이 줄어 amine이 돼요.'),('CH3OH, H+','acetal이 돼요.')],
     [f'1차 amine {n}NH2의 N이 C=O의 탄소에 붙어요.','N에 H가 둘 있어 물이 빠지면서 C=N을 만들 수 있어요.','C=O의 O가 물로 떠나고 C=N인 imine이 돼요. pH 4–5가 알맞아요.'],h='N에 H가 몇 개 있는지 보세요.')
Rn('enam','2차 amine: enamine',[(39,6),(45,3)],'pyrrolidine, H+ (cat.)',lambda S:rxo('[CX4;!H0:3]'+co+'>>[C:3]=[C:1]N1CCCC1',S),['O=C1CCCCC1','O=C1CCCC1','CC(C)C=O','CCC(=O)CC','CC(=O)C1=CC=CC=C1','CCC=O','CC(C)=O'],[(co+'>>[C:1](O)N1CCCC1','중간체예요. 여기서 물이 빠져요.'),(co+'>>[C:1]N1CCCC1','NaBH3CN이 있을 때의 결과예요.'),(co+'>>[C:1](N1CCCC1)N1CCCC1','amine이 둘 붙지는 않아요.')],
 [('CH3NH2, H+ (cat.)','1차 amine이라 imine(C=N)이 돼요.'),('pyrrolidine, NaBH3CN','환원까지 되어 3차 amine이 돼요.'),('NH2NH2, KOH, heat','C=O가 CH2가 돼요.')],
 ['pyrrolidine은 N에 H가 하나뿐인 2차 amine이에요.','물이 빠지고 나면 N에 H가 없어 C=N으로 끝낼 수 없어요.','대신 옆 탄소의 H가 빠져 C=C–N인 enamine이 돼요.'],h='N에 남는 H가 있나요?')
Rn('redam','환원적 amination',[(46,7),(46,2),(39,6)],'CH3NH2, NaBH3CN',co+'>>[C:1]NC',KT,[(co+'>>[C:1]=NC','imine에서 멈춘 그림이에요. NaBH3CN이 환원해 줘요.'),(co+'>>[C:1][O:2]','C=O가 바로 줄어든 그림이에요. NaBH3CN은 imine을 먼저 환원해요.'),(co+'>>[C:1](O)NC','중간체예요. 물이 빠져야 해요.'),(co+'>>[C:1]N','CH3가 빠졌어요.')],
 [('CH3NH2, H+ (cat.)','imine에서 멈춰요.'),('NaBH4, CH3OH','amine이 없으니 alcohol이 돼요.'),('CH3I, NH3','C=O와 이어지지 않아요.')],
 ['CH3NH2가 C=O와 만나 물이 빠지고 imine이 돼요.','NaBH3CN이 C=N에 H를 붙여요.','C=O의 탄소에 NHCH3가 달린 amine이 돼요.'])
Rn('wk','Wolff–Kishner: C=O 지우기',[(39,1),(39,9)],'N2H4, KOH, heat',co+'>>[C:1]',[k for k in KT if k!='CC(C)C=O']+['COC1=CC=C(C(C)=O)C=C1'],[(co+'>>[C:1][O:2]','alcohol은 NaBH4의 결과예요.'),(co+'>>[C:1]=NN','hydrazone은 중간에 거쳐요. KOH와 열이 N2를 빼요.'),(lambda S:rxo('[CX4;!H0:3]'+co+'>>[C:3]=[C:1]',S),'C=C가 아니라 단일결합만 남아요.')],
 [('NaBH4, CH3OH','alcohol이 돼요.'),('N2H4, H+','hydrazone에서 멈춰요.'),('PCC, CH2Cl2','산화제예요.')],
 ['N2H4가 C=O와 만나 C=N–NH2(hydrazone)가 돼요.','KOH와 열이 H⁺를 옮기고 N2 기체를 내보내요.','C=O 자리가 CH2가 돼요. Zn(Hg), HCl과 결과가 같지만 이쪽은 염기 조건이에요.'])
for i,(rg,r,n) in enumerate((('Ph3P=CH2','C','CH2'),('Ph3P=CHCH3','CC','CHCH3'))):
    Rn(f'wit{i}','Wittig: C=O를 C=C로',[(39,8)],rg,(lambda r:lambda S:rxo(co+f'>>[C:1]=C{r[1:]}',S))(r),KT[:8],[(lambda S,r=r:rxo(co+f'>>[C:1]([O:2])C{r[1:]}',S),'O가 남았어요. Wittig에서는 O가 P와 함께 떠나요.'),(lambda S,r=r:rxo(co+f'>>[C:1]C{r[1:]}',S),'C=C가 남아야 해요.'),(lambda S,r=r:rxo(co+f'>>[C:1]=CC{r[1:]}',S),'탄소가 하나 많아요.'),(lambda S,r=r:rxo(co+f'>>[C:1]=[P](c9ccccc9)(c8ccccc8)c7ccccc7',S),'P는 O를 데리고 떠나요.')],
     [(rg.replace('=CH2','')[:4]+', CH3OH' if 0 else 'CH3MgBr, ether; then H3O+','alcohol이 돼요.'),('H2, Pd/C','환원제예요.'),('NaBH4, CH3OH','alcohol이 돼요.'),('CH3NH2, H+','C=N이 생겨요.')],
     [f'ylide의 {n} 탄소가 C=O의 탄소를 쳐요.','P와 O가 만나 사각 고리를 이룬 뒤 Ph3P=O로 떠나요.',f'C=O의 O 자리에 {n}이 들어가 C=C가 돼요. 자리가 정확해서 좋아요.'],h='C=O의 O를 통째로 바꿔 넣으세요.')
EN=['CC(=O)C=C','O=C1C=CCCC1','CC(C)=CC(C)=O','CC=CC(C)=O','O=C1C=CCC1','O=C(C=CC1=CC=CC=C1)C1=CC=CC=C1']
en1='[CX3:4]=[CX3:3][CX3:1]=[OX1:2]'
Rn('gil','cuprate: 1,4 첨가',[(39,4),(45,2)],'1) (CH3)2CuLi, ether; 2) H3O+',lambda S:rxo(en1+'>>C[C:4][C:3][C:1]=[O:2]',S),EN,[(lambda S:rxo(en1+'>>[C:4]=[C:3][C:1](C)[O:2]',S),'C=O에 바로 붙은 1,2 첨가예요. CH3Li나 CH3MgBr이 잘하는 일이에요.'),(lambda S:rxo(en1+'>>[C:4][C:3](C)[C:1]=[O:2]',S),'CH3는 β 탄소에 붙어요. 이 그림은 α 탄소예요.'),(lambda S:rxo(en1+'>>[C:4][C:3][C:1]=[O:2]',S),'CH3가 붙지 않은 그림이에요.')],
 [('1) CH3Li, ether; 2) H3O+','C=O의 탄소에 바로 붙어요.'),('NaBH4, CH3OH','C=O가 줄어요.'),('CH3I, NaOH','β 탄소에 CH3가 붙지 않아요.')],
 ['C=C와 C=O가 이어져 있으면 β 탄소도 +를 띠어요.','cuprate는 무른 친핵체라 β 탄소를 골라요.','CH3가 β 탄소에 붙고 C=O는 되살아나요.'],lv=4,h='C=O의 탄소가 1번이면 β 탄소는 몇 번째인가요?')
Rn('meli','CH3Li: 1,2 첨가',[(39,4),(45,2)],'1) CH3Li, ether; 2) H3O+',lambda S:rxo(en1+'>>[C:4]=[C:3][C:1](C)[O:2]',S),EN,[(lambda S:rxo(en1+'>>C[C:4][C:3][C:1]=[O:2]',S),'β 탄소에 붙은 1,4 첨가예요. 그것은 cuprate의 결과예요.'),(lambda S:rxo(en1+'>>[C:4]=[C:3][C:1][O:2]',S),'CH3가 아니라 H가 붙은 그림이에요.'),(lambda S:rxo(en1+'>>[C:4][C:3][C:1](C)[O:2]',S),'C=C는 그대로 남아요.')],
 [('1) (CH3)2CuLi, ether; 2) H3O+','β 탄소에 붙어요.'),('NaBH4, CH3OH','H가 붙어요.'),('CH3I, K2CO3','C=O에 붙지 않아요.')],
 ['CH3Li의 탄소는 아주 센 친핵체예요.','+ 성격이 가장 큰 C=O의 탄소를 바로 쳐요.','C=C는 그대로 남아 allyl 자리에 OH가 달린 alcohol이 돼요.'],lv=4)
# 산 식구
AC=['CCC(=O)O','O=C(O)C1=CC=CC=C1','CC(C)C(=O)O','CCCC(=O)O','O=C(O)CC1=CC=CC=C1','O=C(O)C1CCCCC1','CC(=O)O','CC1=CC=C(C(=O)O)C=C1']
ac='[CX3:1](=[OX1:2])[OX2H:3]'
Rn('fis','Fischer ester 만들기',[(41,4)],'CH3OH, H2SO4',ac+'>>[C:1](=[O:2])OC',AC,[(ac+'>>[C:1](=[O:2])C','O가 하나 빠졌어요. ketone이 되지는 않아요.'),(ac+'>>[C:1](O)(OC)[O:2]','사면체 중간체예요. 물이 빠져야 해요.'),(ac+'>>[C:1](OC)','C=O까지 사라진 ether예요.'),(ac+'>>[C:1](=[O:2])OCC','CH3OH는 탄소가 하나예요.')],
 [('CH3OH, NaOH','염기는 산에서 H⁺를 떼어 반응성이 죽은 carboxylate를 만들어요.'),('SOCl2','산 염화물이 돼요.'),('1) LiAlH4; 2) H3O+','1차 alcohol이 돼요.'),('CH3NH2, 25 °C','염이 생길 뿐이에요.')],
 ['산이 C=O의 O에 H⁺를 달아 탄소를 깨워요.','CH3OH가 그 탄소에 붙고 물이 떠나요.','OH가 OCH3로 바뀐 ester가 돼요. 평형이라 CH3OH를 많이 써요.'])
Rn('acsoc','산 염화물 만들기',[(41,4),(41,5)],'SOCl2',ac+'>>[C:1](=[O:2])Cl',AC,[(ac+'>>[C:1]Cl','C=O까지 사라졌어요. 바뀌는 것은 OH뿐이에요.'),(ac+'>>[C:1](=[O:2])OCl','O–Cl이 아니라 C–Cl이 생겨요.'),(ac+'>>[C:1](=[O:2])OS(=O)Cl','중간체예요. Cl⁻가 이 기를 밀어내요.')],
 [('HCl, H2O','OH⁻는 나쁜 이탈기라 Cl로 바뀌지 않아요.'),('Cl2, light','C–H에 Cl이 들어가요.'),('NaCl','Cl⁻는 carboxylic acid와 반응하지 않아요.')],
 ['SOCl2가 OH를 좋은 이탈기로 바꿔요.','Cl⁻가 C=O의 탄소에 붙고 이탈기가 떠나요.','SO2와 HCl이 기체로 날아가고 산 염화물이 남아요.'])
Rn('aclah','산을 alcohol로',[(41,4),(37,6)],'1) LiAlH4, ether; 2) H3O+',ac+'>>[C:1][O:3]',AC,[(ac+'>>[C:1]=[O:2]','aldehyde에서 멈추지 않아요.'),(ac+'>>[C:1]','O가 모두 사라진 그림이에요.'),(ac+'>>[C:1]([O:2])[O:3]','한 탄소에 OH 둘이면 물이 빠져요. 더 줄어들어요.')],
 [('NaBH4, CH3OH','carboxylic acid에는 힘이 모자라요.'),('H2, Pd/C','보통 조건에서 COOH는 끄떡없어요.'),('PCC, CH2Cl2','산화제예요.')],
 ['LiAlH4는 COOH까지 환원하는 센 시약이에요.','H⁻가 두 번 들어가고 O 하나가 떠나요.','COOH 자리가 CH2OH가 돼 1차 alcohol이 남아요.'])
CL=['CC(=O)Cl','O=C(Cl)C1=CC=CC=C1','CCC(=O)Cl','CC(C)C(=O)Cl','O=C(Cl)C1CCCCC1','CCCC(=O)Cl']
cl='[CX3:1](=[OX1:2])Cl'
Rn('clam','산 염화물과 amine',[(41,5),(42,7),(42,2)],'(CH3)2NH (2 equiv)',cl+'>>[C:1](=[O:2])N(C)C',CL,[(cl+'>>[C:1](Cl)([O:2])N(C)C','사면체 중간체예요. Cl⁻가 떠나야 해요.'),(cl+'>>[C:1](=N(C)C)Cl'.replace('=N(C)C','=[N+](C)C'),'C=O는 되살아나요.'),(cl+'>>[C:1](=[O:2])C','N이 아니라 C가 붙은 그림이에요.'),(cl+'>>[C:1](=[O:2])O','물이 들어가면 이렇게 돼요.')],
 [('(CH3)3N','N에 H가 없어 amide가 되지 못해요.'),('CH3OH, pyridine','ester가 돼요.'),('H2O','carboxylic acid가 돼요.')],
 ['amine의 N이 C=O의 탄소를 쳐요.','C=O가 되살아나면서 Cl⁻가 떠나요.','생긴 HCl을 둘째 amine이 받아요. 그래서 2당량이 필요해요.'])
Rn('cles','산 염화물과 alcohol',[(41,5),(41,6)],'CH3CH2OH, pyridine',cl+'>>[C:1](=[O:2])OCC',CL,[(cl+'>>[C:1](=[O:2])CCO','C가 아니라 O가 탄소를 쳐요.'),(cl+'>>[C:1](=[O:2])CC','O가 빠졌어요.'),(cl+'>>[C:1](OCC)(OCC)[O:2]','Cl⁻가 떠나면 C=O가 되살아나 한 번에서 멈춰요.')],
 [('CH3CH2NH2 (excess)','amide가 돼요.'),('H2O','carboxylic acid가 돼요.'),('CH3CH2MgBr (excess)','3차 alcohol이 돼요.')],
 ['alcohol의 O가 C=O의 탄소를 쳐요.','C=O가 되살아나면서 가장 좋은 이탈기 Cl⁻가 떠나요.','ester가 되고, pyridine이 HCl을 받아 줘요.'])
Rn('sap','ester를 염기로 쪼개기',[(42,0),(42,6)],'1) NaOH, H2O; 2) H3O+',es+'>>[C:1](=[O:2])O.[O:3][C:4]',ES,[(es+'>>[C:1][O:2].[O:3][C:4]','환원된 그림이에요. 환원제가 없어요.'),(es+'>>[C:1]=[O:2].[O:3][C:4]','aldehyde가 아니라 OH가 들어온 산이 돼요.'),(es+'>>[C:1](=[O:2])[O:3].[C:4]','끊어지는 것은 C=O의 탄소와 O 사이예요.')],
 [('1) LiAlH4; 2) H3O+','alcohol 둘이 돼요.'),('NaBH4, CH3OH','ester는 거의 반응하지 않아요.'),('CH3MgBr (excess); then H3O+','3차 alcohol이 돼요.')],
 ['OH⁻가 C=O의 탄소에 붙고 RO⁻가 떠나요.','RO⁻가 생긴 산에서 H⁺를 떼어 carboxylate가 돼요. 그래서 되돌아가지 않아요.','H3O+를 넣으면 carboxylic acid와 alcohol이 나와요.'],h='C=O의 탄소와 OR 사이를 자르세요.')
AD=['CCC(N)=O','NC(=O)C1=CC=CC=C1','CC(=O)NC','CC(=O)N(C)C','CC(C)C(N)=O','CNC(=O)C1=CC=CC=C1','O=C1CCCCN1']
Rn('amlah','amide를 amine으로',[(42,7),(42,2),(46,2)],'1) LiAlH4, ether; 2) H2O','[CX3:1](=[OX1:2])[N:3]>>[C:1][N:3]',AD,[('[CX3:1](=[OX1:2])[N:3]>>[C:1]([O:2])[N:3]','O가 남았어요. amide에서는 O가 떠나요.'),('[CX3:1](=[OX1:2])[N;!R:3]>>[C:1][O:2]','떠나는 것은 N이 아니라 O예요.'),('[CX3:1](=[OX1:2])[N;!R:3]>>[C:1]=[O:2]','aldehyde가 아니에요. N이 남아요.'),('[CX3:1](=[OX1:2])[N:3]>>[C:1](=[O:2])[N:3]C','CH3가 새로 붙을 까닭이 없어요.')],
 [('NaBH4, CH3OH','amide에는 힘이 모자라요.'),('H3O+, heat','carboxylic acid와 amine으로 쪼개져요.'),('Br2, NaOH','Hofmann 자리옮김으로 탄소가 하나 줄어요.')],
 ['LiAlH4의 H⁻가 C=O의 탄소에 붙어요.','N보다 O가 Al과 함께 떠나요. ester와 다른 점이에요.','C=O가 CH2로 바뀐 amine이 돼요. 탄소 수는 그대로예요.'])
Rn('hofr','Hofmann 자리옮김',[(46,3)],'Br2, NaOH, H2O','[#6:4][CX3](=O)[NH2:3]>>[#6:4][N:3]',['CCC(N)=O','NC(=O)C1=CC=CC=C1','CC(C)C(N)=O','NC(=O)CC1=CC=CC=C1','NC(=O)C1CCCCC1','CCCC(N)=O'],[('[#6:4][CX3:1](=O)[NH2:3]>>[#6:4][C:1][N:3]','탄소가 하나 많아요. CO2로 하나가 빠져요.'),('[#6:4][CX3:1](=O)[NH2:3]>>[#6:4][C:1](=O)[N:3]Br','중간체예요. 여기서 더 나아가요.'),('[#6:4][CX3:1](=O)[NH2:3]>>[#6:4][C:1](=O)O','물로 쪼갠 결과예요.')],
 [('1) LiAlH4; 2) H2O','탄소 수가 그대로인 amine이 돼요.'),('H3O+, heat','carboxylic acid가 돼요.'),('SOCl2','물이 빠져 nitrile이 돼요.')],
 lambda S,P:['N에 Br이 붙고, 염기가 남은 H를 떼요.','R이 C에서 N으로 옮겨 가며 Br⁻가 떠나 isocyanate(R–N=C=O)가 돼요.',f'물이 붙고 CO2가 빠져 탄소가 {nC(S)}개에서 {nC(P)}개로 줄어든 1차 amine이 돼요.'],lv=4,h='C=O의 탄소는 CO2로 떠나요.')
# enolate
Rn('abr','산에서 α-bromination',[(43,1)],'Br2, CH3COOH',lambda S:rxo('[CX4;!H0:3][CX3:1]=[OX1:2]>>Br[C:3][C:1]=[O:2]',S),['CC(=O)C1=CC=CC=C1','O=C1CCCCC1','CC(C)=O','CCC(=O)CC','O=C1CCCC1','CC(=O)C(C)(C)C'],[(lambda S:rxo('[CX4;H2,H3:3][CX3:1]=[OX1:2]>>BrC(Br)[C:1]=[O:2]',S) if hasc(S,'[CH3]C=O') else rxo('[CX4;H2:3][CX3:1]=[OX1:2]>>Br[C:3](Br)[C:1]=[O:2]',S),'산에서는 하나 붙으면 느려져 멈춰요.'),(lambda S:rxo('[CX4;!H0:4][CX4:3][CX3:1]=[OX1:2]>>Br[C:4][C:3][C:1]=[O:2]',S) or rxo('[cH:4][c:5][c:3][CX3:1]=[OX1:2]>>[c:4](Br)[c:5][c:3][C:1]=[O:2]',S),'α 탄소가 아니라 그보다 먼 자리예요.'),(lambda S:rxo('[CX3:1]=[OX1:2]>>[C:1](Br)[O:2]',S),'Br은 C=O의 탄소에 붙지 않아요.'),(lambda S:rxo('[CX3:1]=[OX1:2]>>[C:1](Br)Br',S),'C=O는 그대로 남아요.')],
 [('Br2, light','radical 조건이에요.'),('NaBr, H2O','Br⁻에는 받아들일 전자가 없어요.') if 0 else ('NaBr, H2O','Br⁻는 친전자체가 아니에요.'),('PBr3','OH를 Br로 바꾸는 시약이에요.')],
 ['산이 C=O를 enol로 바꿔요.','enol의 α 탄소가 Br2를 쳐요.','C=O 바로 옆 탄소에 Br이 하나 들어가요. Br이 붙으면 enol이 잘 안 생겨 멈춰요.'],h='C=O 바로 옆 탄소가 α예요.')
Rn('halof','haloform: CH3를 떼어 내기',[(43,3)],'1) I2, NaOH; 2) H3O+',lambda S:rxo('[CH3][CX3:1]=[OX1:2]>>O[C:1]=[O:2]',S),['CC(=O)C1=CC=CC=C1','CCC(C)=O','CC(=O)C(C)C','CC(=O)C1CCCCC1','CCCC(C)=O','CC(=O)C(C)(C)C'],[(lambda S:rxo('[CH3:3][CX3:1]=[OX1:2]>>I[C:3][C:1]=[O:2]',S),'염기에서는 하나로 멈추지 않아요.'),(lambda S:rxo('[CH3:3][CX3:1]=[OX1:2]>>[C:1]=[O:2]',S),'aldehyde가 아니라 OH⁻가 들어와 산이 돼요.'),(lambda S:rxo('[CH3:3][CX3:1]=[OX1:2]>>IC(I)(I)[C:1]=[O:2]',S),'CI3⁻는 떠날 수 있어요. OH⁻가 밀어내요.')],
 [('I2, CH3COOH','α에 I가 하나 붙고 멈춰요.') if 0 else ('Br2, CH3COOH','α에 Br이 하나 붙고 멈춰요.'),('NaBH4, CH3OH','alcohol이 돼요.'),('PCC, CH2Cl2','ketone은 더 산화되지 않아요.')],
 ['염기가 CH3의 H를 하나씩 떼고 I가 세 번 붙어 CI3가 돼요.','OH⁻가 C=O에 붙고 CI3⁻가 떠나요.','CH3가 CHI3로 떨어지고 남은 쪽은 탄소가 하나 적은 carboxylic acid가 돼요.'],lv=4,h='CH3–C=O가 있나요?')
Rn('lda','LDA로 α에 탄소 붙이기',[(43,4),(43,8)],'1) LDA, THF, −78 °C; 2) CH3I',lambda S:rxo('[CX4;!H0:3][CX3,CX2:1]=,#[O,N:2]>>[C:3](C)[C:1]=[O:2]',S) if not hasc(S,'C#N') else rxo('[CX4;!H0:3][C:1]#[N:2]>>[C:3](C)[C:1]#[N:2]',S),['O=C1CCCCC1','CCC(=O)OC','CC(=O)C1=CC=CC=C1','O=C1CCCC1','CC(=O)OCC','CCC#N','CCC(=O)C1=CC=CC=C1','CC(C)C(=O)OC'],[(lambda S:rxo('[CX3:1]=[OX1:2]>>[C:1](C)[O:2]',S),'CH3⁻가 아니라 CH3I를 썼어요. C=O에 붙지 않아요.'),(lambda S:rxo('[CX4;!H0:3][CX3:1]=[OX1:2]>>[C:3]=[C:1]OC',S),'O에 붙은 그림이에요. CH3I와는 C에 붙어요.'),(lambda S:rxo('[CX4;!H0:4][CX4:3][CX3:1]=[OX1:2]>>C[C:4][C:3][C:1]=[O:2]',S),'α가 아니라 β 탄소예요.'),(lambda S:rxo('[CX3:1]=[OX1:2]>>[C:1](N(C(C)C)C(C)C)[O:2]',S),'LDA는 너무 커서 C=O를 치지 못해요. 염기로만 일해요.'),(lambda S:rxo('[C:1]#[N:2]>>[C:1](C)=[N:2]',S),'CH3⁻가 아니라 CH3I예요. C≡N에 붙지 않아요.'),(lambda S:rxo('[CX4;H2,H3:4][CX4:3][C:1]#[N:2]>>C[C:4][C:3][C:1]#[N:2]',S),'α가 아니라 β 탄소예요.'),(lambda S:rxo('[C:1]#[N:2]>>[C:1](=O)[N:2]',S),'물이 붙은 그림이에요.')],
 [('CH3I, NaOH, H2O','OH⁻로는 enolate가 조금만 생기고 CH3I가 물과 섞여 망가져요.') if 0 else ('CH3I, 25 °C','염기가 없으면 반응할 음이온이 없어요.'),('CH3MgBr; then H3O+','C=O나 C≡N의 탄소에 붙어요.'),('1) LDA; 2) H3O+','H⁺가 도로 붙어 출발 물질로 돌아와요.')],
 ['LDA는 크고 센 염기라 α 탄소의 H만 깨끗이 떼어요.','생긴 enolate(또는 nitrile 음이온)의 α 탄소가 CH3I를 SN2로 쳐요.','α 탄소에 CH3가 하나 붙어요.'],h='가장 산성인 H는 어디에 있나요?')
for i,(rg,r) in enumerate((('CH3CH2Br','CC'),('PhCH2Br','CC9=CC=CC=C9'),('CH3CH2CH2Br','CCC'),('CH2=CHCH2Br','CC=C'),('(CH3)2CHCH2Br','CC(C)C'),('CH3Br','C'))):
    if not i:fm=F('malo','malonic acid와 acetoacetic ester 합성',[(43,5),(43,8)])
    for nm,S,x in(('malonic','CCOC(=O)CC(=O)OCC','OC(=O)C'),('aceto','CCOC(=O)CC(C)=O','CC(=O)C')):
        p=x+r;base=S.replace('CC(=O)','C(%s)C(=O)'%r,1) if 0 else None
        k=rx('[CH2:1]([C:2]=[O:5])[C:3]=[O:4]>>[C:1](%s)([C:2]=[O:5])[C:3]=[O:4]'%r,S)[0]
        o=[('§'+p,),('§'+k,None,'가운데 탄소에 붙기만 했어요. 산과 열로 CO2를 빼는 단계가 남았어요.'),('§'+x.rstrip('C')+r.lstrip() if 0 else '§'+('OC(=O)' if nm=='malonic' else 'CC(=O)')+r,None,'탄소가 하나 모자라요. 가운데 CH2의 탄소가 남아요.'),('§'+('OC(=O)C(C(=O)O)' if nm=='malonic' else 'OC(=O)C(C(C)=O)')+r,None,'COOH와 C=O가 한 탄소를 사이에 두면 가열할 때 CO2가 빠져요.')]
        L=['C=O 둘 사이의 H는 아주 산성이라 NaOEt로 떼어요.',f'생긴 음이온이 {rg}를 SN2로 쳐서 가운데 탄소에 붙어요.',('ester 둘이 산이 되고, 하나가 CO2로 떠나 R–CH2–COOH가 남아요.' if nm=='malonic' else 'ester가 산이 되고 CO2로 떠나 R–CH2–COCH3가 남아요.')]
        fm.ch('What is the final product?','마지막에 남는 생성물은 무엇일까요?',o,L,lv=4,h='마지막 단계에서 CO2가 빠져요.',rxn=[S,f'1) NaOEt; 2) {rg}; 3) H3O+, heat'])
        AL=[q for q in('CH3CH2Br','PhCH2Br','CH3CH2CH2Br','CH2=CHCH2Br','(CH3)2CHCH2Br','CH3Br') if q!=rg];fm.r.shuffle(AL)
        fm.ch('Which alkyl halide is needed in step 2?','2단계에 필요한 alkyl halide는 무엇일까요?',[(rg,)]+[(q,None,'이것을 쓰면 다른 가지가 붙어요.') for q in AL[:3]],[('생성물에서 COOH와 CH2 하나를 떼어 보세요.' if nm=='malonic' else '생성물에서 CH3–CO–CH2를 떼어 보세요.')+' 그 부분은 출발 물질에서 왔어요.','남은 조각이 halide에서 온 부분이에요.'],lv=5,rxn=[S,'1) NaOEt; 2) ?; 3) H3O+, heat',p])
AL2=[('CC=O','ethanal'),('CCC=O','propanal'),('CCCC=O','butanal'),('O=CCC1=CC=CC=C1',''),('CC(C)CC=O','')]
def ald(S,k):
    a=rxo('[CX4;H2,H3:3][CX3;H1:1]=[OX1:2].[CX3;H1:4]=[OX1:5]>>[O:5][C:4][C:3][C:1]=[O:2]',S+'.'+S) if 0 else None
    r=_=AllChem.ReactionFromSmarts('[CX4;H2,H3:3][CX3;H1:1]=[OX1:2].[CX3;H1:4]=[OX1:5]>>[O:5][C:4][C:3][C:1]=[O:2]').RunReactants((M(S),M(S)))
    p=r[0][0];Chem.SanitizeMol(p);p=Chem.MolToSmiles(p)
    return p if k==0 else rxo('[OX2H][C:4][C:3][C:1]=[O:2]>>[C:4]=[C:3][C:1]=[O:2]',p)
for k,(rg,ko) in enumerate((('NaOH, H2O, 5 °C','aldol: 이어 붙이기'),('NaOH, H2O, heat','aldol 축합: 물까지 빼기'))):
    Rn(f'aldol{k}',ko,[(44,0),(44,6)] if k==0 else [(44,2),(44,6)],rg,(lambda k:lambda S:ald(S,k))(k),[a for a,_ in AL2],[(lambda S,k=k:ald(S,1-k),'가열하지 않으면 물이 빠지지 않아요.' if k==0 else '가열하면 물이 빠져 C=C가 생겨요.'),(lambda S:rxo('[CX3;H1:1]=[OX1:2]>>[C:1](=[O:2])O',S),'산화된 그림이에요. 산화제가 없어요.'),(lambda S:rxo('[CX3;H1:1]=[OX1:2]>>[C:1](O)[O:2]',S),'물이 붙은 hydrate예요. C–C가 생기지 않았어요.'),(lambda S:rxo('[CX4;!H0:3][CX3;H1:1]=[OX1:2]>>O[C:3][C:1]=[O:2]',S),'α에 OH가 붙지 않아요. α 탄소는 C=O를 쳐요.')],
     [('PCC, CH2Cl2','산화제예요.'),('NaBH4, CH3OH','C=O가 줄어요.'),('Br2, CH3COOH','α에 Br이 붙어요.')],
     lambda S,P,k=k:['OH⁻가 α 탄소의 H를 떼어 enolate를 만들어요.','enolate의 α 탄소가 다른 분자의 C=O 탄소를 쳐요. 탄소가 '+str(nC(S))+'개씩 두 분자라 '+str(nC(P))+'개가 돼요.','OH는 C=O에서 세어 β 탄소에 있어요.' if k==0 else '가열하면 β의 OH와 α의 H가 물로 빠져 C=O와 이어진 C=C가 돼요.'],lv=4,h='한 분자의 α 탄소와 다른 분자의 C=O 탄소를 이으세요.')
def cross(S):
    r=AllChem.ReactionFromSmarts('[CX4;H2,H3:3][CX3:1](=[OX1:2])[#6,#1:7].[c:8][CX3;H1:4]=[OX1:5]>>[c:8][C:4]=[C:3][C:1](=[O:2])[*:7]').RunReactants((M(S),M('O=Cc1ccccc1')))
    p=r[0][0];Chem.SanitizeMol(p);return can(Chem.MolToSmiles(p),False)
def crossn(S,sm):
    r=AllChem.ReactionFromSmarts(sm).RunReactants((M(S),M('O=Cc1ccccc1')))
    if not r:return None
    p=r[0][0]
    try:Chem.SanitizeMol(p);return can(Chem.MolToSmiles(p),False)
    except Exception:return None
Rn('caldol','섞은 aldol: benzaldehyde와',[(44,4),(44,7)],'PhCHO, NaOH, heat',cross,['CC(=O)C1=CC=CC=C1','CC(=O)C(C)(C)C','O=C1CCC2=CC=CC=C21','CC(=O)C1=CC=C(OC)C=C1','CC(=O)C1=CC=C(Cl)C=C1','CC(=O)C1=CC=CO1'],[(lambda S:crossn(S,'[CX4;H2,H3:3][CX3:1](=[OX1:2])[#6,#1:7].[c:8][CX3;H1:4]=[OX1:5]>>[c:8][C:4]([O:5])[C:3][C:1](=[O:2])[*:7]'),'가열하면 물이 빠져요. 고리와 이어지니 더 잘 빠져요.'),(lambda S:crossn(S,'[CX4;H2,H3:3][CX3:1](=[OX1:2])[#6,#1:7].[c:8][CX3;H1:4]=[OX1:5]>>[c:8][C:4](=[O:5])[C:3][C:1](=[O:2])[*:7]'),'C=O가 둘이 되는 것은 ester를 쓰는 Claisen이에요.'),(lambda S:crossn(S,'[CX4;H2,H3:3][CX3:1](=[OX1:2])[#6,#1:7].[c:8][CX3;H1:4]=[OX1:5]>>[c:8][C:4][C:3][C:1](=[O:2])[*:7]'),'C=C까지 줄어든 그림이에요. 환원제가 없어요.')],
 [('PhCOOH, NaOH, heat','carboxylate는 C=O로 반응하지 않아요.') if 0 else ('PhCO2CH3, NaOEt; then H3O+','C=O가 둘인 1,3-diketone이 돼요.'),('PhCH2Br, NaOH','C=C가 생기지 않아요.'),('PhMgBr; then H3O+','C=O의 탄소에 Ph가 붙어요.')],
 ['PhCHO에는 α-H가 없어요. 그래서 C=O로만 일하고 생성물이 하나로 모여요.','ketone의 α 탄소가 PhCHO의 C=O를 쳐요.','물이 빠지며 고리, C=C, C=O가 한 줄로 이어져요.'],lv=4,h='α-H가 없는 쪽을 찾으세요.')
def clai(S,sm='[C:3][C:1](=[O:2])[O:7][C:8].[C:9][C:4](=[O:5])[O][C]>>[C:9][C:4](=[O:5])[C:3][C:1](=[O:2])[O:7][C:8]'):
    r=AllChem.ReactionFromSmarts(sm.replace('[C:3][C:1]','[CX4;!H0:3][C:1]',1)).RunReactants((M(S),M(S)));z=set()
    for p in r:
        try:Chem.SanitizeMol(p[0]);z.add(can(Chem.MolToSmiles(p[0]),False))
        except Exception:pass
    return sorted(z)[0] if z else None
Rn('claisen','Claisen 축합',[(45,0),(45,6)],'1) NaOEt, EtOH; 2) H3O+',clai,['CCOC(C)=O','CCOC(=O)CC','CCOC(=O)CCC','CCOC(=O)CC1=CC=CC=C1','CCOC(=O)CCCC'],[(lambda S:clai(S,'[C:3][C:1](=[O:2])[O:7][C:8].[C:9][C:4](=[O:5])[O][C]>>[C:9][C:4]([O:5])[C:3][C:1](=[O:2])[O:7][C:8]'),'aldol처럼 OH가 남은 그림이에요. ester는 OR이 떠나 C=O가 되살아나요.'),(lambda S:rxo('[CX3:1](=[O:2])[O:3][C:4]>>[C:1](=[O:2])O',S),'물로 쪼갠 결과예요. 여기서는 염기가 EtO⁻라 잇기가 일어나요.'),(lambda S:rxo('[CX3:1](=[O:2])[OX2:3][CH2][CH3]>>[C:1](=[O:2])[O:3]',clai(S)),'ester가 산으로 바뀐 그림이에요. 여기서는 ester로 남아요.'),(lambda S:rxo('[CX4;!H0:3][C:1](=[O:2])[O:7]>>CC[C:3][C:1](=[O:2])[O:7]',S),'EtO⁻는 염기로 일해요. CH2CH3를 넘기지 않아요.')],
 [('1) NaOH, H2O; 2) H3O+','ester가 산으로 쪼개져요.'),('1) LiAlH4; 2) H3O+','alcohol이 돼요.'),('1) LDA; 2) CH3I','α에 CH3가 붙어요.')],
 ['EtO⁻가 α 탄소의 H를 떼어 ester enolate를 만들어요.','α 탄소가 다른 ester의 C=O를 치고 EtO⁻가 떠나요.','C=O 둘이 한 탄소를 사이에 둔 β-keto ester가 돼요.'],lv=4,h='aldol과 달리 OR이 떠나요.')
def dieck(S):
    r=rx('[CX4;!H0:3]([C:1](=[O:2])[O:7][C:8])[C:10][C:11][C:12][C:4](=[O:5])[O]CC>>[C:3]1([C:1](=[O:2])[O:7][C:8])[C:10][C:11][C:12][C:4]1(=[O:5])',S) or rx('[CX4;!H0:3]([C:1](=[O:2])[O:7][C:8])[C:10][C:11][C:12][C:13][C:4](=[O:5])[O]CC>>[C:3]1([C:1](=[O:2])[O:7][C:8])[C:10][C:11][C:12][C:13][C:4]1(=[O:5])',S);return r[0] if r else None
fd=F('ring','고리를 만드는 aldol과 Dieckmann',[(44,5),(45,1)])
for S,p,n,rg,w in(('CC(=O)CCCCC=O',None,0,0,0),):pass
IN=[('CC(=O)CCC(C)=O','CC1=CC(=O)CC1',5),('CC(=O)CCCC(C)=O','CC1=CC(=O)CCC1',6),('CCC(=O)CCC(C)=O','CC1=C(C)C(=O)CC1',5),('O=C(CCC(=O)C1=CC=CC=C1)C','O=C1C=C(C2=CC=CC=C2)CC1',5)]
for S,p,n in IN:
    W=[('§'+(rxo('[CX4;H3:3][C:1](=[O:2])[C:4]>>O=[C:1]([C:4])[C:3]O',S) or S),None,'고리가 생기지 않았어요.'),('§'+S,None,'출발 물질이에요.')]
    a=rxo('[C;R:1]=[C;R:2]>>[C:1](O)[C:2]',p);b=[x for x in rx('[C;R:1]=[C;R:2]>>[C:1](O)[C:2]',p) if hasc(x,'[OX2H][C;R][C;R][C;R]=O')]
    fd.ch('What is the major product after heating?','가열하면 주로 무엇이 될까요?',[('§'+p,)]+([('§'+b[0],None,'가열하면 β의 OH가 물로 빠져요.')] if b else [])+[('§'+rxo('[C;R:1]=[C;R:2]>>[C:1][C:2]',p),None,'C=C가 남아야 해요. 환원제가 없어요.')]+W,[f'C=O가 둘인 분자예요. 한쪽 α 탄소가 다른 쪽 C=O를 쳐요.',f'고리 크기를 세면 {n}각이 되는 길이 가장 편해요. 3각이나 4각이 되는 길은 버려요.','물이 빠져 고리 안에 C=O와 이어진 C=C가 생겨요.'],lv=5,h='α 탄소에 번호를 매기고 몇 각 고리가 되는지 세세요.',rxn=[S,'NaOH, H2O, heat'])
    fd.num('How many atoms are in the new ring?','새로 생긴 고리는 몇 각일까요?',n,'atoms',['α 탄소부터 C=O의 탄소까지 차례로 세세요.',f'{n}개가 돌아 {n}각 고리가 돼요. 5각과 6각이 가장 편해요.'],lv=4,m=S,key=[S,'n'])
for S,n in(('CCOC(=O)CCCCC(=O)OCC',5),('CCOC(=O)CCCCCC(=O)OCC',6),('CCOC(=O)CCC(C)CC(=O)OCC',5)):
    p=dieck(S);assert p,S
    fd.ch('What is the Dieckmann product?','Dieckmann 축합의 생성물은 무엇일까요?',[('§'+p,),('§'+rxo('[C;R:3]([C:1](=[O:2])[O:7][C:8])>>[C:3]',p),None,'ester 하나는 고리에 남아요. 이것은 CO2까지 뺀 뒤의 모습이에요.'),('§'+rxo('[C;R:1]=[O:2]>>[C:1][O:2]',p),None,'EtO⁻가 떠나 C=O가 되살아나요.'),('§'+can(S.replace('OCC','O',1).replace('CCOC(=O)','OC(=O)',1)),None,'물로 쪼갠 결과예요.')],['ester가 둘인 분자라 자기 안에서 Claisen이 일어나요.','한쪽 α 탄소가 다른 쪽 C=O를 치고 EtO⁻가 떠나요.',f'{n}각 고리 ketone 옆에 ester가 하나 남아요.'],lv=5,rxn=[S,'1) NaOEt, EtOH; 2) H3O+'])
    fd.num('How many atoms are in the new ring?','새로 생긴 고리는 몇 각일까요?',n,'atoms',['α 탄소에서 반대쪽 C=O의 탄소까지 세세요.',f'{n}개예요. 그래서 {n}각 고리가 돼요.'],lv=4,m=S,key=[S,'n'])
fm=F('mich','Michael 첨가',[(45,2),(45,7)])
DON=[('CC(=O)CC(C)=O','C(C(C)=O)C(C)=O'),('CCOC(=O)CC(=O)OCC','C(C(=O)OCC)C(=O)OCC'),('CCOC(=O)CC(C)=O','C(C(C)=O)C(=O)OCC'),('CCOC(=O)CC#N','C(C#N)C(=O)OCC')]
ACC=[('C=CC(C)=O','ketone'),('C=CC(=O)OCC','ester'),('C=CC#N','nitrile'),('CC=CC(C)=O','ketone'),('O=C1C=CCCC1','ketone')]
for d,_ in DON:
    for a,_2 in ACC:
        R=lambda sm:(lambda r:(lambda p:(Chem.SanitizeMol(p),can(Chem.MolToSmiles(p),False))[1])(r[0][0]) if r else None)(AllChem.ReactionFromSmarts(sm).RunReactants((M(d),M(a))))
        A='[CX4;H2:1]([C:2]=,#[O,N:3])[C:4]=,#[O,N:5].[CX3:6]=[CX3:7][C:8]=,#[O,N:9]'
        k=lambda x:f'{A}>>[C:1]([C:2]~[*:3])([C:4]~[*:5]){x}'
        def mk(kind):
            w=Chem.RWMol(Chem.CombineMols(M(d),M(a)));n0=M(d).GetNumAtoms()
            i=M(d).GetSubstructMatch(Chem.MolFromSmarts('[CX4;H2]([C]=,#[O,N])[C]=,#[O,N]'))[0];b,al,c,o=[n0+x for x in M(a).GetSubstructMatch(Chem.MolFromSmarts('[CX3]=[CX3][C]=,#[O,N]'))]
            if kind=='14':w.GetBondBetweenAtoms(b,al).SetBondType(Chem.BondType.SINGLE);w.AddBond(i,b,Chem.BondType.SINGLE)
            elif kind=='al':w.GetBondBetweenAtoms(b,al).SetBondType(Chem.BondType.SINGLE);w.AddBond(i,al,Chem.BondType.SINGLE)
            elif kind=='12':
                e=w.GetBondBetweenAtoms(c,o);e.SetBondType(Chem.BondType.SINGLE if e.GetBondTypeAsDouble()==2 else Chem.BondType.DOUBLE);w.AddBond(i,c,Chem.BondType.SINGLE)
            elif kind=='db':w.AddBond(i,b,Chem.BondType.SINGLE)
            q=w.GetMol();Chem.SanitizeMol(q);return can(Chem.MolToSmiles(q),False)
        p=mk('14')
        fm.ch('What is the Michael adduct?','Michael 첨가 생성물은 무엇일까요?',[('§'+p,),('§'+mk('12'),None,'C=O나 C≡N에 바로 붙은 1,2 첨가예요. 안정한 음이온은 β 탄소를 골라요.'),('§'+mk('al'),None,'β가 아니라 α 탄소에 붙었어요. α는 +를 띠지 않아요.'),('§'+mk('db'),None,'C=C가 남아 있어요. 첨가되면 사라져요.')],['두 C=O(또는 CN) 사이의 H가 떨어져 안정한 음이온이 돼요.','이 탄소가 C=C의 β 탄소를 쳐요. C=O에서 두 칸 건너예요.','H⁺가 α 탄소에 붙고 C=O는 되살아나요.'],lv=4,h='주는 쪽은 C=O 둘 사이의 탄소예요.',rxn=[d+'.'+a,'NaOEt, EtOH'])
# amine
Rn('gab','Gabriel: azide 대신 phthalimide',[(46,7),(46,2)],'1) potassium phthalimide; 2) N2H4','[CX4;H1,H2,H3:1][Br]>>[C:1]N',['CCCBr','BrCC1=CC=CC=C1','CC(C)CBr','CCCCBr','C=CCBr','CC(C)CCBr'],[('[CX4;H1,H2,H3:1][Br]>>[C:1]N[C:1]' if 0 else '[CX4;H1,H2,H3:1][Br]>>[C:1]NC(=O)c1ccccc1C(=O)O','N2H4가 phthalimide 부분을 떼어 내요.'),('[CX4;H1,H2,H3:1][Br]>>[C:1]C#N','CN이 붙은 그림이에요. 탄소가 늘지 않아요.'),('[CX4;H1,H2,H3:1][Br]>>[C:1]NN','N2H4는 떼어 내는 일만 해요.'),(lambda S:e2of(S),'1차 halide라 치환이 일어나요.')],
 [('NH3 (1 equiv)','생긴 amine이 또 반응해 2차, 3차가 섞여요.'),('1) NaCN; 2) LiAlH4','탄소가 하나 더 많은 amine이 돼요.'),('1) phthalic anhydride; 2) H3O+, heat','무수물에는 N이 없어요. N⁻를 가진 phthalimide 염이라야 SN2가 돼요.'),('NaNO2, HCl','diazonium을 만드는 시약이에요.')],
 ['phthalimide의 N⁻가 1차 halide를 SN2로 쳐요. N에 H가 없어 한 번만 붙어요.','N2H4가 C=O 둘을 떼어 가요.','탄소 수가 그대로인 1차 amine만 깨끗이 남아요.'])
Rn('cnam','CN으로 한 칸 늘린 amine',[(46,7),(28,5)],'1) NaCN; 2) LiAlH4; 3) H2O','[CX4;H1,H2,H3:1][Br]>>[C:1]CN',['CCCBr','BrCC1=CC=CC=C1','CC(C)CBr','CCCCBr','CCBr','BrCC1CCCCC1'],[('[CX4;H1,H2,H3:1][Br]>>[C:1]N','탄소가 늘지 않았어요. 이것은 azide나 phthalimide의 결과예요.'),('[CX4;H1,H2,H3:1][Br]>>[C:1]C(=O)O','산이 되는 것은 물로 끝까지 분해할 때예요.'),('[CX4;H1,H2,H3:1][Br]>>[C:1]C#N','둘째 단계가 C≡N을 CH2NH2로 환원해요.')],
 [('1) NaN3; 2) LiAlH4; 3) H2O','탄소 수가 그대로인 amine이 돼요.'),('1) NaCN; 2) H3O+, heat','carboxylic acid가 돼요.'),('NH3 (excess)','탄소가 늘지 않아요.')],
 lambda S,P:['CN⁻이 SN2로 붙어 탄소가 하나 늘어요.','LiAlH4가 C≡N을 CH2–NH2로 환원해요.',f'탄소가 {nC(S)}개에서 {nC(P)}개가 된 1차 amine이에요.'],lv=4)
Rn('azam','azide로 같은 길이 amine',[(46,7),(28,5)],'1) NaN3; 2) LiAlH4; 3) H2O','[CX4;H1,H2,H3:1][Br]>>[C:1]N',['CCCBr','BrCC1=CC=CC=C1','CC(C)CBr','BrC1CCCCC1','CCC(C)Br','CCCCCBr'],[('[CX4;H1,H2,H3:1][Br]>>[C:1]CN','탄소가 하나 늘었어요. 그것은 NaCN의 결과예요.'),('[CX4;H1,H2,H3:1][Br]>>[C:1]N=[N+]=[N-]','둘째 단계에서 N2가 빠지고 NH2가 돼요.'),('[CX4;H1,H2,H3:1][Br]>>[C:1]NN','N은 하나만 남아요.')],
 [('1) NaCN; 2) LiAlH4; 3) H2O','탄소가 하나 늘어요.'),('NH3 (1 equiv)','여러 번 반응한 amine이 섞여요.'),('NaNO2, HCl','diazonium을 만드는 시약이에요.')],
 ['N3⁻가 halide를 SN2로 밀어내요.','LiAlH4가 azide를 환원하면 N2가 빠져나가요.','탄소 수가 그대로인 1차 amine만 남아요.'])
def aro(X):return f'[c:1][NH2]>>[c:1]{X}'
ARN=['NC1=CC=CC=C1','CC1=CC=C(N)C=C1','NC1=CC=C(Br)C=C1','CC1=CC=CC(N)=C1','COC1=CC=C(N)C=C1','NC1=CC=C([N+](=O)[O-])C=C1']
SA=[('CuBr','Br'),('CuCN, KCN','C#N'),('H3PO2',''),('H2O, heat','O'),('KI','I'),('CuCl','Cl')]
for i,(rg,X) in enumerate(SA):
    oth=[(aro(Y),f'{g.split(",")[0]}를 쓸 때의 생성물이에요.') for g,Y in SA if Y!=X]
    Rn(f'sand{i}','diazonium: 바꿔 끼우기',[(46,8),(46,4)] ,f'1) NaNO2, HCl; 2) {rg}',aro(X),ARN,oth+[('[c:1][NH2]>>[c:1]NN=O','첫 단계의 중간 모습이에요.')],[(f'1) NaNO2, HCl; 2) {g}',f'다른 기가 들어와요.') for g,Y in SA if Y!=X],
     ['NaNO2와 HCl이 NH2를 N≡N⁺로 바꿔요. diazonium이에요.','N2는 세상에서 가장 잘 떠나는 이탈기 가운데 하나예요.',{'':'H3PO2는 그 자리에 H를 넣어요. NH2를 지우는 방법이에요.'}.get(X,f'{rg.split(",")[0]}{"이" if rg[-1] in "l" else "가"} 그 자리에 새 기를 넣어요.')],h='2)의 시약이 무엇을 주는지 보세요.',f='pbd')
