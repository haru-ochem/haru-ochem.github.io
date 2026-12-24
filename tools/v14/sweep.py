# 문제은행 전체에 한꺼번에 하는 손질. fixlib.apply 다음에 부름
from fixlib import *
import re
END=[(r'아님이에요','아니에요'),(r'(?<=[가-힣])함이에요','해요'),(r'됨이에요','돼요'),(r'있음이에요','있어요'),(r'없음이에요','없어요'),(r'같음이에요','같아요'),(r'다름이에요','달라요'),(r'(?<=더 )안정이에요','안정해요'),(r'불가예요','불가능해요'),(r'동일이에요','같아요'),(r'(?<=대칭면 )존재예요','있어요')]
NAME=[('acetic anhydride acid(Ac2O)','acetic anhydride(Ac2O)'),('재배열되','다시 배열되'),('재배열돼','다시 배열돼'),('재배열된','다시 배열된'),('재배열','자리옮김'),('아닐리늄','anilinium'),('발츠-쉬만(Balz-Schiemann)','Balz–Schiemann'),('치치바빈 반응','Chichibabin 반응'),('시안화기(-CN)','cyano group(-CN)'),('고립쌍','비공유 전자쌍'),('지향자','지향기'),('탈술폰화','SO3H 떼기'),('술폰화','sulfonation'),('술폰산기는','SO3H는'),('alkyl bromination물과','alkyl bromide와'),('Orgo 1의 ',''),('Orgo 2의 ',''),('-78 C','−78 °C'),('25 C;','25 °C;'),('비-enol화','enol이 될 수 없는'),('enol화','enolization'),('질산의 NO2+는','NO2⁺는'),('길만 시약(R2CuLi)','R2CuLi'),('길만 시약','Gilman 시약'),('모폴린','morpholine'),('옥탈론','octalone'),('쯔비터이온','zwitterion'),('말로닐-CoA','malonyl-CoA'),('핵심 빌딩블록','중요한 출발 재료'),('빌딩블록','출발 재료'),('각도 methyl group','고리가 만나는 자리의 methyl group'),('이환식','두 고리짜리'),('장력이 거의 없는','무리가 거의 없는'),('장력 없는','무리 없는'),('장력이 커서','무리가 커서'),('entropy·장력상','entropy와 고리 무리 때문에'),('친핵성은 장력이 아니라','친핵성은 고리 무리가 아니라'),('각도 장력(고리 무리)','각 무리'),('각도·비틀림 장력','각 무리와 비틀림 무리'),('각도 장력','각 무리'),('α,β-불포화 에날','α,β-불포화 aldehyde'),('에날(enal)','enal'),('에날','enal'),('칼콘','chalcone'),('지머만-Traxler(Zimmerman-Traxler)','Zimmerman–Traxler'),('보론','boron'),('benzyliccyclo','benzylcyclo'),('benzyliccyclohexanone','benzylcyclohexanone'),('benzylic cyanide','benzyl cyanide'),('헬-Volhard-Zelinskii(HVZ)','Hell–Volhard–Zelinsky(HVZ)'),('고리 장력','고리 무리'),('C=C–O− 옥시음이온 구조','C=C–O⁻ 구조'),('옥시음이온형','구조'),('궤도 요인','orbital 요인'),('1-cyclohexene-1-ol','cyclohex-1-en-1-ol'),('pentaneamine','pentanamine'),('hexaneamine','hexanamine'),('페니실로산','penicilloic acid'),('glycolic acid(glycolic acid)','glycolic acid'),('succinic acid·phthalic acid 무수물','succinic anhydride, phthalic anhydride'),('halogenation vinyl','halogen이 붙은 vinyl'),('비고리형','사슬형'),('비고리','사슬형'),('원팟(one-pot)으로','한 그릇에서'),('butaneamine','butanamine'),('propaneamine','propanamine'),('nylon 6,6(Nylon 6,6)','nylon 6,6'),('nylon 6(Nylon 6)','nylon 6'),('다크론','Dacron'),('마일라','Mylar'),('렉산','Lexan'),('비고리형','사슬형') if 0 else ('아라미드','aramid'),('콜린','choline'),('acetal기를','acetal을'),('succinic acid 무수물(succinic anhydride)','succinic anhydride'),('succinic acid 무수물','succinic anhydride'),('acid chloride과','acid chloride와'),('acid chloride이나','acid chloride나'),('폭발적으로 반응','격렬하게 반응'),('Fischer esterification 반응(Fischer esterification)','Fischer esterification'),('acetic acid 무수물','acetic anhydride'),('비누화(saponification)','saponification(비누화)'),('헨더슨-하셀발흐','Henderson–Hasselbalch'),('구연산','citric acid'),('decarboxyl 반응','decarboxylation'),('가림 해제(deshielding)','탈가림(deshielding)'),('산화 분해','산화 절단'),('크리기에(Criegee)','Criegee'),('크리기에','Criegee'),('벡만 재배열','Beckmann 자리옮김'),('Baeyer–Villiger(Baeyer-Villiger)','Baeyer–Villiger'),('Dean–Stark(Dean-Stark)','Dean–Stark'),('로돕신(rhodopsin)','rhodopsin'),('옵신 단백질','opsin 단백질'),('benzo인 축합','benzoin 축합'),('(E)-계피산 methyl','methyl (E)-cinnamate'),('trans-계피산 methyl','methyl trans-cinnamate'),('계피산 methyl','methyl cinnamate'),('고리 수산화 반응','고리에 OH를 붙이는 반응'),('Bürgi–Dunitz(Bürgi-Dunitz)','Bürgi–Dunitz'),('무수물','anhydride') if 0 else ('쌍극자-쌍극자','쌍극자-쌍극자'),('크롬산 ester','chromate ester'),('비시날 diol','vicinal diol'),('만델산','mandelic acid'),('pentanoic acid염','pentanoate'),('pent-1-yne-3-ol','pent-1-yn-3-ol'),('hex-2-ene-1-one','hex-2-en-1-one'),('hex-2-ene-1-ol','hex-2-en-1-ol'),('but-2-ene-1-ol','but-2-en-1-ol'),('라이머-thymane','Reimer–Tiemann'),('formic acid ethyl(','ethyl formate('),('acetic acid methyl(','methyl acetate('),('acetic acid ethyl(','ethyl acetate('),('benzoic acid methyl/ethyl','methyl/ethyl benzoate'),('benzoic acid methyl','methyl benzoate'),('benzoic acid ethyl','ethyl benzoate'),('propanoic acid ethyl','ethyl propanoate'),('propanoic acid methyl','methyl propanoate'),('acetic acid methyl','methyl acetate'),('formic acid methyl','methyl formate'),('formic acid ester','formate ester'),('피크레이트 음이온','picrate 음이온'),('피크레이트','picrate'),('프레미 염',"Fremy's salt"),('컨주게이션','공액'),('컨쥬게이션','공액'),('중크롬산염','dichromate'),('치환 methylation','methylation'),('고립 전자쌍','비공유 전자쌍'),('브롬화','bromination'),('alkyl화','alkylation'),('전자 공여기','전자 주개'),('공명 공여','공명 주개 효과로 전자를 내줌') if 0 else ('전자 끌개인','전자 끌개인'),('부분입체 이성질위(diastereotopic)','diastereotopic'),('diastereotopic(부분입체 이성질위)','diastereotopic'),('거울상 동위(enantiotopic)','enantiotopic'),('enantiotopic(거울상 동위)','enantiotopic'),('동위(homotopic)','homotopic'),('부분입체 이성질위','diastereotopic'),('거울상 동위','enantiotopic'),('butane-2-one','butan-2-one'),('pentane-2-one','pentan-2-one'),('butaneamide','butanamide'),(' (ortho-hydroxybenzoic acid methyl)',''),('폭발적으로 빠르게','아주 빠르게'),('carboxylic acid 무수물(anhydride)','acid anhydride'),('산 염화물','acid chloride'),('산염화물','acid chloride'),('산 무수물','acid anhydride'),('산무수물','acid anhydride'),('핵의 스핀','핵의 spin'),('핵 스핀','핵 spin'),('benzylic methyl ether','benzyl methyl ether'),('benzylic formate','benzyl formate'),('메티오닌','methionine'),('궤도 겹침','orbital 겹침'),('비가림','탈가림'),('maleic acid 무수물(maleic anhydride)','maleic anhydride'),('maleic acid 무수물','maleic anhydride'),('bromination alkene','bromoalkene'),('brominationalkyl','alkyl bromide'),('halogenationalkyl','alkyl halide'),('호변이성질체화','tautomerization'),('카비놀 탄소','OH가 붙은 탄소'),('카비놀 C-H','OH가 붙은 탄소의 C-H'),('뒷면 공격','뒤쪽 공격'),('후면 공격','뒤쪽 공격'),('후면 SN2 공격','뒤쪽 SN2 공격'),('뒷면 SN2 공격','뒤쪽 SN2 공격'),('뒷면을 공격','뒤쪽을 공격'),('입체 장애','입체장애'),('beta 수소','β-수소'),('beta 탄소','β-탄소'),('alpha 탄소','α-탄소'),('alpha 수소','α-수소'),('hydroboration-산화','hydroboration-oxidation'),('Mg(Mg)','Mg'),('Pd(Pd)','Pd'),('크롬(VI)','Cr(VI)'),('stearic acidsodium','sodium stearate'),('acetic acidsodium','sodium acetate'),('유발 효과','유도 효과'),('1-중수소-','1-deuterio-'),('형성 바로 파괴','생기자마자 파괴'),('생성 바로 NaNH2','생기자마자 NaNH2'),('ylMg bromide','ylmagnesium bromide'),('퀀칭','quench'),('Li와 ','Li과 '),('bromination alkene을','bromoalkene을'),('가오존분해','오존분해'),('락트산','lactic acid'),('아세트산','acetic acid'),('초공액','hyperconjugation'),('게라니올','geraniol'),('네롤','nerol'),('(homochirality, homochirality)','(homochirality)'),('4치환','사치환'),('3치환','삼치환'),('사이아닌화구리(I)','copper(I) cyanide'),('allylicbenzene','allylbenzene'),('즉시 ','바로 '),('Rate는 k','속도 = k'),('신(syn)','syn'),('신-E2','syn-E2'),('0°(신)','0°(syn)'),(' (고시)',''),('속도 법칙','속도식'),('즉각','바로'),('탄소 양이온','탄소양이온'),('탄소 음이온','탄소음이온'),('이중 결합','이중결합'),('단일 결합','단일결합'),('삼중 결합','삼중결합'),('다중 결합','다중결합'),('공유 결합','공유결합'),('수소 결합','수소결합'),('형식 전하','형식전하'),('전이 상태','전이상태'),('비공유전자쌍','비공유 전자쌍'),('월든','Walden'),('만듬','만듦'),('가볍음','가벼움'),('가깝음','가까움'),('무겁음','무거움'),('어렵음','어려움'),('쉽음','쉬움'),('기능기','작용기'),('쪽이 높음.','쪽이 우세해요.'),('–OH기','–OH'),('-OH기','-OH'),('-OH 기','-OH'),('Brønsted–로리(Brønsted–Lowry)','Brønsted–Lowry'),('Brønsted–로리','Brønsted–Lowry'),('Brønsted-로우리','Brønsted–Lowry'),('헨더슨–하셀발흐','Henderson–Hasselbalch'),('acetic acid 이온','acetate 이온'),('cyclopropane온','cyclopropanone'),('2-cyclohexene온','cyclohex-2-enone'),('2-cyclopentene온','cyclopent-2-enone'),('diphenylmethane온','diphenylmethanone'),('cis-9-octadecene산','(Z)-octadec-9-enoic acid'),('glycol산','glycolic acid'),('ortho산','ortho acid'),('tri코세인','tricosane'),('dial켄','dialkene'),('mono음이온','음전하가 하나인 이온'),('cycloalkene올','cycloalkenol'),('ammonia수','진한 ammonia 수용액'),('formic acidsodium','sodium formate'),('vinyl수은','vinyl mercury'),('amino분해','aminolysis')]
def bat(w):return (ord(w)-0xAC00)%28 if '가'<=w<='힣' else 0
def words(o):return ' '.join([o['q']]+[x[0] for x in (o.get('o') or []) if isinstance(x,list)])
def mapstr(o,f,skip=('id','v','m','m2','g','f','p','os','w','t')):
    for k in list(o):
        if k in skip and not(k=='m' and o['t']=='essay'):
            if k=='p' and o['t']=='draw':o['p']=[[a,f(b)] for a,b in o['p']]
            continue
        x=o[k]
        if isinstance(x,str):o[k]=f(x)
        elif isinstance(x,list):o[k]=[f(y) if isinstance(y,str) else [f(z) if isinstance(z,str) else z for z in y] if isinstance(y,list) else y for y in x]
        elif isinstance(x,dict) and k=='y':o[k]={a:f(b) for a,b in x.items()}
