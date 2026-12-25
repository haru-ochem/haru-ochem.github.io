# 문제 전에 먼저 배우는 이름 조각. 열쇠: (이름, 그림, 다른 이름, 설명). 그림의 *는 나머지 분자(R)
import re
C={
'butyl':('butyl','*CCCC','','탄소 4개가 곧게 이어진 치환기예요. 5개면 pentyl, 6개면 hexyl이에요.'),
'ipr':('propan-2-yl','*C(C)C','isopropyl','탄소 3개짜리인데 끝이 아니라 *가운데 탄소*로 붙었어요. 이름 속의 2는 이 치환기 안에서 2번 탄소로 붙었다는 뜻이에요.'),
'tbu':('tert-butyl','*C(C)(C)C','','탄소 하나에 CH3 셋이 붙은 치환기예요. 붙는 탄소까지 모두 4개예요.'),
'ibu':('2-methylpropyl','*CC(C)C','isobutyl','CH2로 붙고, 그다음 탄소에서 둘로 갈라져요. 탄소는 모두 4개예요.'),
'sbu':('butan-2-yl','*C(C)CC','sec-butyl','탄소 4개짜리 사슬이 끝이 아니라 *2번 탄소*로 붙었어요.'),
'cyc':('cyclohexyl','*C1CCCCC1','','고리가 통째로 치환기면 끝을 *-yl*로 바꿔요. 삼각 cyclopropyl, 사각 cyclobutyl, 오각 cyclopentyl이에요. 사슬보다 고리의 탄소가 적을 때 이렇게 불러요.'),
'xme':('bromomethyl','*CBr','','CH3의 H 하나가 Br로 바뀐 CH2Br이에요. Cl이면 chloromethyl이고, 이름에서는 괄호로 묶어요.'),
'cf3':('trifluoromethyl','*C(F)(F)F','','CH3의 H 셋이 모두 F로 바뀐 CF3예요.'),
'hme':('hydroxymethyl','*CO','','CH3의 H 하나가 OH로 바뀐 CH2OH예요.'),
'vinyl':('vinyl','*C=C','ethenyl','이중결합의 탄소로 바로 붙은 CH=CH2예요.'),
'allyl':('allyl','*CC=C','prop-2-en-1-yl','CH2로 붙고 그다음이 CH=CH2예요. vinyl보다 탄소가 하나 많아요.'),
'mdene':('methylidene','*=C','','탄소 하나가 이중결합으로 붙은 =CH2예요.'),
'ethynyl':('ethynyl','*C#C','','삼중결합의 탄소로 바로 붙은 C≡CH예요.'),
'bz':('benzene','C1=CC=CC=C1','','탄소 6개짜리 고리에 이중결합이 하나 걸러 셋 있어요.'),
'ph':('phenyl','*C1=CC=CC=C1','','benzene 고리가 통째로 치환기일 때의 이름이에요. C6H5로 줄여 써요.'),
'bn':('benzyl','*CC1=CC=CC=C1','','benzene 고리와의 사이에 CH2가 하나 있어요. 고리로 바로 붙으면 phenyl이에요.'),
'omp':('ortho, meta, para','*C1=CC=C(*)C=C1','o-, m-, p-','benzene 고리에서 두 기의 자리예요. 바로 옆이 ortho, 한 칸 건너가 meta, 맞은편이 para예요. 그림은 para예요.'),
'ome':('methoxy','*OC','','산소로 붙은 OCH3예요. 탄소가 2개인 OCH2CH3는 ethoxy예요.'),
'opr':('propoxy','*OCCC','','산소로 붙은 탄소 3개짜리 OCH2CH2CH3예요.'),
'oph':('phenoxy','*OC1=CC=CC=C1','','benzene 고리가 산소를 거쳐 붙은 OC6H5예요.'),
'no2':('nitro','*[N+](=O)[O-]','','NO2가 붙은 거예요. 언제나 치환기로 적어요.'),
'noo':('nitroso','*N=O','','N=O가 붙은 거예요. nitro는 O가 둘, nitroso는 하나예요.'),
'nh2':('amino','*N','','NH2가 치환기일 때의 이름이에요.'),
'nme2':('dimethylamino','*N(C)C','','질소에 CH3 둘이 붙은 N(CH3)2예요. 하나면 methylamino예요.'),
'oh':('hydroxy','*O','','OH가 접미사가 되지 못하고 치환기로 남을 때의 이름이에요.'),
'oxo':('oxo','*=O','','C=O의 O가 치환기로 남을 때의 이름이에요. 탄소가 아니라 =O만 가리켜요.'),
'cn':('cyano','*C#N','','C≡N이 치환기로 남을 때의 이름이에요.'),
'oac':('acetoxy','*OC(C)=O','','산소로 붙은 OC(=O)CH3예요.'),
'sme':('methylsulfanyl','*SC','','황으로 붙은 SCH3예요. SCH2CH3는 ethylsulfanyl이에요.'),
# 접미사와 이름의 꼴
'nene':('-diene, -triene','C=CC=CC=C','','이중결합이 둘이면 -diene, 셋이면 -triene, 넷이면 -tetraene이에요. 자리 번호는 이중결합마다 하나씩 적어요. 그림은 hexa-1,3,5-triene이에요.'),
'diyne':('-diyne','C#CC#C','','삼중결합이 둘이면 -diyne, 셋이면 -triyne이에요. 그림은 buta-1,3-diyne이에요.'),
'enyne':('-en-yne','C=CC#C','','이중결합과 삼중결합이 함께 있으면 -en을 먼저, -yne을 나중에 적어요. 그림은 but-1-en-3-yne이에요.'),
'en':('-en-','C=CCO','','뒤에 접미사가 더 오면 -ene의 끝 e를 빼고 가운데에 -en-으로 적어요. 그림은 prop-2-en-1-ol이에요.'),
'yn':('-yn-','C#CCO','','뒤에 접미사가 더 오면 -yne의 끝 e를 빼고 가운데에 -yn-으로 적어요. 그림은 prop-2-yn-1-ol이에요.'),
'ol':('-ol','CCO','','OH가 있으면 끝에 붙여요. 그림은 ethanol이에요.'),
'one':('-one','CC(C)=O','','사슬 중간의 C=O가 있으면 끝에 붙여요. 그림은 propan-2-one이에요.'),
'al':('-al','CC=O','','사슬 끝의 C=O인 CHO가 있으면 끝에 붙여요. 그 탄소가 1번이라 번호는 적지 않아요. 그림은 ethanal이에요.'),
'oic':('-oic acid','CC(=O)O','','COOH가 있으면 끝에 붙여요. 그 탄소가 1번이에요. 그림은 ethanoic acid예요.'),
'dial':('-dial','O=CCCC=O','','양 끝이 모두 CHO면 -dial이에요. 그림은 butanedial이에요.'),
'dione':('-dione','CC(=O)CC(C)=O','','C=O가 둘이면 -dione이고 앞의 e를 남겨요. 그림은 pentane-2,4-dione이에요.'),
'diam':('-diamine','NCCN','','NH2가 둘이면 -diamine이고 앞의 e를 남겨요. 그림은 ethane-1,2-diamine이에요.'),
'dicho':('-dicarbaldehyde','O=CC1=CC=C(C=O)C=C1','','고리에 CHO가 둘 붙으면 이렇게 적어요. 그림은 benzene-1,4-dicarbaldehyde예요.'),
'dicooh':('-dicarboxylic acid','O=C(O)C1CC1C(=O)O','','고리에 COOH가 둘 붙으면 이렇게 적어요. 그림은 cyclopropane-1,2-dicarboxylic acid예요.'),
'dioate':('-dioate','COC(=O)CC(=O)OC','','양 끝이 모두 ester면 -dioate예요. 그림은 dimethyl propanedioate예요.'),
'coor':('-carboxylate','COC(=O)C1CCCCC1','','고리에 ester의 C(=O)O가 붙으면 이렇게 적어요. 그림은 methyl cyclohexanecarboxylate예요.'),
'thioate':('thioate','CSC(C)=O','','ester의 단일결합 O가 S로 바뀐 거예요. S에 붙은 기는 앞에 *S-*로 적어요. 그림은 S-methyl ethanethioate예요.'),
'carbam':('carbamate','COC(N)=O','','C=O의 한쪽에 NH2, 다른 쪽에 O가 붙은 꼴이에요. 그림은 methyl carbamate예요.'),
'carbon':('carbonate','COC(=O)OC','','C=O의 양쪽에 모두 O가 붙은 꼴이에요. 그림은 dimethyl carbonate예요.'),
'dinit':('-dinitrile','N#CCCCCC#N','','양 끝이 모두 C≡N이면 -dinitrile이에요. 그림은 hexanedinitrile이에요.'),
'rcn':('-carbonitrile','N#CC1CCCCC1','','고리에 C≡N이 붙으면 이렇게 적어요. 그림은 cyclohexanecarbonitrile이에요.'),
'rcon':('-carboxamide','NC(=O)C1CCCCC1','','고리에 C(=O)NH2가 붙으면 이렇게 적어요. 그림은 cyclohexanecarboxamide예요.'),
'acbr':('-oyl bromide','CC(=O)Br','','C(=O)Br이면 chloride 대신 bromide를 써요. 그림은 ethanoyl bromide예요.'),
'diacl':('-dioyl dichloride','O=C(Cl)CC(=O)Cl','','양 끝이 모두 C(=O)Cl이면 이렇게 적어요. 그림은 propanedioyl dichloride예요.'),
'rcocl':('-carbonyl chloride','O=C(Cl)C1CCCCC1','','고리에 C(=O)Cl이 붙으면 이렇게 적어요. Br이면 -carbonyl bromide예요. 그림은 cyclohexanecarbonyl chloride예요.'),
'cycan':('고리 anhydride','O=C1CCC(=O)O1','','-dioic acid의 양 끝이 O로 이어지면 고리 모양 anhydride가 돼요. 그림은 butanedioic anhydride예요.'),
'clform':('chloroformate','COC(=O)Cl','','C=O의 한쪽에 Cl, 다른 쪽에 O가 붙은 꼴이에요. 그림은 methyl chloroformate예요.'),
'so3h':('-sulfonic acid','*S(=O)(=O)O','','SO3H가 있으면 끝에 붙여요. benzene에 붙으면 benzenesulfonic acid예요.'),
'oxime':('oxime','CC(C)=NO','','C=O의 O가 N–OH로 바뀐 C=N–OH예요. 원래 이름 뒤에 oxime을 붙여요. 그림은 acetone oxime이에요.'),
'nhnh2':('hydrazine','NN','','NH2–NH2예요.'),
'nhoh':('hydroxylamine','NO','','NH2–OH예요.'),
'azo':('azo','*N=N*','','두 기 사이를 N=N이 이어요.'),
'dso':('sulfoxide','CS(C)=O','','sulfide의 황에 O가 하나 더 붙은 S=O예요. 그림은 dimethyl sulfoxide예요.'),
'ss':('disulfide','CSSC','','황 둘이 이어진 S–S가 있어요. 그림은 dimethyl disulfide예요.'),
'nox':('N-oxide','[O-][N+]1=CC=CC=C1','','질소에 O가 붙은 거예요. 그림은 pyridine N-oxide예요.'),
# 이름을 가진 고리와 분자
'dbl':('bicyclo[2.2.1]heptane','C1CC2CCC1C2','norbornane','두 고리가 탄소 둘을 함께 써요. 대괄호의 수는 그 두 탄소를 잇는 다리마다 있는 탄소의 수예요.'),
'adam':('adamantane','C1C2CC3CC1CC(C2)C3','','육각 고리들이 맞물린 새장 모양이고 탄소가 10개예요.'),
'styr':('styrene','C=CC1=CC=CC=C1','','benzene 고리에 CH=CH2가 붙은 분자예요. 이 기가 붙은 탄소가 1번이에요.'),
'malfum':('maleate, fumarate','COC(=O)/C=C\\C(=O)OC','','C=C 양쪽에 ester가 하나씩 있어요. 두 C=O가 같은 쪽이면 maleate, 반대쪽이면 fumarate예요. 그림은 dimethyl maleate예요.'),
'bnoh':('benzyl alcohol','OCC1=CC=CC=C1','','benzene 고리에 CH2OH가 붙은 분자예요. 그 고리 탄소가 1번이에요.'),
'bnnh2':('benzylamine','NCC1=CC=CC=C1','','benzene 고리에 CH2NH2가 붙은 분자예요. 그 고리 탄소가 1번이에요.'),
'bnbr':('benzyl bromide','BrCC1=CC=CC=C1','','benzyl에 Br이 붙은 분자예요. Cl이면 benzyl chloride, I면 benzyl iodide예요.'),
'thf':('tetrahydrofuran','C1CCOC1','oxolane, THF','O가 하나 든 포화 오각 고리예요. O가 1번이에요.'),
'diox':('1,4-dioxane','C1COCCO1','','O 둘이 든 포화 육각 고리예요. O가 1번과 3번이면 1,3-dioxane이에요.'),
'diol5':('1,3-dioxolane','C1COCO1','','O 둘이 1번과 3번에 든 포화 오각 고리예요.'),
'phsh':('benzenethiol','SC1=CC=CC=C1','','benzene 고리에 SH가 붙은 분자예요. 그 탄소가 1번이에요.'),
'aniline':('aniline','NC1=CC=CC=C1','','benzene 고리에 NH2가 붙은 분자예요. 그 탄소가 1번이에요.'),
'phoh':('phenol','OC1=CC=CC=C1','','benzene 고리에 OH가 붙은 분자예요. 그 탄소가 1번이에요.'),
'tol':('toluene','CC1=CC=CC=C1','','benzene 고리에 CH3가 붙은 분자예요. 그 탄소가 1번이에요.'),
'anis':('anisole','COC1=CC=CC=C1','','benzene 고리에 OCH3가 붙은 분자예요. 그 탄소가 1번이에요.'),
'phcho':('benzaldehyde','O=CC1=CC=CC=C1','','benzene 고리에 CHO가 붙은 분자예요. 그 고리 탄소가 1번이에요.'),
'acph':('acetophenone','CC(=O)C1=CC=CC=C1','','benzene 고리에 C(=O)CH3가 붙은 분자예요. 그 고리 탄소가 1번이에요.'),
'prph':('propiophenone','CCC(=O)C1=CC=CC=C1','','acetophenone보다 탄소가 하나 많아요. benzene 고리에 C(=O)CH2CH3가 붙었어요.'),
'phcooh':('benzoic acid','O=C(O)C1=CC=CC=C1','','benzene 고리에 COOH가 붙은 분자예요. 그 고리 탄소가 1번이에요.'),
'phcoo':('benzoate','COC(=O)C1=CC=CC=C1','','benzoic acid에서 온 ester예요. 그림은 methyl benzoate예요.'),
'phcon':('benzamide','NC(=O)C1=CC=CC=C1','','benzene 고리에 C(=O)NH2가 붙은 분자예요.'),
'phcn':('benzonitrile','N#CC1=CC=CC=C1','','benzene 고리에 C≡N이 붙은 분자예요. 그 고리 탄소가 1번이에요.'),
'acan':('acetanilide','CC(=O)NC1=CC=CC=C1','','aniline의 질소에 CH3C=O가 붙은 amide예요. N이 붙은 고리 탄소가 1번이에요.'),
'phcocl':('benzoyl chloride','O=C(Cl)C1=CC=CC=C1','','benzene 고리에 C(=O)Cl이 붙은 분자예요. Br이면 benzoyl bromide예요.'),
'biph':('biphenyl','C1=CC=C(C2=CC=CC=C2)C=C1','','benzene 고리 둘이 단일결합으로 이어진 분자예요.'),
'acet':('acetylene','C#C','ethyne','HC≡CH의 다른 이름이에요. H 하나를 다른 기로 바꾸면 phenylacetylene처럼 앞에 적어요.'),
'pyrrole':('pyrrole','C1=CNC=C1','','N이 하나 든 오각 고리예요. N이 1번이에요.'),
'furan':('furan','C1=COC=C1','','O가 하나 든 오각 고리예요. O가 1번이에요.'),
'thioph':('thiophene','C1=CSC=C1','','S가 하나 든 오각 고리예요. S가 1번이에요.'),
'pyridine':('pyridine','C1=CC=NC=C1','','benzene에서 CH 하나가 N으로 바뀐 육각 고리예요. N이 1번이에요.'),
'imid':('imidazole','C1=CN=CN1','','N 둘이 1번과 3번에 든 오각 고리예요. H가 붙은 N이 1번이에요.'),
'pyraz':('pyrazole','C1=CNN=C1','','N 둘이 이웃한 오각 고리예요. imidazole은 N 사이에 탄소가 하나 있어요.'),
'pyrim':('pyrimidine','C1=CN=CN=C1','','N 둘이 1번과 3번에 든 육각 고리예요.'),
'isox':('isoxazole','C1=CON=C1','','O와 N이 이웃한 오각 고리예요. O가 1번, N이 2번이에요.'),
'pyrrd':('pyrrolidine','C1CCNC1','','N이 하나 든 포화 오각 고리예요. N이 1번이에요.'),
'pip':('piperidine','C1CCNCC1','','N이 하나 든 포화 육각 고리예요. N이 1번이에요.'),
'morph':('morpholine','C1COCCN1','','O와 N이 맞은편에 있는 포화 육각 고리예요. O가 1번, N이 4번이에요.'),
'naph':('naphthalene','C1=CC=C2C=CC=CC2=C1','','benzene 고리 둘이 변 하나를 함께 써요. 두 고리가 만나는 탄소의 바로 옆이 1번이에요.'),
'indole':('indole','C1=CC=C2NC=CC2=C1','','benzene과 pyrrole이 변 하나를 함께 써요. N이 1번이에요.'),
'quin':('quinoline','C1=CC=C2N=CC=CC2=C1','','benzene과 pyridine이 변 하나를 함께 써요. N이 1번이에요.'),
'pyrone':('2-pyrone','O=C1C=CC=CO1','','O가 1번에 든 육각 고리이고 2번 탄소가 C=O예요. 4번이 C=O면 4-pyrone이에요.'),
}
# 단계의 규칙이나 앞 단계에서 배우는 조각: 정규식 → 배우는 단계
T=[(r'^(meth|eth|prop|but|pent|hex|hept|oct|non|dec|undec|dodec)a?$|^-ane$',1),(r'^(methyl|ethyl|propyl)$',2),(r'^cyclo(prop|but|pent|hex|hept|oct|non|dec)an?$|^cyclo(prop|but|pent|hex|hept|oct|non|dec)$',4),
(r'^(iodo|bromo|chloro|fluoro)$',5),(r'^-ene$|^-diene$|^diene$',6),(r'^[EZ]$',7),(r'^-yne$',8),(r'^-ol$|^-diol$|^-triol$',9),(r'^(ether|sulfide|oxirane|-thiol|methoxy|ethoxy)$',10),(r'^(amine|-amine)$',11),
(r'^(-al|-carbaldehyde)$',12),(r'^-one$',13),(r'^(-oic acid|-dioic acid|-carboxylic acid|acetic acid)$',14),(r'^(-oate|acetate|-ethanoate)$',15),(r'^(-amide|-nitrile|acetonitrile|acetamide)$',16),(r'^(-oyl chloride|-oic anhydride|anhydride|formic, propanoic|ethanoic, propanoic|acetic|benzoic)$',17),
(r'^(hydroxy|amino|oxo|-en)$',20),(r'^(bicyclo|spiro|\[[\d.]+\])$',22),(r'^(고리|작용기|다른 이름)$',1)]
# 조각 → 카드. 앞에 있는 것부터 맞춰 봄
K=[(r'^(butyl|pentyl|hexyl)$','butyl'),(r'^(propan-2-yl|isopropyl)$','ipr'),(r'^tert-butyl$','tbu'),(r'^(2-methylpropyl|methylpropyl|isobutyl)$','ibu'),(r'^(butan-2-yl|sec-butyl)$','sbu'),(r'^cyclo(prop|but|pent|hex)yl$','cyc'),
(r'^(bromo|chloro)methyl$','xme'),(r'^fluoromethyl$','cf3'),(r'^hydroxymethyl$','hme'),(r'^(vinyl|ethenyl)$','vinyl'),(r'^allyl$','allyl'),(r'^methylidene$','mdene'),(r'^ethynyl$','ethynyl'),(r'^(benzene|benzen)$','bz'),(r'^phenyl$','ph'),(r'^benzyl$','bn'),
(r'^(methoxy|ethoxy)$','ome'),(r'^propoxy$','opr'),(r'^phenoxy$','oph'),(r'^nitro$','no2'),(r'^nitroso$','noo'),(r'^amino$','nh2'),(r'^methylamino$','nme2'),(r'^hydroxy$','oh'),(r'^oxo$','oxo'),(r'^cyano$','cn'),(r'^acetoxy$','oac'),(r'^(methyl|ethyl)sulfanyl$','sme'),
(r'^-(tri|tetra)ene$','nene'),(r'^-(di|tri)yne$','diyne'),(r'^-(tri)?en$|^-dien$|^-trien$','en'),(r'^-yn$','yn'),(r'^-ol$','ol'),(r'^-one$','one'),(r'^-al$','al'),(r'^-oic acid$','oic'),(r'^-dial$','dial'),(r'^-dione$','dione'),(r'^-diamine$','diam'),(r'^-dicarbaldehyde$','dicho'),
(r'^-dicarboxylic acid$','dicooh'),(r'^-dioate$','dioate'),(r'^-carboxylate$','coor'),(r'thioate$|^S-','thioate'),(r'^carbamate$','carbam'),(r'^carbonate$','carbon'),(r'^-dinitrile$','dinit'),(r'^-carbonitrile$','rcn'),(r'^-carboxamide$','rcon'),(r'^-oyl bromide$','acbr'),(r'^(-dioyl dichloride|-dicarbonyl dichloride)$','diacl'),
(r'^-carbonyl (chloride|bromide)$','rcocl'),(r'^-dioic anhydride$','cycan'),(r'^chloroformate$','clform'),(r'^-sulfonic acid$|^benzenesulfonic acid$','so3h'),(r'^oxime$','oxime'),(r'^hydrazine$','nhnh2'),(r'^hydroxylamine$','nhoh'),(r'^azo$','azo'),(r'^sulfoxide$','dso'),(r'^disulfide$','ss'),(r'^oxide$','nox'),
(r'^(bicyclo|\[2\.2\.1\])$','dbl'),(r'^adamantane$','adam'),(r'^styrene$','styr'),(r'^(maleate|fumarate)$','malfum'),(r'^benzyl alcohol$','bnoh'),(r'^benzylamine$','bnnh2'),(r'^(benzyl bromide|bromide|chloride|iodide|fluoride)$','bnbr'),(r'^(tetrahydrofuran|tetrahydro|oxolane)$','thf'),(r'^(ox|di|dioxane)$','diox'),(r'^dioxol','diol5'),
(r'^benzenethiol$','phsh'),(r'^aniline$','aniline'),(r'^phenol$','phoh'),(r'^toluene$','tol'),(r'^anisole$','anis'),(r'^benzaldehyde$','phcho'),(r'^acetophenone$','acph'),(r'^propiophenone$','prph'),(r'^benzoic acid$','phcooh'),(r'^benzoate$','phcoo'),(r'^benzamide$','phcon'),(r'^benzonitrile$','phcn'),(r'^acetanilide$','acan'),
(r'^benzoyl (chloride|bromide)$','phcocl'),(r'^biphenyl$','biph'),(r'^acetylene$','acet'),(r'^pyrrole?$','pyrrole'),(r'^furan$','furan'),(r'^thiophene?$','thioph'),(r'^pyridine?$','pyridine'),(r'^imidazole?$','imid'),(r'^pyrazole$','pyraz'),(r'^pyrimidine?$','pyrim'),(r'^isoxazole$','isox'),(r'^pyrrolidine?$','pyrrd'),(r'^piperidine?$','pip'),(r'^morpholine$','morph'),(r'^naphth(alene?|alen)?$','naph'),(r'^indole$','indole'),(r'^quinoline$','quin'),(r'^pyr$','pyrone'),(r'^cyclohexanone$','one')]
MUL=r'^(di|tri|tetra|hexa)(?=(methyl|ethyl|propyl|chloro|bromo|iodo|fluoro|nitro|hydroxy|phenyl|methoxy|ethoxy|amino|butyl|vinyl|allyl|isopropyl|isobutyl|cyclo|tert|sec|methylamino|fluoromethyl|oxo)|-tert|-sec)'
def norm(p):
    """조각에서 자리 번호와 개수를 뗌. (남은 것, ortho/meta/para가 있었는지)"""
    p=p.strip();o=False
    if p in('E','Z','(E)','(Z)'):return p.strip('()'),False
    if re.match(r'^\[',p):return p,False
    if re.match(r'^(2-methylpropyl|propan-2-yl|butan-2-yl)$',p):return p,False
    if re.match(r'^-[\d,]+-',p):p='-'+re.sub(r'^-[\d,]+-','',p)
    p=re.sub(r'^\d+(,\d+)*-(?=.)','',p) if not re.match(r'^2-methylpropyl$',p) else p
    p=re.sub(r"^N(,(N|\d+))*'?-",'',p)
    if re.match(r'^[omp]-',p):p=p[2:];o=True
    if p in('dioxane','dioxolane'):return p,o
    p=re.sub(MUL,'',p).lstrip('-') if not p.startswith('-') else p
    p=p.strip()
    if p.startswith('(') and p.endswith(')'):p=p[1:-1]
    return p,o
