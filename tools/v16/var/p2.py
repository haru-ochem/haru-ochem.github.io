from p1 import *
# ───── 33·36 방향족 ─────
f=F('huck','방향족인지 가리기',[(33,6),(33,0),(33,5),(36,1),(36,2),(46,5)])
HK=[('C1=CC=CC=C1',6,1,'고리의 탄소 여섯이 모두 p orbital을 가져요.'),('C1=CC=C1',4,0,'π 전자가 4개라 4n이에요.'),('[CH-]1C=CC=C1',6,1,'− 전하의 전자쌍이 π로 들어와요.'),('[CH+]1C=CC=CC=C1',6,1,'빈 p orbital이 고리를 이어 줘요.'),('[CH+]1C=CC=C1',4,0,'빈 p orbital로 이어지지만 전자가 4개예요.'),('[CH+]1C=C1',2,1,'n = 0이면 2개예요.'),('C1=CC=NC=C1',6,1,'N의 비공유 전자쌍은 고리 옆으로 나가 있어 세지 않아요.'),('C1=CNC=C1',6,1,'N의 전자쌍이 π로 들어와요.'),('C1=COC=C1',6,1,'O의 전자쌍 하나가 π로 들어와요.'),('C1=CSC=C1',6,1,'S의 전자쌍 하나가 π로 들어와요.'),('C1=CCC=C1',None,0,'CH2가 sp3라 고리를 도는 길이 끊겨요.'),('C1=CC2=CC=CC=C2C=C1',10,1,'고리 둘이 전자 10개를 함께 써요.'),('C1=CC=CC=CC=C1',8,0,'4n이라 불안정해서 평평함을 피해 접혀요.'),('C1=CNC=N1',6,1,'NH의 전자쌍만 π로 들어와요.'),('C1=CC=CCC=C1',None,0,'CH2가 sp3라 고리를 도는 길이 끊겨요.'),('C1=CC2=CC=CC=C2N1',10,1,'N의 전자쌍까지 전자 10개예요.'),('[CH-]1C=CC=CC=C1',8,0,'전자쌍까지 세면 8개예요.'),('C1CCC=CC1',None,0,'C=C가 하나뿐이고 나머지는 sp3예요.'),('C1=CN=CN=C1',6,1,'두 N의 전자쌍은 모두 고리 옆으로 나가 있어요.'),('[CH-]1C=C1',4,0,'전자쌍까지 세면 4개예요.')]
for s,n,y,w in HK:
    f.ch('Is this ring aromatic, antiaromatic (if planar), or nonaromatic?','이 고리는 방향족일까요?',[('Aromatic','방향족') if y else ('Antiaromatic if planar','평평하면 반방향족') if n else ('Nonaromatic','방향족이 아님 (고리가 끊김)')]+[z for z in[('Aromatic','방향족','고리가 이어지고 π 전자가 4n+2개라야 해요.'),('Antiaromatic if planar','평평하면 반방향족','고리가 이어지고 π 전자가 4n개일 때예요.'),('Nonaromatic','방향족이 아님 (고리가 끊김)','모든 원자에 p orbital이 있어 길이 이어져요.')] if z[0]!=('Aromatic' if y else 'Antiaromatic if planar' if n else 'Nonaromatic')],['고리의 모든 원자에 p orbital이 있는지 먼저 봐요.',w,(f'π 전자는 {n}개. '+('4n+2라 방향족이에요.' if y else '4n이라 방향족이 아니에요.')) if n else '길이 끊기면 전자를 셀 필요도 없어요.'],lv=3 if len(s)<16 else 4,m=s,h='sp3 원자가 있는지부터 보세요.')
    if n:f.num('How many π electrons are in the ring system?','고리의 π 전자는 몇 개일까요?',n,'e⁻',['C=C마다 2개예요.',w,f'모두 {n}개예요.'],lv=3,m=s)
for s,i,w in(('C1=CC=NC=C1',0,''),('C1=CNC=C1',1,''),('C1=CNC=N1',1,'NH'),('C1=COC=C1',1,'O'),('C1=CC2=CC=CC=C2N1',1,'')):pass
f=F('dir','치환기가 이끄는 자리',[(33,3),(36,3),(36,7),(33,7)])
DI_=[('CH3','C',1,'op','전자를 밀어 줘요'),('OH','O',2,'op','O의 전자쌍을 고리에 줘요'),('OCH3','OC',2,'op','O의 전자쌍을 고리에 줘요'),('NH2','N',2,'op','N의 전자쌍을 고리에 줘요'),('NHCOCH3','NC(C)=O',1.5,'op','N의 전자쌍을 고리에 줘요'),('Cl','Cl',-1,'op','전자를 당기지만 전자쌍은 고리에 줘요'),('Br','Br',-1,'op','전자를 당기지만 전자쌍은 고리에 줘요'),('F','F',-.8,'op','전자를 당기지만 전자쌍은 고리에 줘요'),('NO2','[N+](=O)[O-]',-4,'m','전자를 세게 빼요'),('CN','C#N',-3,'m','전자를 빼요'),('COCH3','C(C)=O',-2,'m','C=O가 전자를 빼요'),('COOH','C(=O)O',-2,'m','C=O가 전자를 빼요'),('CO2CH3','C(=O)OC',-2,'m','C=O가 전자를 빼요'),('CHO','C=O',-2,'m','C=O가 전자를 빼요'),('SO3H','S(=O)(=O)O',-3,'m','전자를 세게 빼요'),('CF3','C(F)(F)F',-3,'m','F 셋이 전자를 당겨요'),('C(CH3)3','C(C)(C)C',1,'op','전자를 밀어 줘요'),('N(CH3)3⁺','[N+](C)(C)C',-4,'m','+ 전하가 전자를 세게 당겨요')]
for n,x,a,d,w in DI_:
    s=f'c1ccccc1{x}'
    A=('Ortho/para, faster than benzene','ortho·para, benzene보다 빨라요');B=('Ortho/para, slower than benzene','ortho·para, benzene보다 느려요');C_=('Meta, slower than benzene','meta, benzene보다 느려요');D_=('Meta, faster than benzene','meta, benzene보다 빨라요')
    r=A if a>0 else B if d=='op' else C_
    f.ch(f'Where does {n} direct the next group, and how fast is the reaction?',f'{n}은 다음 치환기를 어디로 이끌고, 반응은 얼마나 빠를까요?',[r]+[(*z,y) for z,y in((A,'고리에 전자를 넉넉히 줄 때예요.'),(B,'halogen에서만 나오는 짝이에요.'),(C_,'고리에서 전자를 뺄 때예요.'),(D_,'이런 짝은 없어요.')) if z!=r],[f'{n}은 {w}.','전자를 주면 ortho와 para, 빼면 meta로 이끌어요.' if n not in('Cl','Br','F') else 'halogen은 예외예요. 느리지만 전자쌍 덕분에 ortho와 para로 이끌어요.'],lv=3,m=s)
    m=M(s);rg=[a_.GetIdx() for a_ in m.GetAtoms() if a_.GetIsAromatic()];c0=next(i for i in rg if any(not y.GetIsAromatic() for y in m.GetAtomWithIdx(i).GetNeighbors()));dist=Chem.GetDistanceMatrix(m);W=[i for i in rg if dist[c0][i] in((1,3) if d=='op' else (2,))]
    f.tap('Tap one ring carbon where the next electrophile prefers to attach.','다음 친전자체가 잘 붙는 고리 탄소를 하나 누르세요.',s,W,{**{str(c0):'가지가 이미 붙은 탄소예요.'},'*':(f'{n}은 ortho와 para로 이끌어요.' if d=='op' else f'{n}은 meta로 이끌어요.')},[f'{n}은 {w}.',('그래서 바로 옆(ortho)과 맞은편(para)에 잘 붙어요.' if d=='op' else '그래서 한 칸 건너(meta)에 붙어요.')],lv=3)