# 영어 낱말 뒤의 조사: 읽는 소리의 받침에 맞춤 (0 받침 없음, 1 있음, 2 ㄹ)
NOB=re.compile(r'(?:ide|ate|ite|ose|ase|yde|acid|ether|ester|er|or|ar|ard|cis|trans|meso|para|meta|ortho|anti|endo|exo|oxo|ene-?oxide|base|[^aeiou]e?es|ss|chloro|bromo|nitro|gauche|[bcdfghjklmnpqrsvwxz]t|ipso|alpha|beta|allylic?acid|mode|rule|code|site|state|phosphate|water|aqua|arrow|window|salt|heat|light|shift|product|adduct|acetoacetate|H|D|E|F|G|I|J|K|O|P|Q|S|T|U|V|W|X|Y|Z|A|B|C)$')
RL=re.compile(r'(?:l|le|L|R|[178]|all)$');YB=re.compile(r'(?:[bcgkmnp]|ne|me|ke|pe|ic|ium|ion|[Mm]|N|[036]|et|ot|at|it)$')
def fin(w):
    if re.search(r'(?<!\d)12$',w):return 0
    if re.search(r'(?<!\d)1\d$',w):return 1
    if w in('l','r'):return 2
    if w in('UP','DOWN'):return 1
    if re.search(r'\d$',w):return {'1':1,'7':1,'9':1}.get(w[-1],0)
    if re.fullmatch(r's?p|[a-ln-z]|bp|[pnmc]m|dd|[a-z]?d',w):return 1 if w=='n' else 0
    if re.search(r'^(?:[A-Z][a-z]?\d*)*(?:Li|Na|Mg|Cu|Zn|Fe|Hg|Ag|Pd|Al|Br|Cl|Si|Se|Ph|Me|Et|Bu|Pr|Ac|Ts|Os|Pb|Sn|Cr|Mn|Ni|Pt)$',w):
        return {'Br':2,'Cl':2,'Al':2}.get(w[-2:],None)
    if re.search(r'nitrile$|phenyl|alcohol|al$|ol$|yl$|ile$|ule$',w):return 2
    if NOB.search(w):return 0
    if RL.search(w):return 2
    if YB.search(w):return 1
    return None