WH='통째로 외우는 관용명이에요'
def need(k,x):
    """k단계(1부터)의 분자 x를 풀기 전에 볼 카드들. 풀지 못하면 오류로 돌려줌"""
    out=[];bad=[];whole=False
    for l in x[3]:
        if '통째로' in l:whole=True;continue
        if ': ' not in l:continue
        p=l.split(': ')[0]
        if '통째로 외우는' in l and x[1] in p+' '+x[1] and l.split(': ')[0]==x[1]:whole=True;continue
        parts=p.split(', ') if re.match(r'^[a-z]+yl, [a-z]+yl$',p) else [p]
        for q in parts:
            n,o=norm(q)
            if o and k<20 and 'omp' not in out:out.append('omp')
            t=next((s for r,s in T if re.match(r,n)),99)
            if t<=k:continue
            c=next((c for r,c in K if re.search(r,n)),None)
            if c is None:bad.append((n,q))
            elif c not in out:out.append(c)
    # 이중결합과 삼중결합이 함께 있는 이름
    if re.search(r'en-[\d,]+-(di)?yn',x[1]) and 'enyne' not in out:out.append('enyne');out=[c for c in out if c!='en']
    return out,whole,bad
if __name__=='__main__':
    import json,collections
    from names import S
    D=json.load(open('nm.json'));B=collections.Counter();U=collections.Counter();F={}
    for k,s in enumerate(S,1):
        for i,x in enumerate(D[s[0]],1):
            o,w,b=need(k,x)
            for n,q in b:B[(k,n)]+=1
            for c in o:U[c]+=1;F.setdefault(c,(k,x[1]))
    print('풀이 없는 조각',len(B),dict(B));print('안 쓰인 카드',[c for c in C if c not in U]);print({c:(U[c],)+F[c] for c in F})