for a,b in itertools.combinations(DI_,2):
    if abs(a[2]-b[2])<1.2 or f.r.random()>.62:continue
    hi,lo=(a,b) if a[2]>b[2] else (b,a)
    f.yn('Which ring reacts faster with Br2 and FeBr3?','Br2와 FeBr3에 더 빨리 반응하는 고리는 어느 것일까요?',[('§c1ccccc1'+hi[1],),('§c1ccccc1'+lo[1],None,f'{lo[0]}은 {lo[4]}.')],['친전자체는 전자가 많은 고리를 좋아해요.',f'{hi[0]}은 {hi[4]}. {lo[0]}은 {lo[4]}.'],lv=3)
f=F('third','세 번째 치환기의 자리',[(36,3),(36,8)])
T3=[('CC1=CC=C([N+](=O)[O-])C=C1',[2,6+0],'CH3의 ortho이면서 NO2의 meta예요.'),('OC1=CC=C([N+](=O)[O-])C=C1',None,'OH의 ortho이면서 NO2의 meta예요.'),('CC1=CC=C(O)C=C1',None,'OH가 CH3보다 세게 이끌어요. OH의 ortho예요.'),('CC(=O)NC1=CC=C(C)C=C1',None,'N 쪽이 더 세요. N의 ortho예요.'),('COC1=CC=C(C#N)C=C1',None,'OCH3의 ortho이면서 CN의 meta예요.'),('CC1=CC=C(C(=O)O)C=C1',None,'CH3의 ortho이면서 COOH의 meta예요.'),('NC1=CC=C(Cl)C=C1',None,'NH2가 Cl보다 세게 이끌어요. NH2의 ortho예요.'),('OC1=CC=C(Cl)C=C1',None,'OH가 Cl보다 세게 이끌어요. OH의 ortho예요.')]
for s,_,w in T3:
    m=M(s);sc=lambda i:{'O':3,'N':4,'C':1,'Cl':.5}[m.GetAtomWithIdx(i).GetSymbol()] if not(m.GetAtomWithIdx(i).GetFormalCharge()>0 or hasattr(m,'x')) else -1
    rg=[a.GetIdx() for a in m.GetAtoms() if a.GetIsAromatic()];best=None
    for i in rg:
        for y in m.GetAtomWithIdx(i).GetNeighbors():
            if y.GetIsAromatic():continue
            v=sc(y.GetIdx()); 
            if y.GetSymbol()=='C' and any(b.GetBondTypeAsDouble()>1 for b in y.GetBonds()):v=-1
            if best is None or v>best[0]:best=(v,i)
    d=Chem.GetDistanceMatrix(m);W=[i for i in rg if d[best[1]][i]==1]
    f.tap('Tap one ring carbon where bromination occurs.','bromination이 일어나는 고리 탄소를 하나 누르세요.',s,W,{'*':'두 가지가 가리키는 자리를 겹쳐 보세요. 더 세게 전자를 주는 쪽을 따라요.'},['전자를 더 세게 주는 가지가 자리를 정해요.',w],lv=4,h='두 가지가 이끄는 자리를 따로 표시하세요.')
# ───── 34·35 분석 ─────
SPM=['CC(C)=O','CCC(C)=O','CCO','CCOC(C)=O','CC(C)O','CCC=O','CC(C)(C)C','CC(C)(C)O','CCOCC','COC(C)=O','CCC(=O)CC','CC(=O)C1=CC=CC=C1','CC1=CC=C(C)C=C1','COC1=CC=CC=C1','CC(C)C(C)=O','CCCBr','CC(C)Br','CC(C)C(=O)O','C1CCCCC1','CC(=O)C(C)(C)C','COC(=O)C1=CC=CC=C1','CC1=CC=C(Br)C=C1','CC1=CC=CC=C1','ClCCCl','CCC(=O)OC','CC(C)OC(C)C','COCCOC','CCC(=O)O','CC1=CC(C)=CC(C)=C1','O=CC1=CC=C(OC)C=C1','CCC1=CC=CC=C1','CC(Cl)Cl','C1CCOC1','C1COCCO1','CCCC=O']
def envs(s,el):
    m=Chem.AddHs(M(s)) if el=='H' else M(s);r=list(Chem.CanonicalRankAtoms(m,breakTies=False));c=collections.OrderedDict()
    for a in m.GetAtoms():
        if a.GetSymbol()==el:c.setdefault(r[a.GetIdx()],[]).append(a.GetIdx())
    return m,c