PJ={'은':'는','는':'은','이':'가','가':'이','을':'를','를':'을','과':'와','와':'과'}
def josa(s,log=None):
    def g(m):
        w,p,j,z=m.group(1),m.group(2) or '',m.group(3),m.group(4)
        f=fin(w)
        if f is None:return m.group(0)
        n=j
        if j in('은','는'):n='은' if f else '는'
        elif j in('이','가'):n='이' if f else '가'
        elif j in('을','를'):n='을' if f else '를'
        elif j in('과','와'):n='과' if f else '와'
        elif j in('으로','로'):n='으로' if f==1 else '로'
        elif j in('이에요','예요'):n='이에요' if f else '예요'
        if n!=j and log is not None:log[(w,j,n)]+=1
        return w+p+n+z
    return re.sub(r"([A-Za-z][A-Za-z0-9]*)((?:[⁺⁻]|\([^()가-힣]{0,30}\))?)(은|는|이에요|예요|이|가|을|를|과|와|으로|로)(?![가-힣])()",g,s)
JLOG=Counter()
def strain(s):
    s=s.replace('각변형','각 변형')
    return re.sub(r'(?<!문제 )변형(이에요|이었|이|을|은|과|으로|이라)?(?![이을은과된되해하한시])(?! 문제)',lambda m:'무리'+{None:'','이에요':'예요','이었':'였','이':'가','을':'를','은':'는','과':'와','으로':'로','이라':'라'}[m.group(1)],s)

