import glob,re,json
R=[ # id, old, new
('13-11','자리옮김로 구조','자리옮김으로 구조'),
('26-84','시약을 형성 바로 파괴해요','시약을 생기자마자 망가뜨려요'),
('28-84','생성 바로 NaNH2와','생기자마자 NaNH2와'),
('42-93','상온 바로 계면 중합으로','상온에서도 바로 계면 중합이 일어나'),
('32-63','생성되는 두 고리짜리 고리는?','생기는, 고리가 둘인 화합물은?'),
('32-63','총 8탄소 두 고리짜리 고리를 만들어요','고리가 둘 맞물린 탄소 8개짜리 분자가 돼요'),
('32-63','다리로 올라가 두 고리짜리이 돼요','다리가 되어 고리가 둘이 돼요'),
('46-82','융합된 10π 방향족 두 고리짜리 고리예요','붙어 있고, π 전자 10개인 방향족이에요'),
('33-50','두 고리짜리 고리','고리 두 개짜리 분자'),
('33-62','around the central double bond of heptafulvene/calicene unusually low?','around the central C=C of calicene (a five-membered ring joined to a three-membered ring by C=C) unusually low?'),
('38-82','What happens when an enone is treated with','What forms when cyclohex-2-en-1-one is treated with'),
('45-93','What happens when a beta-keto ester is heated with concentrated aqueous NaOH (or excess NaOEt in EtOH) for a long time?','What can happen when an α,α-disubstituted beta-keto ester is heated with excess NaOEt in EtOH?'),
('45-93','β-keto ester를 과량의 NaOEt/EtOH와 강하게 가열하면 일어날 수 있는 역반응은?','α 탄소에 치환기가 둘 있는 β-keto ester를 과량의 NaOEt/EtOH와 가열하면 어떤 반응이 일어날 수 있나요?'),
('45-93','특히 α,α-이치환 β-keto ester는','α,α-이치환 β-keto ester는'),
('44-68','How can a symmetric cyclic alkene like 1-methylcyclohexene','How can a cyclic alkene like 1-methylcyclohexene'),
('44-91','benzylic alcohol로','benzyl alcohol로'),
('35-81','"benzylic acetate (CH3COOCH2Ph)"','"benzyl acetate (CH3COOCH2Ph)"'),
('35-81','benzylic acetate예요','benzyl acetate예요'),
('09-21','Can water (H2O) act as a strong enough base to protonate itself with HCl (pKa -7)?','Is water (H2O) a strong enough base to take H+ from HCl (pKa -7) completely?'),
('07-05','CH2=C(OH)-CH3)가 공명','CH2=C(OH)-CH3)이 공명'),
('09-37','CH3COOH)을 강한','CH3COOH)를 강한'),
('38-90','(CH3)COOH)을 합성','(CH3)COOH)를 합성'),
('12-68','COOH)은 chiral','COOH)는 chiral'),
('12-67','racemic mixture이에요','racemic mixture예요'),
('19-11','racemic mixture(50:50)은','racemic mixture(50:50)는'),
('P20-11','racemic mixture([α]D = 0°)이','racemic mixture([α]D = 0°)가'),
('23-64','2-phenylacetaldehyde이 돼요','phenylacetaldehyde가 돼요'),
('23-78','2-phenylacetaldehyde이 돼요','phenylacetaldehyde가 돼요'),
('23-78','2-phenylacetaldehyde이에요','phenylacetaldehyde예요'),
('23-81','COOH)과 acetic','COOH)와 acetic'),
('26-89','Ph-B(OH)2)으로','Ph-B(OH)2)로'),
('28-13','(OHC-(CH2)4-CHO, 6C)예요','(OHC-(CH2)4-CHO, 6C)이에요'),
('34-91','COOCH3)을 1H','COOCH3)를 1H'),
('45-09','ethyl phenylacetate을','ethyl phenylacetate를'),
('40-48','pKa 2.98)이 para','pKa 2.98)가 para'),
('40-79','(CH3)2CHCOOH)이 돼요','(CH3)2CHCOOH)가 돼요'),
('41-62','((RCO)2O)을','((RCO)2O)를'),
('41-78','((CH3CO)2O)과','((CH3CO)2O)와'),
]
import sys
files={f:open(f,encoding='utf8').read() for f in glob.glob('/home/claude/app/qb/*.js')}
bad=0
for i,o,n in R:
    ok=0
    for f,s in files.items():
        for m in re.finditer(r'\{"id":"%s"'%re.escape(i),s):
            e=s.find('{"id":"',m.end()); e=e if e>0 else len(s)
            seg=s[m.start():e]
            if o in seg:
                files[f]=s=s[:m.start()]+seg.replace(o,n)+s[e:]; ok=1;break
        if ok:break
    if not ok: bad+=1;print('없음',i,o)
f='/home/claude/app/qb/33.js';s=files[f];a=s.index('{"id":"33-86"');e=s.find('{"id":"',a+5);e=e if e>0 else len(s)
seg=s[a:e]
if '"N":' not in seg: files[f]=s[:a]+seg.replace('"v":["huck"]}','"N":33,"v":["huck"]}')+s[e:]
for f,s in files.items(): open(f,'w',encoding='utf8').write(s)
print('done',bad)