f=F('nmrn','NMR 신호 수',[(34,2),(34,7),(34,0),(34,3),(35,3)])
for s in SPM:
    _,h_=envs(s,'H');_,c_=envs(s,'C')
    f.num('How many ¹H NMR signals does this molecule show?','¹H NMR 신호는 몇 개일까요?',len(h_),'signals',['같은 자리에 있는 H는 신호 하나예요. 대칭으로 겹치는 자리도 하나로 세요.','H의 수로 보면 '+', '.join(f'{len(v)}H' for v in h_.values())+f'. 신호는 {len(h_)}개예요.'],lv=2 if len(h_)<4 else 3,m=s,key=[s,'h'])
    f.num('How many ¹³C NMR signals does this molecule show?','¹³C NMR 신호는 몇 개일까요?',len(c_),'signals',['서로 다른 자리의 탄소마다 신호가 하나예요.',f'대칭으로 겹치는 탄소를 묶으면 {len(c_)}가지예요.'],lv=3,m=s,key=[s,'c'])
    if 1<len(h_)<=4:
        from math import gcd
        v=[len(x) for x in h_.values()];g=gcd(*v);t=' : '.join(str(x//g) for x in sorted(v,reverse=True));o=[];
        for z in(sorted([x//g+(1 if i==0 else 0) for i,x in enumerate(sorted(v,reverse=True))],reverse=True),sorted([x//g+(1 if i==len(v)-1 else 0) for i,x in enumerate(sorted(v,reverse=True))],reverse=True),sorted([1]*len(v))):
            u=' : '.join(map(str,z));
            if u!=t and u not in[q[0] for q in o]:o.append((u,None,'신호마다 H가 몇 개인지 다시 세어 보세요.'))
        f.ch('What is the ratio of the ¹H signal areas (largest first)?','¹H 신호의 넓이 비는 얼마일까요? 큰 것부터 적었어요.',[(t,)]+o,['넓이는 그 신호에 들어 있는 H의 수를 따라요.',', '.join(f'{x}H' for x in sorted(v,reverse=True))+f'라 {t}예요.'],lv=3,m=s,key=[s,'a'])
f=F('split','갈라짐: n+1',[(34,7),(34,3),(35,6),(34,8)])
SN_=['','singlet','doublet','triplet','quartet','quintet','sextet','septet','octet','nonet'];SKO={'singlet':'한 줄','doublet':'두 줄','triplet':'세 줄','quartet':'네 줄','quintet':'다섯 줄','sextet':'여섯 줄','septet':'일곱 줄','octet':'여덟 줄','nonet':'아홉 줄'}
for s in SPM+['CC(C)CO','CCCI','CC(Cl)C(=O)O','CCN(CC)CC','ClC(Cl)CC']:
    m=M(s);seen=set();r=list(Chem.CanonicalRankAtoms(m,breakTies=False))
    for a in m.GetAtoms():
        if a.GetSymbol()!='C' or a.GetIsAromatic() or not a.GetTotalNumHs() or r[a.GetIdx()] in seen or a.IsInRing():continue
        seen.add(r[a.GetIdx()]);n=0;ks=set();ok=True
        for y in a.GetNeighbors():
            if y.GetSymbol()=='C' and y.GetTotalNumHs():
                if y.GetIsAromatic():ok=False
                if r[y.GetIdx()]==r[a.GetIdx()]:continue
                n+=y.GetTotalNumHs();ks.add(r[y.GetIdx()])
        if not ok or n>8:continue
        if len(ks)>1 and 'C=O' in s and n and any(y.GetTotalNumHs()==1 and any(b.GetBondTypeAsDouble()==2 for b in y.GetBonds()) for y in a.GetNeighbors()):continue
        k=SN_[n+1];g=NMX[a.GetTotalNumHs()];tot=sum(1 for z in m.GetAtoms() if r[z.GetIdx()]==r[a.GetIdx()])*a.GetTotalNumHs()
        near=' 옆 탄소의 H'
        o=[SN_[x+1] for x in(n-1,n+1,n+2,n-2,0) if 0<=x<=8 and x!=n]
        d_=[i.GetIdx() for i in m.GetAtoms() if r[i.GetIdx()]==r[a.GetIdx()]]
        nbt=', '.join(sorted({NMX[y.GetTotalNumHs()] for y in a.GetNeighbors() if y.GetSymbol()=='C' and y.GetTotalNumHs() and r[y.GetIdx()]!=r[a.GetIdx()]},reverse=True))
        mult=sum(1 for q in m.GetAtoms() if q.GetSymbol()=='C' and q.GetTotalNumHs()==a.GetTotalNumHs() and not q.GetIsAromatic() and r[q.GetIdx()]!=r[a.GetIdx()])
        if mult:continue
        f.ch(f'Into how many lines is the {g} ({tot}H) signal split?',f'이 분자의 {g} 신호({tot}H)는 어떻게 갈라질까요?',[(k,f'{k} ({SKO[k]})')]+[(x,f'{x} ({SKO[x]})',f'옆 H가 {SN_.index(x)-1}개일 때예요.') for x in dict.fromkeys(o)][:3],['이 신호의 탄소와 바로 이웃한 탄소에 붙은 H를 세요. O나 C=O 너머의 H는 세지 않아요.',f'이웃한 H는 {n}개{f" ({nbt})" if nbt else ""}예요.',f'n + 1 = {n+1}줄이라 {k}예요.'],lv=3,m=s,key=[s,g])
SH_=[('RCHO','aldehyde의 CHO','9.5–10'),('Ar–H','benzene 고리의 H','7–8'),('C=C–H','alkene의 H','5–6'),('O–CH3 or O–CH2','O 옆의 CH3, CH2','3.3–4'),('C=O–CH3','C=O 옆의 CH3','2–2.5'),('R–CH3','alkyl의 CH3','0.8–1'),('COOH','carboxylic acid의 COOH','10–12'),('C≡C–H','끝 alkyne의 H','2–3')]
f=F('shift1','화학 이동으로 자리 찾기',[(34,3),(34,7),(34,8)])
for s,want,ppm,k in(('CCOC(C)=O',2,'4.1','O 옆의 CH2'),('CC(C)=O',0,'2.1','C=O 옆의 CH3'),('CCC=O',2,'9.8','aldehyde의 H'),('COC1=CC=CC=C1',0,'3.8','O 옆의 CH3'),('CC(=O)C1=CC=CC=C1',0,'2.6','C=O 옆의 CH3'),('CC1=CC=CC=C1',0,'2.3','benzene 옆의 CH3'),('CCBr',1,'3.4','Br 옆의 CH2'),('CC(C)C(=O)OC',6,'3.7','O 옆의 CH3'),('C=CC1=CC=CC=C1',0,'5.2–5.8','C=C 끝의 H'),('CC(C)O',1,'4.0','O가 달린 CH'),('COCCO',0,'3.4','O 옆의 CH3'),('CCC(=O)OCC',5,'4.1','O 옆의 CH2'),('CCCN',2,'2.7','N 옆의 CH2'),('O=CC1=CC=CC=C1',1,'10.0','aldehyde의 H')):
    m=M(s);r=list(Chem.CanonicalRankAtoms(m,breakTies=False));w=[a.GetIdx() for a in m.GetAtoms() if r[a.GetIdx()]==r[want]]
    f.tap(f'Tap the carbon whose H appears near {ppm} ppm.',f'{ppm} ppm 근처에 나오는 H가 붙은 탄소를 누르세요.',s,w,{'*':'전기음성도가 큰 원자나 π 결합에 가까울수록 ppm이 커져요.'},['둘레의 전자를 빼앗길수록 왼쪽(큰 ppm)에 나와요.',f'{ppm} ppm은 {k} 자리예요.'],lv=3)
for i,(a,k,p) in enumerate(SH_):
    f.ch(f'Which hydrogen appears at about {p} ppm?',f'{p} ppm 근처에 나오는 H는 무엇일까요?',[(a,k)]+[(b,kk,f'{q} ppm 근처예요.') for b,kk,q in f.r.sample([z for z in SH_ if z[0]!=a],3)],['0–2는 alkyl, 2–3은 C=O 옆, 3–4는 O 옆, 5–6은 alkene, 7–8은 benzene, 9–10은 aldehyde예요.'],lv=2)
IR=[('CCCO','3200–3600 cm⁻¹, broad','O–H','alcohol',['CCC=O','CCOC','CCCC']),('CC(C)=O','1715 cm⁻¹, strong','C=O','ketone',['CC(C)O','CCOC','C=CC']),('CCC(=O)O','2500–3300 very broad and 1710 cm⁻¹','COOH의 O–H와 C=O','carboxylic acid',['CCCO','CC(C)=O','CC(=O)OC']),('CCC#N','2250 cm⁻¹, sharp','C≡N','nitrile',['CCCN','CC(N)=O','C=CC']),('CCC#C','3300 sharp and 2120 cm⁻¹','≡C–H와 C≡C','끝 alkyne',['CC#CC','C=CCC','CCCO']),('CCC=O','2720, 2820 and 1725 cm⁻¹','CHO의 C–H와 C=O','aldehyde',['CC(C)=O','CC(=O)OC','CCCO']),('CCOC(C)=O','1740 and 1240 cm⁻¹','ester의 C=O와 C–O','ester',['CC(C)=O','CCOCC','CC(=O)O']),('CCCN','3300–3500 cm⁻¹, two peaks','NH2','1차 amine',['CCNC','CN(C)C','CCCO']),('CC(N)=O','3350, 3180 and 1650 cm⁻¹','NH2와 amide의 C=O','amide',['CCCN','CC(=O)OC','CC(C)=O']),('CC(=O)Cl','1800 cm⁻¹, strong','산 염화물의 C=O','산 염화물',['CC(N)=O','CC(C)=O','CC(=O)OC']),('CCOCC','1120 cm⁻¹, no C=O and no O–H','C–O','ether',['CCCCO','CCC(C)=O','CC(=O)OC']),('C=CCCC','1640 and 3080 cm⁻¹','C=C와 =C–H','alkene',['CCCCC','CCC#CC','CC(C)=O'])]
f=F('ir','IR 봉우리로 작용기 찾기',[(34,1),(34,6),(34,0),(34,8),(42,5),(38,6),(39,5),(40,5),(46,5)])
for s,p,b,k,o in IR:
    f.ch(f'Which compound shows this IR absorption: {p}?',f'IR에서 {p}이 보여요. 어떤 물질일까요?'.replace('broad','(넓음)').replace('very (넓음)','(아주 넓음)').replace('strong','(셈)').replace('sharp','(날카로움)').replace('two peaks','(두 줄)').replace('no C=O and no O–H','C=O와 O–H는 없음').replace(' and ',', ').replace(', (',' ('),[('§'+s,)]+[('§'+x,None,'이 신호를 낼 결합이 없거나 자리가 달라요.') for x in o],[f'이 자리는 {b}의 신호예요.',f'그래서 {k}이에요.'],lv=3,h='3000보다 위, 2200 근처, 1700 근처를 차례로 보세요.')
CO_=[('CC(=O)Cl',1800,'산 염화물','Cl이 전자를 당겨 C=O가 세져요'),('CC(=O)OC(C)=O',1820,'산 무수물','C=O 둘이 함께 떨려요'),('CC(=O)OC',1740,'ester','O가 전자를 당겨 조금 세져요'),('CCC=O',1725,'aldehyde','기준에 가까워요'),('CC(C)=O',1715,'ketone','기준이에요'),('CC(=O)C1=CC=CC=C1',1685,'고리와 이어진 ketone','고리와 공명해 약해져요'),('C=CC(C)=O',1685,'C=C와 이어진 ketone','C=C와 공명해 약해져요'),('CC(N)=O',1650,'amide','N이 전자쌍을 줘서 약해져요'),('O=C1CCC1',1785,'사각 고리 ketone','고리가 좁아 C=O가 세져요'),('O=C1CCCC1',1745,'오각 고리 ketone','고리가 조금 좁아요'),('O=C1CCCCC1',1715,'육각 고리 ketone','무리가 없어요')]
for a,b in itertools.combinations(CO_,2):
    if abs(a[1]-b[1])<25 or f.r.random()>.5:continue
    hi,lo=(a,b) if a[1]>b[1] else (b,a)
    f.yn('Which C=O absorbs at the higher wavenumber?','C=O가 더 큰 파수에서 나오는 것은 어느 것일까요?',[('§'+hi[0],),('§'+lo[0],None,f'{lo[1]} cm⁻¹ 근처예요. {lo[3]}.')],['C=O가 셀수록 큰 파수에서 떨려요.',f'{hi[2]}: {hi[1]} cm⁻¹. {hi[3]}.'],lv=3)
f=F('ms','질량 분석: M⁺와 조각',[(35,0),(35,5),(34,0)])
for s in ['CCO','CC(C)=O','CCCCC','CC1=CC=CC=C1','CCOCC','CCN','CCC(C)=O','C1CCCCC1','CC(=O)OCC','NC1=CC=CC=C1','CCC#N','OC1=CC=CC=C1','CC(=O)C1=CC=CC=C1','CCCCO','C=CCCC','CCC(=O)O','CN(C)C','O=CC1=CC=CC=C1']:
    m=M(s);w={'H':1,'C':12,'N':14,'O':16};H=sum(a.GetTotalNumHs() for a in m.GetAtoms());c=collections.Counter(a.GetSymbol() for a in m.GetAtoms());t=H+sum(w[k]*v for k,v in c.items())
    f.num('At what m/z does the molecular ion appear?','분자 이온 M⁺는 m/z 몇에 나올까요?',t,'m/z',['C 12, H 1, N 14, O 16을 더해요.',' + '.join([f'{w[k]}×{v}' for k,v in c.items()]+[f'1×{H}'])+f' = {t}예요.']+(['N이 하나라 홀수예요.'] if c['N']==1 else []),lv=2,m=s)
for q,ko,a,W,L in(('M⁺ and M+2 are equal in height (1:1). Which atom is present?','M⁺와 M+2의 높이가 1:1이에요. 어떤 원자가 있을까요?',('Br',),[('Cl',None,'Cl이면 3:1이에요.'),('I',None,'I는 동위원소가 하나뿐이라 M+2가 없어요.'),('N',None,'N은 M⁺를 홀수로 만들어요.')],['⁷⁹Br과 ⁸¹Br이 거의 반반이에요.']),('M⁺ and M+2 are in a 3:1 ratio. Which atom is present?','M⁺와 M+2의 높이가 3:1이에요. 어떤 원자가 있을까요?',('Cl',),[('Br',None,'Br이면 1:1이에요.'),('S',None,'S의 M+2는 4%쯤이에요.'),('F',None,'F는 동위원소가 하나뿐이에요.')],['³⁵Cl과 ³⁷Cl이 3:1로 섞여 있어요.']),('The molecular ion is at an odd m/z. What does this suggest?','M⁺의 m/z가 홀수예요. 무엇을 뜻할까요?',('An odd number of N atoms','N이 홀수 개 있어요'),[('An odd number of O atoms','O가 홀수 개 있어요','O의 수는 홀짝에 영향을 주지 않아요.'),('A ring is present','고리가 있어요','고리는 H를 둘씩 줄여 홀짝이 그대로예요.'),('A halogen is present','halogen이 있어요','halogen은 M+2로 알아봐요.')],['C, H, O만 있으면 M⁺는 언제나 짝수예요.','N은 결합이 셋이라 하나마다 H 수가 하나 달라져 홀수가 돼요.'])):f.ch(q,ko,[a]+W,L,lv=3)
for s,mz,fr_,ko in(('CCC(C)=O',43,'CH3CO⁺','α-cleavage: C=O 옆이 끊어져요'),('CC(=O)C1=CC=CC=C1',105,'PhCO⁺','α-cleavage: C=O 옆 CH3가 떨어져요'),('CC1=CC=CC=C1',91,'C7H7⁺ (tropylium)','benzyl 자리의 H가 떨어져요'),('CCO',31,'CH2=OH⁺','O 옆의 C–C가 끊어져요'),('CC(C)(C)CC',57,'(CH3)3C⁺','3차 양이온이 가장 안정해요'),('CCCC1=CC=CC=C1',91,'C7H7⁺ (tropylium)','benzyl 옆 C–C가 끊어져요'),('CCCCN',30,'CH2=NH2⁺','N 옆의 C–C가 끊어져요'),('CCC(=O)CC',57,'CH3CH2CO⁺','C=O 옆이 끊어져요')):
    o=[x for x in(15,29,31,43,57,77,91,105,30) if x!=mz];f.r.shuffle(o)
    f.ch('What is the m/z of the most characteristic fragment (often the base peak)?','가장 두드러진 조각의 m/z는 얼마일까요?',[(f'{mz}',)]+[(str(x),None,'이 조각은 여기서 가장 안정한 양이온이 아니에요.') for x in o[:3]],[f'{ko}.',f'생긴 {fr_}이 안정해서 {mz}에 크게 나와요.'],lv=4,m=s,h='끊어진 뒤 가장 안정한 양이온을 찾으세요.')
f=F('unk','단서로 구조 맞히기',[(34,8),(34,5),(34,4),(35,1) if 0 else (35,3)])
UK=[('CC(C)=O','C3H6O','1715 cm⁻¹','2.1 (6H, singlet)',['CCC=O','C=CCO','CC1CO1']),('CCOC(C)=O','C4H8O2','1740 cm⁻¹','1.3 (3H, triplet), 2.0 (3H, singlet), 4.1 (2H, quartet)',['CCC(=O)OC','CCCC(=O)O','CC(C)C(=O)O']),('CCC(=O)OC','C4H8O2','1740 cm⁻¹','1.1 (3H, triplet), 2.3 (2H, quartet), 3.7 (3H, singlet)',['CCOC(C)=O','CCCC(=O)O','CC(C)OC=O']),('CC(C)O','C3H8O','3350 cm⁻¹ broad','1.2 (6H, doublet), 4.0 (1H, septet), 2.2 (1H, singlet)',['CCCO','CCOC']),('CCC=O','C3H6O','1725, 2720 cm⁻¹','1.1 (3H, triplet), 2.5 (2H), 9.8 (1H)',['CC(C)=O','C=CCO','CC1CO1']),('COC1=CC=CC=C1','C7H8O','no O–H, no C=O','3.8 (3H, singlet), 6.9–7.3 (5H)',['OCC1=CC=CC=C1','CC1=CC=C(O)C=C1','CC1=CC=CC=C1O']),('OCC1=CC=CC=C1','C7H8O','3330 cm⁻¹ broad','4.6 (2H, singlet), 7.3 (5H), 2.0 (1H)',['COC1=CC=CC=C1','CC1=CC=C(O)C=C1','CC1=CC=CC=C1O']),('CC(=O)C1=CC=CC=C1','C8H8O','1685 cm⁻¹','2.6 (3H, singlet), 7.4–8.0 (5H)',['O=CCC1=CC=CC=C1','CC1=CC=C(C=O)C=C1','C=COC1=CC=CC=C1']),('CC1=CC=C(C=O)C=C1','C8H8O','1700, 2730 cm⁻¹','2.4 (3H, singlet), 7.3 (2H, doublet), 7.8 (2H, doublet), 10.0 (1H)',['CC(=O)C1=CC=CC=C1','O=CCC1=CC=CC=C1']),('CC(C)(C)O','C4H10O','3380 cm⁻¹ broad','1.3 (9H, singlet), 1.6 (1H, singlet)',['CCCCO','CCOCC','CCC(C)O']),('CCOCC','C4H10O','1120 cm⁻¹, no O–H','1.2 (6H, triplet), 3.5 (4H, quartet)',['CCCCO','CC(C)(C)O','CCCOC']),('CC(C)C(=O)O','C4H8O2','2500–3300 broad, 1705 cm⁻¹','1.2 (6H, doublet), 2.6 (1H, septet), 11.9 (1H)',['CCCC(=O)O','CCOC(C)=O','CCC(=O)OC']),('CC1=CC=C(C)C=C1','C8H10','no C=O, no O–H','2.3 (6H, singlet), 7.1 (4H, singlet)',['CCC1=CC=CC=C1','CC1=CC=CC(C)=C1','CC1=CC=CC=C1C']),('CCC1=CC=CC=C1','C8H10','no C=O, no O–H','1.2 (3H, triplet), 2.6 (2H, quartet), 7.2 (5H)',['CC1=CC=C(C)C=C1','CC1=CC=CC=C1C']),('CC(C)Br','C3H7Br','no O–H, no C=O','1.7 (6H, doublet), 4.3 (1H, septet)',['CCCBr']),('CCCBr','C3H7Br','no O–H, no C=O','1.0 (3H, triplet), 1.9 (2H, sextet), 3.4 (2H, triplet)',['CC(C)Br']),('ClCCCl','C2H4Cl2','no O–H, no C=O','3.7 (4H, singlet)',['CC(Cl)Cl']),('CC(Cl)Cl','C2H4Cl2','no O–H, no C=O','2.1 (3H, doublet), 5.9 (1H, quartet)',['ClCCCl']),('CC(=O)C(C)(C)C','C6H12O','1710 cm⁻¹','1.1 (9H, singlet), 2.1 (3H, singlet)',['CCCCC(C)=O','O=CCCCCC','CC(C)CC(C)=O']),('CCC(=O)CC','C5H10O','1715 cm⁻¹','1.1 (6H, triplet), 2.4 (4H, quartet)',['CCCC(C)=O','CC(C)C(C)=O','CCCCC=O'])]
for s,fm,ir,nm_,o in UK:
    assert form(s)==fm,(s,form(s),fm)
    assert all(form(x)==fm for x in o),(s,[form(x) for x in o])
    g=[('§'+s,)]+[('§'+x,None,'신호의 수나 갈라짐이 단서와 맞지 않아요.') for x in o]
    C=int(re.match(r'C(\d+)',fm)[1]);H=int(re.search(r'H(\d+)',fm)[1]);X=len(re.findall('Br|Cl',fm))+(1 if 'Cl2' in fm else 0);u=ihd(C,H,0,X)
    a=(f'{fm}. IR: {ir}. ¹H NMR (δ): {nm_}. Which structure fits?',f'{fm}, IR {ir}, ¹H NMR {nm_}예요. 어떤 구조일까요?'.replace('no O–H, no C=O','O–H와 C=O 없음').replace('no O–H','O–H 없음').replace('no C=O','C=O 없음').replace('broad','(넓음)'))
    L=[f'불포화도는 {u}이에요.'+(' 고리나 π 결합이 없어요.' if u==0 else ' benzene 고리를 떠올리세요.' if u>=4 else ' C=O나 C=C, 고리 하나예요.'),'넓이로 H 수를, 갈라짐으로 이웃 H 수를 읽어요.','조각을 이으면 답이 하나로 정해져요.']
    (f.ch if len(g)>2 else f.yn)(*a,g,L,lv=5,h='분자식에서 불포화도부터 구하세요.')
    f.num(f'{fm}: what is the degree of unsaturation?',f'{fm}의 불포화도는 얼마일까요?',u,'',[f'(2×{C}+2 − {H+X}) ÷ 2 = {u}이에요.'],lv=2)
f=F('light','빛과 에너지',[(35,1),(35,4),(35,7)])
for a,b,n,k in((250,500,'wavelength','파장'),(200,400,'wavelength','파장'),(300,600,'wavelength','파장')):
    f.ch(f'Light of {a} nm vs {b} nm: how do their photon energies compare?',f'{a} nm 빛과 {b} nm 빛의 에너지를 견주면 어떨까요?',[(f'{a} nm has twice the energy',f'{a} nm가 두 배예요'),(f'{b} nm has twice the energy',f'{b} nm가 두 배예요','파장이 길수록 에너지가 작아요.'),('They are equal','같아요','E = hc/λ라 파장이 다르면 달라요.')],['E = hc/λ예요. 파장이 반이면 에너지는 두 배예요.'],lv=2)
for l in(254,400,500,700,280,350):
    f.num(f'Energy of {l} nm light in kJ/mol? (E = 119,700/λ)',f'{l} nm 빛의 에너지는 몇 kJ/mol일까요? E = 119,700 ÷ λ(nm)예요.',round(119700/l),'kJ/mol',[f'119,700 ÷ {l} = {round(119700/l)}이에요.'],lv=2,tol=2)
UV=[('C=C',165),('C=CC=C',217),('C=CC=CC=C',258),('C=CC=CC=CC=C',290)]
for a,b in itertools.combinations(UV,2):f.yn('Which molecule absorbs at the longer wavelength?','더 긴 파장의 빛을 흡수하는 것은 어느 것일까요?',[('§'+b[0],),('§'+a[0],None,f'{a[1]} nm 근처예요. 이어진 C=C가 더 적어요.')],['C=C가 길게 이어질수록 두 에너지 준위의 간격이 좁아져요.',f'간격이 좁으면 긴 파장을 흡수해요. {b[1]} nm 근처예요.'],lv=3)
for a,b in(('C=CC=CC','C=CCC=C'),('C=CC(C)=O','C=CCCC(C)=O'),('C1=CC=CCC1','C1=CCC=CC1'),('C=CC1=CC=CC=C1','C=CCC1=CC=CC=C1')):f.yn('Which molecule absorbs at the longer wavelength?','더 긴 파장의 빛을 흡수하는 것은 어느 것일까요?',[('§'+a,),('§'+b,None,'사이에 sp3 탄소가 끼어 π 결합이 이어지지 않아요.')],['π 결합이 한 칸 건너 이어져야 전자가 넓게 퍼져요.','이어진 쪽이 간격이 좁아 긴 파장을 흡수해요.'],lv=3)
for A,e,l,c in((0.75,15000,1,None),(0.44,22000,1,None),(1.20,12000,1,None),(0.30,6000,1,None),(0.90,18000,2,None)):
    f.num(f'A = {A:g}, ε = {e:,} M⁻¹cm⁻¹, path {l} cm. Concentration in 10⁻⁵ M?',f'흡광도 {A:g}, ε {e:,}, 길이 {l} cm예요. 농도는 몇 ×10⁻⁵ M일까요?',round(A/e/l*1e5,2),'×10⁻⁵ M',['A = εcl이니 c = A ÷ (ε × l)예요.',f'{A:g} ÷ ({e:,} × {l}) = {round(A/e/l*1e5,2):g}×10⁻⁵ M이에요.'],lv=3,tol=.06)
f=F('dept','DEPT로 CH, CH2, CH3 가리기',[(35,3),(35,7)])
for s in ['CCC(C)=O','CC(C)CO','CCOC(C)=O','CC(C)C(=O)O','C=CCC','CC1=CC=CC=C1','CCCO','CC(C)(C)O','CC(=O)CC(C)C','C1CCCCC1','CCC(=O)OC','COC1=CC=CC=C1','CC(C)Br','O=CC1=CC=CC=C1','CC1=CC=C(C)C=C1','CCC(C)O','CC(=O)C(C)C','CC(C)=CC']:
    m=M(s);r=list(Chem.CanonicalRankAtoms(m,breakTies=False));c=collections.Counter()
    for k in {r[a.GetIdx()]:a.GetTotalNumHs() for a in m.GetAtoms() if a.GetSymbol()=='C'}.values():c[k]+=1
    f.num('How many peaks point UP in DEPT-135?','DEPT-135에서 위로 향하는 신호는 몇 개일까요?',c[3]+c[1],'peaks',['DEPT-135에서는 CH3와 CH가 위, CH2가 아래, H 없는 탄소는 안 나와요.',f'CH3 {c[3]}가지, CH {c[1]}가지라 {c[3]+c[1]}개예요.'],lv=3,m=s,key=[s,'u'])
    f.num('How many peaks point DOWN in DEPT-135?','DEPT-135에서 아래로 향하는 신호는 몇 개일까요?',c[2],'peaks',['DEPT-135에서 아래로 향하는 것은 CH2뿐이에요.',f'서로 다른 CH2는 {c[2]}가지예요.'],lv=3,m=s,key=[s,'d'])
    f.num('How many carbon signals disappear in DEPT-135?','DEPT-135에서 사라지는 탄소 신호는 몇 개일까요?',c[0],'peaks',['H가 하나도 없는 탄소는 DEPT에 나오지 않아요.',f'그런 탄소는 {c[0]}가지예요.'],lv=3,m=s,key=[s,'q'])
# ───── 38·41·42·43·46 견주기 ─────
f=F('acylr','활발한 차례',[(41,2),(41,6),(41,0),(41,1),(42,6),(42,2)])
AY=[('CC(=O)Cl',5,'산 염화물','Cl⁻는 아주 잘 떠나고 전자를 거의 주지 않아요'),('CC(=O)OC(C)=O',4,'산 무수물','carboxylate가 잘 떠나요'),('CC(=O)SC',3,'thioester','S는 전자를 잘 나눠 주지 못해요'),('CC(=O)OC',2.5,'ester','O가 전자를 조금 나눠 줘요'),('CC(N)=O',1,'amide','N이 전자를 깊이 나눠 주고 잘 떠나지도 않아요'),('CC(=O)[O-]',0,'carboxylate','− 전하 때문에 친핵체가 다가오지 못해요')]
for a,b in itertools.combinations(AY,2):
    f.yn('Which acyl compound reacts faster with a nucleophile?','친핵체와 더 빨리 반응하는 것은 어느 것일까요?',[('§'+a[0],),('§'+b[0],None,f'{b[2]}예요. {b[3]}.')],['떠나는 기가 약한 염기일수록, 전자를 덜 나눠 줄수록 활발해요.',f'{a[2]}: {a[3]}.'],lv=2)
    f.yn(f'Can {a[2] if 0 else "the first compound"} be converted into the second in one easy step?','왼쪽 것을 오른쪽 것으로 한 번에 쉽게 바꿀 수 있을까요?',[('Yes, it goes downhill in reactivity','네, 덜 활발한 쪽으로 내려가요'),('No, it would go uphill','아니요, 거슬러 올라가요','활발한 쪽에서 덜 활발한 쪽으로는 쉽게 가요.')],['활발한 차례는 산 염화물 > 산 무수물 > thioester > ester > amide > carboxylate예요.','위에서 아래로만 쉽게 바뀌어요.'],lv=3,pair=[kek(a[0]),kek(b[0])])
    f.yn('Can the first compound be converted into the second in one easy step?','왼쪽 것을 오른쪽 것으로 한 번에 쉽게 바꿀 수 있을까요?',[('No, it would go uphill','아니요, 거슬러 올라가요'),('Yes, it goes downhill in reactivity','네, 덜 활발한 쪽으로 내려가요','왼쪽이 덜 활발해요. 활발한 쪽으로는 저절로 가지 않아요.')],['활발한 차례는 산 염화물 > 산 무수물 > thioester > ester > amide > carboxylate예요.','거슬러 가려면 SOCl2처럼 힘센 시약이 있어야 해요.'],lv=3,pair=[kek(b[0]),kek(a[0])])
AY_=[('CC=O',4),('CC(C)=O',3),('C=O',5),('CC(C)C(=O)C(C)C',2),('O=CC1=CC=CC=C1',3.4),('CC(=O)C1=CC=CC=C1',2.2),('ClC(Cl)(Cl)C=O',5.6),('CC(=O)OC',1),('CC(N)=O',.3)]
f=F('coreact','C=O의 활발함',[(38,3),(38,7),(38,6),(38,1)])
RYW={'CC=O':'H가 하나라 덜 막혔어요.','CC(C)=O':'alkyl 둘이 막고 전자를 밀어 줘요.','C=O':'막는 것이 없어요.','CC(C)C(=O)C(C)C':'양쪽이 꽉 막혀 있어요.','O=CC1=CC=CC=C1':'고리가 전자를 나눠 줘요.','CC(=O)C1=CC=CC=C1':'고리가 전자를 나눠 주고 alkyl도 막아요.','ClC(Cl)(Cl)C=O':'Cl 셋이 전자를 당겨 탄소가 더 +예요.','CC(=O)OC':'O가 전자쌍을 나눠 줘요.','CC(N)=O':'N이 전자쌍을 깊이 나눠 줘요.'}
for a,b in itertools.combinations(AY_,2):
    if abs(a[1]-b[1])<.55:continue
    hi,lo=(a,b) if a[1]>b[1] else (b,a)
    f.yn('Which carbonyl compound adds a nucleophile faster?','친핵체가 더 빨리 붙는 C=O는 어느 것일까요?',[('§'+hi[0],),('§'+lo[0],None,RYW[lo[0]])],['덜 막히고, 탄소가 더 +를 띨수록 빨라요.',RYW[hi[0]]],lv=2)
f=F('base','amine의 염기 세기',[(46,6),(46,1),(46,5),(46,4)])
BZ=[('CCN',10.8,'N의 전자쌍이 그대로 남아 있어요.'),('NC1=CC=CC=C1',4.6,'전자쌍이 benzene 고리로 퍼져요.'),('C1=CC=NC=C1',5.2,'전자쌍이 sp2 orbital에 있어 핵에 가까워요.'),('CC(N)=O',-0.5,'전자쌍이 C=O로 퍼져요.'),('C1=CNC=C1',-3.8,'전자쌍이 방향족 π의 일부예요.'),('C1CCNCC1',11.3,'2차 amine이라 전자쌍이 넉넉해요.'),('CC1=CC=C(N)C=C1',5.1,'CH3가 전자를 밀어 줘요.'),('NC1=CC=C([N+](=O)[O-])C=C1',1.0,'NO2가 전자를 빼가요.'),('CC#N',-10,'전자쌍이 sp orbital에 있어 아주 꽉 잡혀 있어요.'),('COC1=CC=C(N)C=C1',5.3,'OCH3가 전자를 줘요.'),('N',9.2,'기준이에요.'),('NC(N)=N',13.6,'H⁺가 붙으면 + 전하가 N 셋에 나뉘어요.')]
for a,b in itertools.combinations(BZ,2):
    if abs(a[1]-b[1])<.4 or f.r.random()>.95:continue
    hi,lo=(a,b) if a[1]>b[1] else (b,a)
    f.yn('Which compound is the stronger base?','더 센 염기는 어느 것일까요?',[('§'+hi[0],),('§'+lo[0],None,f'{lo[2]} 짝산의 pKa는 {num(lo[1])}예요.')],['N의 전자쌍을 얼마나 쉽게 내줄 수 있는지 봐요.',f'{hi[2]} 짝산의 pKa는 {num(hi[1])}예요.'],lv=3,h='N의 전자쌍이 어디에 있는지 보세요.')
for s,w,n in(('C1=CNC=N1',4,'pyridine형 N'),('NCC1=CC=NC=C1',0,'sp3의 N'),('CN1C=NC=C1',3,'pyridine형 N'),('NC1=CC=C(CN)C=C1',6,'sp3의 N'),('CC(=O)NCCN',6,'amide가 아닌 N'),('CN(C)C1=CC=NC=C1',6,'고리 속 N'),('NCCC1=CNC2=CC=CC=C12',0,'sp3의 N')):
    m=M(s);assert m.GetAtomWithIdx(w).GetSymbol()=='N',(s,w)
    f.tap('Tap the most basic nitrogen.','가장 센 염기인 N을 누르세요.',s,[w],{'*':'이 N의 전자쌍은 퍼져 있거나 방향족에 쓰이고 있어요.'},['전자쌍이 공명이나 방향족에 묶이지 않은 N을 찾아요.',f'{n}이 H⁺를 받아요.'],lv=4)
f=F('enol','α 탄소와 enol',[(43,0),(43,7),(43,6),(43,2)])
EO=['CC(C)=O','CCC(C)=O','O=C1CCCCC1','CC(=O)C1=CC=CC=C1','CC(C)C=O','CC(C)(C)C=O','O=CC1=CC=CC=C1','CCC(=O)CC','CC(=O)C(C)(C)C','CC(=O)CC(C)=O','O=C1CCCC1','CCOC(C)=O','CC(C)C(=O)C(C)C','CCC=O','O=C(C1=CC=CC=C1)C1=CC=CC=C1']
for s in EO:
    m=M(s);al={n.GetIdx() for a in m.GetSubstructMatches(Chem.MolFromSmarts('[CX3]=[OX1]')) for n in m.GetAtomWithIdx(a[0]).GetNeighbors() if n.GetSymbol()=='C' and n.GetHybridization()==Chem.HybridizationType.SP3};h=sum(m.GetAtomWithIdx(i).GetTotalNumHs() for i in al)
    f.num('How many α hydrogens are there?','α-H는 모두 몇 개일까요?',h,'H',['C=O 바로 옆의 sp3 탄소가 α 탄소예요.','거기 붙은 H만 세요. aldehyde의 H는 α-H가 아니에요.',f'모두 {h}개예요.'+(' 그래서 enolate를 만들지 못해요.' if not h else '')],lv=2,m=s)
    if h and len(al)<len([a for a in m.GetAtoms() if a.GetSymbol()=='C']) :
        w=[i for i in al if m.GetAtomWithIdx(i).GetTotalNumHs()];f.tap('Tap one α carbon that carries hydrogen.','H가 붙은 α 탄소를 하나 누르세요.',s,w,{'*':'C=O의 바로 옆 탄소이면서 H가 있어야 해요.'},['C=O를 찾고 한 칸 옆으로 가세요.','그 탄소에 H가 있으면 enolate가 될 수 있어요.'],lv=2)
for s,e,w in(('CC(C)=O','CC(O)=C',''),('O=C1CCCCC1','OC1=CCCCC1',''),('CCC=O','CC=CO',''),('CC(=O)C1=CC=CC=C1','C=C(O)C1=CC=CC=C1',''),('CCC(=O)CC','CC=C(O)CC',''),('CC(C)C=O','CC(C)=CO',''),('O=C1CCCC1','OC1=CCCC1','')):
    f.ch('Which structure is the enol form?','enol 모습은 어느 것일까요?',[('§'+e,),('§'+rxo('[CX3:1]=[OX1:2]>>[C:1][O:2]',s),None,'H가 둘 더 붙은 alcohol이에요. enol은 분자식이 같아요.'),('§'+(rxo('[CX4;!H0:4][CX4;!H0:3][CX3:1]=[OX1:2]>>[C:4]=[C:3][C:1][O:2]',s) or rxo('[CX3:1]=[OX1:2]>>[C:1]([O:2])O',s)),None,'C=C의 자리가 달라요. OH가 달린 탄소가 C=C에 들어가야 해요.'),('§'+s,None,'keto 모습 그대로예요.')],['α 탄소의 H가 O로 옮겨 가요.','π 결합도 한 칸 옮겨 C=C–OH가 돼요. 분자식은 그대로예요.'],lv=3,m=s)
f=F('polyc','축합 고분자',[(42,4),(42,7)])
PC=[('nylon 6,6','NCCCCCCN.OC(=O)CCCCC(=O)O','amide','CCCCCCNC(=O)CCCCC(=O)N'),('PET','OCCO.OC(=O)C1=CC=C(C(=O)O)C=C1','ester',''),('Kevlar','NC1=CC=C(N)C=C1.OC(=O)C1=CC=C(C(=O)O)C=C1','amide',''),('nylon 6','O=C1CCCCCN1','amide',''),('polylactic acid (PLA)','CC(O)C(=O)O','ester',''),('nylon 6,10','NCCCCCCN.OC(=O)CCCCCCCCC(=O)O','amide',''),('PBT','OCCCCO.OC(=O)C1=CC=C(C(=O)O)C=C1','ester','')]
for n,mo,k,_ in PC:
    f.ch(f'Which monomers make {n}?',f'{n}을 만드는 단량체는 무엇일까요?',[('§'+mo,)]+[('§'+q[1],None,f'{q[0]}의 단량체예요.') for q in f.r.sample([q for q in PC if q[0]!=n],3)],[f'{n}의 사슬은 {k} 결합으로 이어져요.','그 결합을 물로 끊으면 단량체로 돌아와요.'],lv=3)
    f.ch(f'What kind of linkage joins the units in {n}?',f'{n}의 단위를 잇는 결합은 무엇일까요?',[(k,)]+[(x,None,f'{x}를 이루는 짝이 없어요.') for x in('amide','ester','ether','C–C only') if x!=k],['COOH와 NH2가 만나면 amide, COOH와 OH가 만나면 ester예요.'],lv=2,m=mo)
f=F('prep','시약이 견디는가: Grignard',[(26,2),(26,5),(37,2),(37,8)])
for s,g in(('OCCCBr','OH'),('CCCBr',None),('BrC1=CC=C(O)C=C1','OH'),('BrC1=CC=CC=C1',None),('NCCCBr','NH2'),('OC(=O)CCBr','COOH'),('COCCCBr',None),('CC(=O)CCBr','C=O'),('C#CCCBr','≡C–H'),('BrC1=CC=C(OC)C=C1',None),('N#CCCBr','C≡N'),('BrC1=CC=C([N+](=O)[O-])C=C1','NO2'),('C=CCCBr',None),('CCOC(=O)CCBr','ester')):
    y=g is None
    f.yn('Can this halide be turned into a Grignard reagent with Mg?','이 halide로 Grignard 시약을 만들 수 있을까요?',[('Yes','네, 만들 수 있어요') if y else ('No','아니요, 스스로 망가져요'),('No','아니요, 스스로 망가져요','산성 H도, 공격받을 C=O도 없어요.') if y else ('Yes','네, 만들 수 있어요',f'{g}가 있어서 생기자마자 반응해 버려요.')],['Grignard의 탄소는 센 염기이자 센 친핵체예요.','O–H, N–H, ≡C–H가 있으면 H⁺를 떼고, C=O, C≡N, NO2가 있으면 공격해요.','여기에는 걸리는 것이 없어요.' if y else f'여기서는 {ii(g)} 걸려요.'+(' 먼저 가려(보호해) 두면 쓸 수 있어요.' if g in('OH','C=O') else '')],lv=3,m=s)
f=F('conjd','conjugated인지 가리기',[(32,0),(32,4),(32,6)])
for s,y in(('C=CC=C',1),('C=CCC=C',0),('C=C=C',0),('C1=CC=CCC1',1),('C1=CCC=CC1',0),('CC=CC=CC',1),('C=CC=O',1),('C=CCCC=C',0),('C=CC1=CC=CC=C1',1),('C=CCC1=CC=CC=C1',0),('CC(C)=CC(C)=O',1),('C=CCC(C)=O',0),('C=C(C)C(=C)C',1),('C1=CCCC1',0),('C=CC#N',1),('C=CC#C',1),('CC=CCC=C',0),('C=CC(=O)OC',1),('C=C1C=CCCC1',1),('C=C1CCCCC1=C',1),('C=C1CCC(=C)CC1',0),('O=C1C=CCCC1',1),('O=C1CC=CCC1',0),('C=CC=CC=O',1),('C1=CC=CC1',1),('CC(=O)CC(C)=O',0),('C=COC=C',0) if 0 else ('C=CCO',0),('C=CC=CCC=C',1)):
    f.yn('Are the π bonds in this molecule conjugated?','이 분자의 π 결합들은 한 칸 건너 나란히 이어져(conjugated) 있을까요?',[('Yes','네, 이어져 있어요') if y else ('No','아니요, 끊겨 있어요'),('No','아니요, 끊겨 있어요','π 결합 사이에 단일결합이 딱 하나예요.') if y else ('Yes','네, 이어져 있어요','사이에 sp3 탄소가 끼어 있거나 두 π가 서로 직각이에요.' if s!='C1=CCCC1' else 'π 결합이 하나뿐이에요.')],['이중결합 – 단일결합 – 이중결합이 번갈아 있어야 해요.','그러면 p orbital이 나란히 겹쳐 전자가 퍼져요.' if y else '여기서는 p orbital이 이어지지 않아요.'],lv=2,m=s)
for s,y,w in(('C=CC=C',1,'가운데 단일결합이 돌아 s-cis가 될 수 있어요.'),('C1=CCC=C1',1,'고리 덕분에 늘 s-cis예요.'),('C1=CC2CCCCC2=C1' if 0 else 'C1CC(=C)C(=C)CC1' if 0 else 'C=C1CCCCC1=C',1,'고리가 s-cis로 잡아 줘요.'),('C1=CC2=CCCCC2CC1',0,'고리가 s-trans로 묶어 두 끝이 멀어요.'),('CC(C)=CC=C(C)C',0,'s-cis가 되면 끝의 CH3끼리 부딪혀 아주 느려요.'),('C1=CCCC=C1',1,'고리 덕분에 늘 s-cis예요.')):
    f.yn('Is this diene reactive in a Diels–Alder reaction?','이 diene은 Diels–Alder 반응을 잘할까요?',[('Yes','네, 잘해요') if y else ('No','아니요, 거의 못 해요'),('No','아니요, 거의 못 해요',w) if y else ('Yes','네, 잘해요',w)],['diene의 두 끝이 같은 쪽을 보는 s-cis가 되어야 해요.',w],lv=4,m=s)
for a,b in(('C=CC=O','C=C'),('C=CC#N','C=CC'),('N#CC=CC#N','C=CC#N'),('O=C1C=CC(=O)O1','C=CC(=O)OC'),('COC(=O)C#CC(=O)OC','CC#CC'),('C=C[N+](=O)[O-]','C=COC')):
    f.yn('Which is the better dienophile?','더 좋은 dienophile은 어느 것일까요?',[('§'+a,),('§'+b,None,'전자를 빼는 가지가 없거나 적어요.')],['dienophile은 전자가 모자랄수록 빨라요.','C=O, C≡N, NO2 같은 기가 C=C의 전자를 빼 줘요.'],lv=3)
f=F('acetH','끝 H 떼기',[(24,0),(24,1),(23,1) if 0 else (24,3)])
for b,p in(('NaNH2',38),('NaOH',15.7),('n-BuLi',50),('NaH',35),('NaOCH3',15.5),('LDA',36),('NaHCO3',6.4),('CH3MgBr',50),('NH3',9.2)):
    y=p>25
    f.yn(f'Can {b} deprotonate a terminal alkyne (pKa 25) completely?',f'{b}로 끝 alkyne의 H(pKa 25)를 다 뗄 수 있을까요?',[('Yes','네, 뗄 수 있어요') if y else ('No','아니요, 거의 못 떼요'),('No','아니요, 거의 못 떼요',f'짝산의 pKa가 {p}이라 25보다 커요.') if y else ('Yes','네, 뗄 수 있어요',f'짝산의 pKa가 {p}이라 25보다 작아요.')],[f'{b}의 짝산은 pKa가 {p}이에요.','25보다 '+('크니 평형이 acetylide 쪽으로 가요.' if y else '작으니 평형이 alkyne 쪽에 머물러요.')],lv=3)
for s,y in(('CCC#C',1),('CC#CC',0),('C#CC1=CC=CC=C1',1),('CCC=C',0),('C#CCCC',1),('CCCC#CC',0),('CCCC',0),('C#C',1)):
    f.yn('Does this hydrocarbon react with NaNH2 to give an anion?','이 탄화수소는 NaNH2를 만나 음이온이 될까요?',[('Yes','네') if y else ('No','아니요'),('No','아니요','끝에 sp C–H가 있어요.') if y else ('Yes','네','삼중결합 끝의 H가 없어요.')],['NH2⁻는 pKa 25쯤인 끝 alkyne의 H를 떼요.','alkene(44)과 alkane(50)의 H는 못 떼요.'],lv=2,m=s)