TAIL=re.compile(r'\s*(?:따라서 정답은 [\d.]+개예요\.|조건에 맞는 원자의 위치와 결합 상태를 다시 확인해 보세요\.)')
def sweep(Q):
    n=Counter()
    for t in Q:
        for o in Q[t]:
            E=words(o)
            def f(s):
                b=s
                for a,c in NAME:s=s.replace(a,c)
                for x in('alcohol','bromide','chloride','amine'):
                    for p,r in(('benzylic','benzyl'),('allylic','allyl')):
                        if f'{p} {x}' in s and f'{p} {x}' not in E.lower() and (f'{r} {x}' in E.lower() or p=='benzylic' and re.search(r'PhCH2|C6H5CH2|1차 '+p,s)):s=s.replace(f'{p} {x}',f'{r} {x}')
                s=s.replace('nitrobenzylic alcohol','nitrobenzyl alcohol').replace('methoxybenzylic alcohol','methoxybenzyl alcohol')
                s=re.sub(r'(alkyl|butyl|propyl|neopentyl|pentyl|ethyl|methyl|phenyl|bromo|chloro|acyl|acetyl|vinyl|allyl|benzyl|aryl|alcohol|sulfonic acid|ammonium|amino|hydroxy|nitro)기(?=[는를가로의도와만에\s,.)(])',r'\1 group',s)
                s=re.sub(r'group(는|를|가|와)(?![가-힣])',lambda m:'group'+{'는':'은','를':'을','가':'이','와':'과'}[m.group(1)],s)
                s=re.sub(r'group로(?![가-힣])','group으로',s)
                s=re.sub(r'\b([A-Za-z-]+)\(\1, ',r'\1(',s)
                s=re.sub(r'(?<![\w-])([\w,()-]*?[a-z]{4,})\(\1\)',r'\1',s)
                for a,c in END:s=re.sub(a,c,s)
                s=re.sub(r'(?<![가-힣A-Za-z])이산(과|은|이|을)(?= )',lambda m:'dicarboxylic acid'+{'과':'와','은':'는','이':'가','을':'를'}[m.group(1)],s)
                if re.search('[가-힣]',s):s=re.sub(r'(?<![A-Za-z])[Aa]lpha([,-])',r'α\1',s);s=re.sub(r'(?<![A-Za-z])[Bb]eta-','β-',s)
                s=re.sub(r'(but|prop|pent|hex)aneamide',r'\1anamide',s)
                s=re.sub(r'-ene-(\d)-one','-en-\\1-one',s)
                s=re.sub(r'(?<=[가-힣] )무리(이|과|은|을)(?= )',lambda m:'무리'+{'이':'가','과':'와','은':'는','을':'를'}[m.group(1)],s)
                s=re.sub(r'산화 절단(는|를|가|로)(?![가-힣])',lambda m:'산화 절단'+{'는':'은','를':'을','가':'이','로':'로'}[m.group(1)],s)
                s=re.sub(r'chiral 중심(이|은|을|과|으로)?(?![가-힣])',lambda m:'chiral center'+{'이':'가','은':'는','을':'를','과':'와','으로':'로'}.get(m.group(1),''),s)
                if re.search('[가-힣]',s):s=re.sub(r'(prop|but|pent|hex|hept|oct|non|dec|undec|dodec)ane-(\d(?:,\d)?)-(ol|one|amine|thiol)(?![a-z])',lambda m:m.group(1)+('an' if ',' not in m.group(2) else 'ane')+'-'+m.group(2)+'-'+m.group(3),s)
                s=re.sub(r'([가-힣])예요',lambda m:m.group(1)+('이에요' if bat(m.group(1)) else '예요'),s)
                s=re.sub(r'(\d차)이에요',r'\1예요',s).replace('탄소양이온 이온','탄소양이온').replace('carbocation 이온','탄소양이온')
                s=re.sub(r'(차이|길이|높이|사이|깊이|나이|넓이)에요',r'\1예요',s)
                s=re.sub(r'((?:전자쌍의|두|하는|되는|가는|만드는|늘리는|바꾸는|잇는|돌아가는|붙이는) )길이예요',r'\1길이에요',s).replace('pm이에요','pm예요').replace('kJ예요','kJ이에요')
                s=re.sub(r'([가-힣])이에요',lambda m:m.group(0) if bat(m.group(1)) or m.group(1)=='아' else m.group(1)+'예요',s)
                s=re.sub(r'(?<![A-Za-z])hv(?![A-Za-z])','hν',s)
                s=re.sub(r'(?<=[\w) ])->(?=[\w( ])','→',s)
                s=re.sub(r'\s*\[심화[^\]]*\]','',s);s=re.sub(r'\s*\[[^\]]*§[^\]]*\]','',s)
                for a,c in(('cation','양이온'),('anion','음이온'),('radical','radical'),('carbocation','양이온'),('halide','halide')):
                    for p,r in(('benzylic','benzyl'),('allylic','allyl')):
                        if f'{r} {a}' in E.lower() and f'{p} {a}' not in E.lower():s=re.sub(rf'{p}(?= ?{c})',r,s)
                s=s.replace('allylicamine','allylamine').replace('pentadiene일','pentadienyl')
                s=strain(s)
                if re.search('[가-힣]',s):s=re.sub(r'\bcarbocation\b','탄소양이온',s)
                if 'Bucket' in s:
                    s=re.sub(r' ?\(Bucket \d[^)]*\)','',s);s=re.sub(r', Bucket \d\)',')',s);s=re.sub(r'Bucket \d(?:/\d)?\(([^)]*)\)',r'\1',s)
                s=re.sub(r' ?\((?:DIFFER|DIFFERENT|TRUE|FALSE|NOT|CANNOT|INCORRECT|CORRECT|BEST|MOST|LEAST|ALWAYS|BOTH|NEVER|ONLY|CAN change|NOT violate|LOWEST|HIGHEST|MORE|LESS|EXCEPT|SAME|MAJOR|MINOR|WRONG|NO|EVERY|ALL)\)','',s) if re.search('[가-힣]',s) else s
                s=re.sub(r'([가-힣])(\([^()가-힣]{1,30}\))(은|는|이|가|을|를|과|와)(?![가-힣])',lambda m:m.group(1)+m.group(2)+(dict(은='은',는='은',이='이',가='이',을='을',를='을',과='과',와='과') if bat(m.group(1)) else dict(은='는',는='는',이='가',가='가',을='를',를='를',과='와',와='와'))[m.group(3)],s)
                s=josa(s,JLOG)
                if s!=b:n['글']+=1
                return s
            mapstr(o,f)
            if o.get('e'):o['e']=[x for x in o['e'] if x.strip()]
            if o['t']=='number':
                u=o.get('u','');v=re.sub(r'^(electrons?|전자 수)$','개',u)
                if re.search(r'(atoms?|bonds?|carbons?|isomers?|hydrogens?|electrons?|원자 수|탄소 수|수소 수|signals?|products?|structures?)$',u):v='개'
                if re.search(r'^(IHD|DoU|DU|불포화도)$',u):v=''
                if re.search(r'lone pairs?$|pairs?$',u):v='쌍'
                v={'pKa units':'','oxidation number':'','ratio':'','m/z':'','locant':'번','priority':'순위','degrees':'°','% ee':'%','equivalents':'당량','inversion':'번','time(s)':'번'}.get(v,v)
                if v in('alcohols','alkenes','p orbitals','factors','groups','group','centers','chiral centers','arrows','curved arrow','molecules','routes','peaks'):v='개'
                if u!=v:n['단위 '+u]+=1;o['u']=v
            if o['t']=='tap' and o.get('y'):
                for a in list(o['y']):
                    if '다시 확인해 보세요' in o['y'][a]:o['y'][a]=''
                    if not o['y'][a]:del o['y'][a];n['누르기 빈말']+=1
    return n
from rdkit import Chem as _C
def _kek(s):
    # 소문자 방향족 표기를 앱이 쓰는 이중결합 표기로
    if not s or not re.search(r'(?<![A-Z])[cnos](?![a-z])',s):return s
    m=_C.MolFromSmiles(s)
    if m is None:return s
    m=_C.Mol(m);_C.Kekulize(m,clearAromaticFlags=True);return _C.MolToSmiles(m,kekuleSmiles=True)
def kek(Q):
    n=0
    g=lambda s:'§'+_kek(s[1:]) if isinstance(s,str) and s[:1]=='§' else s
    for t in Q:
        for o in Q[t]:
            if o['t'] in('tap','charge'):continue
            b=repr(o)
            for k in('f','g'):
                if isinstance(o.get(k),str) and o['t'] in('draw','order'):o[k]=_kek(o[k])
            if o.get('rx'):o['rx']=[x if i==1 or x=='?' else _kek(x) for i,x in enumerate(o['rx'])]
            if o['t']=='draw' and o.get('p'):o['p']=[[_kek(x[0]),*x[1:]] for x in o['p']]
            if o['t']=='choice':o['o']=[[g(x[0]),g(x[1]),*x[2:]] for x in o['o']]
            if o.get('os'):o['os']=[_kek(x) if x else x for x in o['os']]
            n+=b!=repr(o)
    return n
