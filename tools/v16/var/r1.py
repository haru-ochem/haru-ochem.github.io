from vlib import *
def add(S,A,B,sy=False):
    """이중결합에 붙이기. 더 치환된 탄소에 A, 덜 치환된 탄소에 B. 빈 글자는 H"""
    a=f'({A})' if A else '';b=f'({B})' if B else ''
    for x,y in((0,1),(0,2),(1,2),*(((0,0),(1,1),(2,2)) if sy else ())):
        r=rx(f'[CX3;H{x}:1]=[CX3;H{y}:2]>>[C:1]{a}[C:2]{b}',S)
        if r:return can(r[0],False)
    return None
def tri(S,A,B):
    return None
def step(*L):
    def f(S):
        for x in L:S=x(S) if callable(x) else rxo(x,S);
        return S
    return f
FILL=[('1) O3; 2) Zn, H3O+','C=C를 잘라 C=O로 바꾸는 시약이에요.','ozone'),('1) BH3, THF; 2) H2O2, NaOH','C=C나 C≡C에 OH를 붙이는 시약이에요.','hydb hbalk'),('1) CH3MgBr, ether; 2) H3O+','C=O의 탄소에 CH3를 붙이는 시약이에요.','grig1 esgr nigr'),('1) NaNH2, NH3 (l); 2) CH3I','끝 alkyne에 CH3를 붙이는 시약이에요.','acetme'),('CH3COCl, AlCl3','benzene 고리에 acyl을 붙이는 시약이에요.','fca0'),('1) NaOEt, EtOH; 2) H3O+','ester 둘을 잇는 Claisen 조건이에요.','claisen sap'),('1) NaCN, DMSO; 2) H3O+, heat','halide를 탄소가 하나 많은 산으로 바꾸는 시약이에요.','acgr')]
RNA={}
class Rn:  # 반응 하나로 네 가지 물음
    def __new__(c,*a,**k):RNA[a[0]]=(a,k);return object.__new__(c)
    def __init__(s,id,ko,tc,rgt,fn,subs,wrong,alt,sol,lv=3,h='',f='pbsd',dt=True,small=None):
        if isinstance(fn,str):fn=(lambda z:lambda S:rx1(z,S))(fn)
        F_=F(id,ko,tc);s.F=F_;s.fn=fn;P={}
        subs=list(dict.fromkeys(subs));ks={can(x) for x in subs}
        for S in subs:
            x=fn(S);assert x,(id,S);P[S]=x
        for S in EX.get(id,[]):
            if can(S) in ks:continue
            try:x=fn(S)
            except (AssertionError,IndexError,TypeError):x=None
            if x:P[S]=x;subs.append(S);ks.add(can(S))
            else:print('뺌',id,S)
        for S in subs:
            p=P[S];L=sol(S,p) if callable(sol) else sol
            W=[]
            for w,why in wrong:
                try:x=w(S) if callable(w) else rxo(w,S) if '>>' in w else w
                except (IndexError,AssertionError,TypeError):x=None
                if x and can(x)!=can(p) and can(x) not in[can(z) for z,_ in W]:W.append((x,why))
            if 'p' in f and len(W)>=2:F_.ch('What is the major organic product?','주생성물은 무엇일까요?',[('§'+p,)]+[('§'+x,None,y) for x,y in F_.r.sample(W,min(3,len(W)))],L,lv=min(lv,4),h=h,rxn=[S,rgt])
            if 'b' in f:
              al=F_.r.sample(alt,min(3,len(alt)))
              if len(rgt)>=1.2*max(len(a) for a,_ in al):
                fl=[z for z in FILL if id not in z[2] and z[0]!=rgt and z[0] not in[a for a,_ in al]];z=F_.r.choice([q for q in fl if len(q[0])>=.75*len(rgt)] or [max(fl,key=lambda q:len(q[0]))]);al=al[:2]+[(z[0],z[1])]
              F_.ch('Which reagents carry out this conversion?','이 변환에 알맞은 시약은 무엇일까요?',[(rgt,)]+[(a,None,y) for a,y in al],L,lv=min(lv,4),h='없어진 결합과 새로 생긴 결합부터 찾으세요.',rxn=[S,'?',p])
            if 's' in f:
                D=[d for d in subs if P[d]!=p];D.sort(key=lambda d:(abs(nC(d)-nC(S)),F_.r.random()))
                F_.ch('Which starting material gives this product?','이 생성물을 주는 출발 물질은 무엇일까요?',[('§'+S,)]+[('§'+d,None,f'탄소가 {nC(d)}개라 생성물의 탄소 수와 맞지 않아요.' if nC(d)!=nC(S) else '탄소 수는 같지만 반응하면 다른 이성질체가 돼요.') for d in D[:3]],['반응을 거꾸로 걸어 보세요.']+L[:3],lv=5,h='생성물에서 새로 생긴 결합을 지워 보세요.',rxn=['?',rgt,p])
            if 'd' in f and dt and '@' not in p and '/' not in p and M(p).GetNumAtoms()<=13:
                F_.draw('Draw the major organic product.','주생성물을 그려 보세요.',S,p,rgt,W[:3],L,lv=4,h=h or '바뀌는 자리만 고치면 돼요.')
C6='탄소 뼈대는 그대로예요.'
# ───── 14 SN1·SN2 ─────
RX1=['CCCBr','CCCCBr','CC(C)CBr','CCBr','BrCC1=CC=CC=C1','CCCCCBr','BrCC=C','CC(C)CCBr','BrCC1CCCCC1','CCCI']
def sn2(X):return f'[CX4;H2,H3:1][Br,I,Cl]>>[C:1]{X}'
def e2of(S):return rxo('[C;H1,H2,H3:2][C:1][Br,I,Cl]>>[C:2]=[C:1]',S)
Rn('sn2cn','SN2: 시안화 이온',[(14,8),(28,1)],'NaCN, DMSO',step(sn2('C#N')),RX1,[(sn2('[N+]#[C-]'),'CN⁻은 N이 아니라 C 쪽으로 붙어요.'),(sn2('O'),'DMSO에는 OH⁻가 없어요. 붙는 것은 CN이에요.'),(e2of,'CN⁻은 약한 염기이고 1차 탄소라 제거가 거의 없어요.'),(sn2(''),'Br이 H로 바뀐 그림이에요. 새로 붙은 CN이 없어요.')],
 [('NaOH, H2O','OH가 붙어 alcohol이 돼요. 탄소가 늘지 않아요.'),('t-BuOK, t-BuOH','큰 염기라 H를 떼어 alkene을 만들어요.'),('Mg, ether','유기금속 시약 RMgBr이 돼요.'),('HCN, H2O','HCN은 약산이라 CN⁻이 아주 적어요.')],
 lambda S,P:['halide가 붙은 탄소가 '+('CH2라 뒤에서 들어갈 길이 열려 있어요.'),'CN⁻은 좋은 친핵체이고 약한 염기라 SN2를 해요.',f'halide가 떠나고 CN이 붙어 탄소가 {nC(S)}개에서 {nC(P)}개가 돼요.'],h='CN⁻이 어디를 치는지 찾으세요.')
Rn('sn2oh','SN2: 산소 친핵체',[(14,6),(31,2)],'CH3ONa, CH3OH',sn2('OC'),RX1[:8],[(sn2('O'),'붙는 것은 OH가 아니라 OCH3예요.'),(sn2('CO'),'C가 아니라 O가 탄소를 쳐요.'),(e2of,'작은 염기와 1차 탄소라 치환이 주로 일어나요.')],
 [('t-BuOK, t-BuOH','큰 염기라 치환 대신 제거를 해요.'),('NaOH, H2O','OH가 붙어 alcohol이 돼요.'),('H2SO4, heat','R–X에 산을 넣고 가열해도 ether가 되지 않아요.'),('NaCN, DMSO','CN이 붙어 탄소가 하나 늘어요.')],
 ['CH3O⁻는 작고 센 친핵체예요.','halide가 붙은 탄소가 1차라 뒤에서 한 번에 밀어내요.','C–O 결합이 새로 생겨 ether가 돼요. 이것이 Williamson 합성이에요.'])
Rn('sn2n3','SN2: azide',[(14,8),(46,7)],'NaN3, DMF',sn2('N=[N+]=[N-]'),RX1[:9],[(sn2('N'),'NH2가 되려면 환원이 한 번 더 필요해요.'),(sn2('C#N'),'N3를 넣었는데 CN이 붙은 그림이에요.'),(e2of,'N3⁻는 약한 염기라 1차 탄소에서 제거를 하지 않아요.')],
 [('NH3 (excess)','NH2가 붙어요. N 원자가 하나뿐이에요.'),('NaCN, DMF','CN이 붙어요.'),('NaNO2, HCl','amine을 diazonium으로 바꾸는 시약이에요.'),('NaOH, H2O','OH가 붙어요.')],
 ['N3⁻는 작고 좋은 친핵체이고 약한 염기예요.','halide가 붙은 탄소를 뒤에서 쳐서 halide를 밀어내요.','N 셋이 한 줄로 붙은 azide가 돼요.'])
Rn('sn2s','SN2: 황 친핵체',[(14,8),(37,5)],'NaSCH3, CH3OH',sn2('SC'),RX1[:8],[(sn2('S'),'S에 붙은 CH3가 빠졌어요.'),(sn2('OC'),'S 대신 O가 붙은 그림이에요.'),(e2of,'S⁻는 친핵성은 세고 염기성은 약해서 제거를 거의 하지 않아요.')],
 [('CH3ONa, CH3OH','O가 붙어 ether가 돼요.'),('H2S, H2SO4','산 용액의 H2S는 여기서 친핵체로 약해요.'),('t-BuOK','제거가 일어나요.')],
 ['S⁻는 크고 전자가 무른 아주 좋은 친핵체예요.','1차 탄소를 뒤에서 쳐서 halide를 밀어내요.','C–S 결합이 생겨 sulfide(R–S–R)가 돼요.'])
TB=['CC(C)(C)Br','CCC(C)(C)Br','CC1(Br)CCCC1','CC1(Br)CCCCC1','CCC(Br)(CC)CC','CC(C)(Cl)C1=CC=CC=C1','CCCC(C)(C)Cl']
sn1=lambda X:f'[CX4;H0:1]([#6:2])([#6:3])([#6:4])[Br,Cl]>>[C:1]{X}([#6:2])([#6:3])[#6:4]'
Rn('sn1','SN1: 용매가 친핵체',[(14,3),(14,9)],'CH3OH, 25 °C',sn1('(OC)'),TB,[(sn1('(O)'),'용매가 CH3OH라 붙는 것은 OCH3예요.'),(sn1('(CO)'),'탄소가 아니라 O가 양이온에 붙어요.'),(sn1(''),'붙은 것이 없이 halide가 H로 바뀐 그림이에요.')],
 [('CH3ONa, CH3OH, heat','센 염기라 3차에서는 E2로 alkene이 돼요.'),('H2O, acetone','물이 붙어 alcohol이 돼요.'),('NaCN, DMSO','3차 탄소는 뒤에서 들어갈 수 없고, 양이온에는 용매가 붙어요.')],
 ['halide가 붙은 탄소가 3차라 뒤가 막혀 있어요.','halide가 먼저 떠나 3차 carbocation이 생겨요. 이 걸음이 느려요.','용매 CH3OH의 O가 붙고 H⁺를 잃어 ether가 돼요.'],h='용매가 친핵체 노릇을 해요.')
# ───── 15 E2 ─────
def elim(S,big):
    m=M(S);b=[(x.GetIdx()) for x in m.GetAtoms() if x.GetSymbol() in('Br','Cl','I')][0];c=m.GetAtomWithIdx(b).GetNeighbors()[0].GetIdx();O=[]
    for n in m.GetAtomWithIdx(c).GetNeighbors():
        if n.GetSymbol()=='C' and n.GetTotalNumHs()>0 and not n.GetIsAromatic():
            w=Chem.RWMol(m);w.GetBondBetweenAtoms(c,n.GetIdx()).SetBondType(Chem.BondType.DOUBLE);w.RemoveAtom(b)
            q=w.GetMol();Chem.SanitizeMol(q);s=can(Chem.MolToSmiles(q),False)
            q=M(s);d=q.GetSubstructMatches(Chem.MolFromSmarts('[CX3]=[CX3]'));k=max(sum(1 for i in x for y in q.GetAtomWithIdx(i).GetNeighbors() if y.GetSymbol()=='C')-2 for x in d);O.append((k,s))
    O=sorted(set(O));return (O[0] if big else O[-1])[1],[o[1] for o in O]
EH=['CCC(C)Br','CCC(C)(C)Br','CC1(Br)CCCCC1','CCCC(C)Br','CC(C)C(C)Br','CC1CCCCC1Br','CCC(C)(Br)CC','CC1(Br)CCCC1']
Rn('e2z','E2: 작은 염기, Zaitsev',[(15,5),(27,5)],'NaOEt, EtOH, heat',lambda S:elim(S,0)[0],EH,[(lambda S:elim(S,1)[0],'작은 염기는 더 치환된 alkene을 만들어요. 이것은 덜 치환된 쪽이에요.'),('[CX4:1][Br,Cl]>>[C:1]OCC','2차나 3차에서 센 염기를 가열하면 제거가 이겨요.'),('[CX4:1][Br,Cl]>>[C:1]O','OH는 이 시약에 없어요.')],
 [('t-BuOK, t-BuOH, heat','큰 염기라 덜 치환된 alkene이 주로 생겨요.'),('EtOH, 25 °C','약한 염기라 치환과 제거가 섞여요.'),('NaCN, DMSO','CN⁻은 염기가 약해 H를 잘 떼지 못해요.'),('H2, Pd/C','수소를 붙이는 시약이에요.')],
 ['EtO⁻는 세고 작은 염기예요. 가열까지 하니 E2가 일어나요.','halide 옆 탄소(β)마다 H가 있는지 봐요.','C=C에 탄소 가지가 더 많이 붙는 쪽 H가 빠져요. Zaitsev 규칙이에요.'],h='β-H가 있는 자리마다 alkene을 그려 견주세요.')
Rn('e2h','E2: 큰 염기, Hofmann',[(15,7),(27,5)],'t-BuOK, t-BuOH, heat',lambda S:elim(S,1)[0],EH,[(lambda S:elim(S,0)[0],'가지가 더 많은 alkene이에요. 큰 염기는 그 안쪽 H에 닿기 어려워요.'),('[CX4:1][Br,Cl]>>[C:1]OC(C)(C)C','t-BuO⁻는 너무 커서 탄소를 치지 못해요.'),('[CX4:1][Br,Cl]>>[C:1]O','OH는 이 시약에 없어요.')],
 [('NaOEt, EtOH, heat','작은 염기라 더 치환된 alkene이 주로 생겨요.'),('CH3OH, 25 °C','약한 친핵체라 치환이 섞여요.'),('NaI, acetone','I⁻는 염기가 약해 제거를 하지 않아요.')],
 ['t-BuO⁻는 세지만 아주 큰 염기예요.','안쪽 H는 둘레가 막혀 닿기 어려워요.','바깥쪽 H를 떼어 가지가 적은 alkene이 주로 생겨요.'],h='염기의 크기를 보세요.')
def dehy(S):return elim(rx1('[CX4:1][OX2H]>>[C:1]Br',S),0)[0]
AH=['CCC(C)(C)O','CC1(O)CCCCC1','CCC(C)O','OC1CCCCC1','CC1(O)CCCC1','CCC(O)(CC)CC','CCC(O)CC']
Rn('dehyd','alcohol에서 물 빼기',[(15,9),(31,4)],'H2SO4, heat',dehy,AH,[(lambda S:(lambda r:r[1][0] if len(r[1])>1 else None)(elim(rx1('[CX4:1][OX2H]>>[C:1]Br',S),1)),'덜 치환된 alkene이에요. E1에서는 더 안정한 쪽이 많아요.'),('[CX4:1][OX2H]>>[C:1]','OH만 사라진 그림이에요. 물이 빠지면 C=C가 남아요.'),('[CX4:1][OX2H]>>[C:1]OS(=O)(=O)O','황산은 여기서 촉매예요. 붙어 남지 않아요.'),('[CX4;H1:1][OX2H]>>[C:1]=O','산화가 일어난 그림이에요. H2SO4는 여기서 산으로 일해요.')],
 [('NaOH, heat','OH⁻는 나쁜 이탈기라 염기로는 물이 빠지지 않아요.'),('H2, Pd/C','C=C에 수소를 붙이는 시약이에요.'),('PBr3','OH가 Br로 바뀌어요.'),('Na','O–H가 끊겨 alkoxide가 돼요.')],
 ['산이 OH에 H⁺를 달아 좋은 이탈기 H2O로 바꿔요.','H2O가 떠나고 carbocation이 생겨요.','옆 탄소의 H⁺가 빠져 더 치환된 alkene이 돼요.'],h='OH는 산을 만나야 떠날 수 있어요.')
# ───── 16·21·22 alkene ─────
AL=['C=CCCC','CC(C)=C','CC1=CCCCC1','CC=C(C)C','C=C1CCCCC1','CC1=CCCC1','CCC(C)=C','C=CCC','C=CC1=CC=CC=C1']
hc=lambda S:'C=C의 두 탄소에 붙은 H를 세요. '+(lambda t:f'한쪽은 {t[0]}개, 다른 쪽은 {t[1]}개예요.')(sorted(M(S).GetAtomWithIdx(i).GetTotalNumHs() for i in M(S).GetSubstructMatch(Chem.MolFromSmarts('[CX3]=[CX3]'))))
Rn('hbr','HBr 첨가: Markovnikov',[(16,6),(16,3)],'HBr',lambda S:add(S,'Br',''),AL,[(lambda S:add(S,'','Br'),'Br이 H 많은 탄소에 붙은 그림이에요. 이온 반응에서는 반대예요.'),(lambda S:add(S,'Br','Br'),'HBr은 Br을 하나만 줘요.'),(lambda S:add(S,'O',''),'OH는 물이 있어야 붙어요.'),(lambda S:add(S,'',''),'H만 두 개 붙은 그림이에요.')],
 [('HBr, ROOR','과산화물이 있으면 radical 반응이 되어 Br이 반대쪽에 붙어요.'),('Br2, CH2Cl2','Br이 두 개 붙어요.'),('NaBr, H2O','H⁺를 줄 산이 없어요.'),('NBS, light','allyl 자리의 H가 Br로 바뀌어요.')],
 lambda S,P:[hc(S),'H⁺가 H 많은 탄소에 붙어 더 치환된 carbocation이 생겨요.','Br⁻가 + 탄소에 붙어요. 그래서 Br은 더 치환된 탄소에 있어요.'],h='H가 먼저, H가 많은 쪽에 붙어요.')
Rn('hbrr','HBr과 과산화물',[(16,7),(25,3)],'HBr, ROOR',lambda S:add(S,'','Br'),AL,[(lambda S:add(S,'Br',''),'과산화물이 없을 때의 생성물이에요.'),(lambda S:add(S,'Br','Br'),'HBr은 Br을 하나만 줘요.'),(lambda S:add(S,'','O'),'OH를 줄 시약이 없어요.')],
 [('HBr','이온 반응이라 Br이 더 치환된 탄소에 붙어요.'),('Br2, CH2Cl2','Br이 두 개 붙어요.'),('1) BH3, THF; 2) H2O2, NaOH','OH가 붙어요.'),('NaBr, H2O','반응하지 않아요.')],
 lambda S,P:[hc(S),'과산화물이 Br radical을 만들고, 이 Br이 먼저 붙어요.','Br은 덜 치환된 탄소에 붙어요. 그래야 더 안정한 탄소 radical이 남아요.','그 radical이 H를 받아 끝나요. 이온 반응과 자리가 반대예요.'],lv=4,h='먼저 붙는 것이 H⁺인지 Br radical인지 보세요.')
Rn('hyd','산과 물: 수화',[(21,0),(21,5)],'H2O, H2SO4',lambda S:add(S,'O',''),['CC(C)=C','CC1=CCCCC1','CC=C(C)C','C=C1CCCCC1','CC1=CCCC1','CCC(C)=C','C=CC1=CC=CC=C1'],[(lambda S:add(S,'','O'),'OH가 덜 치환된 탄소에 있어요. 그것은 hydroboration의 결과예요.'),(lambda S:add(S,'O','O'),'OH는 하나만 붙어요. 둘은 OsO4가 붙여요.'),(lambda S:add(S,'',''),'H만 두 개 붙은 그림이에요.')],
 [('1) BH3, THF; 2) H2O2, NaOH','OH가 덜 치환된 탄소에 붙어요.'),('NaOH, H2O','C=C는 염기에 반응하지 않아요.'),('1) OsO4; 2) NaHSO3','OH가 두 개 붙어요.'),('H2, Pd/C','H만 두 개 붙어요.')],
 lambda S,P:[hc(S),'산의 H⁺가 H 많은 탄소에 붙어 더 안정한 carbocation이 생겨요.','물의 O가 + 탄소에 붙고 H⁺를 잃어 OH가 남아요.'])
Rn('oxym','oxymercuration: 자리옮김 없이',[(21,2),(21,5)],'1) Hg(OAc)2, H2O; 2) NaBH4',lambda S:add(S,'O',''),['CC(C)(C)C=C','CC(C)C=C','C=CCCC','CC(C)=C','C=CC1CCCCC1','CC1=CCCCC1','CCC(C)=C','C=CC1CCCC1'],[(lambda S:add(S,'','O'),'OH가 덜 치환된 탄소에 있어요.'),(lambda S:rxo('[C:1]([CH3:4])([C:5])([C:6])[CX3;H1:2]=[CX3;H2:3]>>[C:1](O)([C:5])([C:6])[C:2]([C:4])[C:3]',S) or rxo('[CX4;H1:1]([C:5])([C:6])[CX3;H1:2]=[CX3;H2:3]>>[C:1](O)([C:5])([C:6])[C:2][C:3]',S),'carbocation이 자리를 옮긴 그림이에요. 이 반응에는 carbocation이 없어요.'),(lambda S:add(S,'O','O'),'OH는 하나만 붙어요.'),(lambda S:add(S,'O','[Hg]OC(C)=O'),'둘째 단계의 NaBH4가 Hg를 H로 바꿔요.')],
 [('H2O, H2SO4','carbocation이 생겨 자리옮김이 섞여요.'),('1) BH3, THF; 2) H2O2, NaOH','OH가 덜 치환된 탄소에 붙어요.'),('1) OsO4; 2) NaHSO3','OH가 두 개 붙어요.'),('NaBH4, CH3OH','C=C는 NaBH4와 반응하지 않아요.')],
 ['Hg가 두 탄소에 걸친 삼각 고리를 만들어요. carbocation이 없으니 자리옮김도 없어요.','물이 더 치환된 탄소를 쳐서 OH가 거기 붙어요.','NaBH4가 Hg를 H로 바꿔요.'],lv=4)
Rn('hydb','hydroboration: 거꾸로 붙이기',[(21,3),(21,5)],'1) BH3, THF; 2) H2O2, NaOH',lambda S:add(S,'','O'),['CC(C)=C','C=CCCC','C=C1CCCCC1','CCC(C)=C','C=CC(C)(C)C','CC=C(C)C','C=CC1CCCCC1','C=CC1=CC=CC=C1'],[(lambda S:add(S,'O',''),'OH가 더 치환된 탄소에 있어요. 산이나 Hg를 쓸 때의 결과예요.'),(lambda S:add(S,'O','O'),'OH는 하나만 붙어요.'),(lambda S:add(S,'','B'),'둘째 단계에서 B가 OH로 바뀌어요.'),(lambda S:add(S,'',''),'H만 두 개 붙은 그림이에요.')],
 [('H2O, H2SO4','OH가 더 치환된 탄소에 붙어요.'),('1) Hg(OAc)2, H2O; 2) NaBH4','OH가 더 치환된 탄소에 붙어요.'),('1) O3; 2) Zn, H3O+','C=C가 잘려요.'),('mCPBA','삼각 고리 epoxide가 생겨요.')],
 lambda S,P:[hc(S),'B와 H가 같은 면에서 한꺼번에 붙어요. 큰 B는 덜 붐비는 탄소로 가요.','H2O2가 B를 그 자리 그대로 OH로 바꿔요.','결과는 OH가 덜 치환된 탄소에 있는 alcohol이에요.'])
Rn('alkoxy','alcohol을 붙이기',[(21,7)],'CH3OH, H2SO4',lambda S:add(S,'OC',''),['CC(C)=C','CC1=CCCCC1','CC=C(C)C','C=C1CCCCC1','CC1=CCCC1','C=CC1=CC=CC=C1','CCC(C)=C'],[(lambda S:add(S,'','OC'),'OCH3가 덜 치환된 탄소에 있어요.'),(lambda S:add(S,'O',''),'물이 아니라 CH3OH를 썼으니 OCH3가 붙어요.'),(lambda S:add(S,'CO',''),'C가 아니라 O가 붙어요.')],
 [('H2O, H2SO4','OH가 붙어요.'),('CH3ONa, CH3OH','C=C는 염기와 반응하지 않아요.'),('CH3I, K2CO3','alkene에는 떼어 낼 산성 H가 없어요.')],
 ['산이 H 많은 탄소에 H⁺를 주어 carbocation을 만들어요.','용매 CH3OH의 O가 + 탄소에 붙어요.','남는 H⁺가 빠져 ether가 돼요.'])
Rn('halohy','Br2와 물: halohydrin',[(21,7),(16,7)],'Br2, H2O',lambda S:add(S,'O','Br'),['C=CCCC','CC(C)=C','CC1=CCCCC1','C=C1CCCCC1','C=CC1=CC=CC=C1','CCC(C)=C','CC=C(C)C'],[(lambda S:add(S,'Br','O'),'OH와 Br의 자리가 바뀌었어요.'),(lambda S:add(S,'Br','Br'),'물이 아주 많아 Br⁻ 대신 물이 들어가요.'),(lambda S:add(S,'O',''),'Br이 빠졌어요.')],
 [('Br2, CH2Cl2','물이 없어 Br이 두 개 붙어요.'),('HBr, H2O','H와 Br만 붙어요.'),('NBS, light','allyl 자리에 Br이 들어가요.'),('H2O, H2SO4','H와 OH만 붙어요.')],
 ['Br이 두 탄소에 걸친 삼각 고리(bromonium)를 만들어요.','물이 더 치환된 탄소를 뒤에서 쳐요. + 전하가 거기 더 많이 실려요.','OH는 더 치환된 탄소, Br은 덜 치환된 탄소에 있어요.'],lv=4)
Rn('br2','Br2 첨가',[(16,7),(22,6)],'Br2, CH2Cl2',lambda S:add(S,'Br','Br',True),['C=CCCC','CC(C)=C','CC=C(C)C','C=C1CCCCC1','C=CC1=CC=CC=C1','CC(C)=C(C)C','CC(C)C=C'],[(lambda S:add(S,'Br','',True),'Br이 하나만 붙었어요. Br2는 둘 다 붙여요.'),(lambda S:add(S,'O','Br',True),'물이 없으니 OH가 붙지 않아요.'),(lambda S:add(S,'','',True),'Br이 아니라 H가 붙은 그림이에요.')],
 [('HBr','Br이 하나만 붙어요.'),('Br2, H2O','물이 끼어들어 OH와 Br이 붙어요.'),('NBS, light','allyl 자리에 Br이 하나 들어가고 C=C는 남아요.'),('NaBr, H2O','반응하지 않아요.')],
 ['C=C의 전자가 Br2를 쳐서 bromonium 고리를 만들어요.','남은 Br⁻가 뒤쪽에서 고리를 열어요.','두 탄소에 Br이 하나씩 붙어요. 두 Br은 반대 면에서 들어와요.'])
Rn('h2','수소 붙이기',[(22,6),(20,3)],'H2, Pd/C',lambda S:add(S,'','',True),['C=CCCC','CC(C)=C','CC1=CCCCC1','C=C1CCCCC1','CC=C(C)C','C=CCC(C)=O','C=CCC1=CC=CC=C1','C=CCCC(=O)OC'],[(lambda S:add(S,'O','',True),'물이 없으니 OH가 붙지 않아요.'),(lambda S:rxo('[C:1][C:2](=O)[#6,O:3]>>[C:1][C:2](O)[*:3]',add(S,'','',True)),'이 조건에서 ketone과 ester의 C=O는 그대로 남아요.'),(lambda S:S,'H2가 붙지 않은 출발 물질이에요.'),(lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]#[C:2]',S),'결합이 하나 더 생긴 그림이에요. 수소가 붙으면 줄어요.')],
 [('NaBH4, CH3OH','C=C에는 반응하지 않아요.'),('H2O, H2SO4','OH가 붙어요.'),('HBr','Br이 붙어요.'),('1) O3; 2) Zn, H3O+','C=C가 잘려요.')],
 ['Pd 표면에 H2와 alkene이 함께 앉아요.','H 두 개가 같은 면에서 C=C에 붙어요.','C=C만 단일결합이 되고 benzene 고리나 C=O는 남아요.'],lv=2)
Rn('epox','mCPBA: epoxide',[(22,7),(22,3)],'mCPBA, CH2Cl2',lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]O1',S),['C=CCCC','CC(C)=C','CC1=CCCCC1','C=C1CCCCC1','C1=CCCCC1','CC(C)=C(C)C','C=CC1=CC=CC=C1','C1=CCCC1'],[(lambda S:add(S,'O','O',True),'OH 둘은 OsO4가 만들어요.'),(lambda S:add(S,'O','',True),'O는 두 탄소에 함께 걸쳐요.'),(lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]C1',S),'O 대신 CH2가 붙은 삼각 고리예요. 그것은 Simmons–Smith 반응이에요.')],
 [('1) OsO4; 2) NaHSO3','OH가 두 개 붙어요.'),('CH2I2, Zn(Cu)','CH2가 붙어 cyclopropane이 돼요.'),('1) O3; 2) Zn, H3O+','C=C가 잘려요.'),('H2O, H2SO4','OH가 하나 붙어요.')],
 ['mCPBA는 O 하나를 넘겨주는 시약이에요.','O가 두 탄소에 한꺼번에 붙어요.','C, C, O가 이룬 삼각 고리 epoxide가 생겨요.'])
Rn('diol','OsO4: 같은 면 diol',[(22,3),(22,6)],'1) OsO4; 2) NaHSO3, H2O',lambda S:add(S,'O','O',True),['C=CCCC','CC(C)=C','C=C1CCCCC1','CC(C)=C(C)C','C=CC1=CC=CC=C1','CC(C)C=C'],[(lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]O1',S),'O가 하나뿐이에요. epoxide는 mCPBA가 만들어요.'),(lambda S:add(S,'O','',True),'OH가 하나 모자라요.'),(lambda S:add(S,'','O',True),'OH가 하나 모자라요. 자리도 hydroboration의 결과예요.')],
 [('mCPBA','epoxide가 생겨요.'),('H2O, H2SO4','OH가 하나만 붙어요.'),('1) O3; 2) Zn, H3O+','C=C가 끊어져 C=O가 돼요.'),('1) BH3, THF; 2) H2O2, NaOH','OH가 하나만 붙어요.')],
 ['OsO4의 O 둘이 C=C의 같은 면에 한꺼번에 붙어요.','NaHSO3가 Os를 떼어 내면 O마다 H가 붙어요.','이웃한 두 탄소에 OH가 하나씩 있는 diol이 돼요.'])
Rn('simm','Simmons–Smith: 삼각 고리',[(22,9)],'CH2I2, Zn(Cu), ether',lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]C1',S),['C1=CCCCC1','CC1=CCCCC1','C=C1CCCCC1','C=CCCC','CC(C)=C(C)C','C1=CCCC1','C=CC1=CC=CC=C1','CC(C)=C'],[(lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]O1',S),'O가 든 고리예요. mCPBA를 써야 생겨요.'),(lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]C1(Cl)Cl',S),'CCl2가 붙은 그림이에요. CHCl3와 KOH를 써야 해요.'),(lambda S:add(S,'C','',True),'CH3 하나가 아니라 CH2가 두 탄소에 걸쳐요.'),(lambda S:add(S,'I','CI',True),'I는 Zn과 함께 떨어져 나가요.')],
 [('CHCl3, KOH','CCl2가 붙어 Cl 둘이 달린 고리가 돼요.'),('mCPBA','O가 붙어 epoxide가 돼요.'),('CH3I, Zn','CH2를 줄 수 없어요.'),('H2, Pd/C','H만 두 개 붙어요.')],
 ['Zn이 CH2I2에서 I를 떼어 CH2를 건네줄 시약을 만들어요.','CH2가 C=C의 두 탄소에 한꺼번에 붙어요.','C=C 자리에 삼각 고리(cyclopropane)가 생겨요.'])
def ozo(S,ox=False):
    m=M(S);r=rx('[CX3:1]=[CX3;!$(C=O):2]>>[C:1]=O.O=[C:2]',S) if not m.GetRingInfo().NumRings() or hasc(S,'[CX3]=[CX3;!R]') else rx('[CX3;R:1]=[CX3;R:2]>>([C:1]=O.O=[C:2])',S)
    x=r[0]
    if ox:
        
        for _ in '12':x='.'.join(rxo('[CX3;H1:1]([#6:2])=O>>[C:1](O)([#6:2])=O',p) or p for p in x.split('.'))
        x='.'.join('O=C=O' if p in('C=O',) else p for p in x.split('.'))
    return can(x)
OZ=['CC(C)=CC','CC1=CCCCC1','C1=CCCCC1','CCC=C(C)C','C1=CCCC1','CC1=CCCC1','CC(C)=C1CCCCC1','CC=CC1=CC=CC=C1','CCC(C)=CC']
Rn('ozone','ozonolysis: 이중결합 자르기',[(22,8),(22,4)],'1) O3; 2) Zn, H3O+',ozo,OZ,[(lambda S:ozo(S,True),'aldehyde가 carboxylic acid로 더 산화된 그림이에요. Zn은 aldehyde에서 멈추게 해요.'),(lambda S:add(S,'O','O',True),'C=C를 자르지 않고 OH만 붙인 그림이에요.'),(lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]O1',S),'epoxide는 mCPBA가 만들어요.')],
 [('KMnO4, H3O+, heat','aldehyde 자리가 carboxylic acid까지 산화돼요.'),('1) OsO4; 2) NaHSO3','C=C가 끊어지지 않고 OH 둘이 붙어요.'),('mCPBA','epoxide가 생겨요.'),('H2, Pd/C','H가 붙어요.')],
 lambda S,P:['C=C를 가운데서 자르고 두 탄소에 =O를 하나씩 붙여요.','H가 달린 탄소는 aldehyde, 탄소만 둘 달린 탄소는 ketone이 돼요.','C=C가 고리 안에 있으면 고리가 열려 C=O가 둘인 한 분자가 돼요.' if '.' not in P else '그래서 C=O가 든 조각이 둘 나와요.'],lv=4,h='C=C를 가위로 자르듯 끊어 보세요.')
Rn('kmno4','KMnO4: 세게 자르기',[(22,8)],'KMnO4, H3O+, heat',lambda S:ozo(S,True),[x for x in OZ if x!='CC(C)=C1CCCCC1'],[(lambda S:ozo(S),'aldehyde에서 멈춘 그림이에요. KMnO4는 끝까지 산화해요.'),(lambda S:add(S,'O','O',True),'뜨거운 KMnO4는 C=C를 끊어요.'),(lambda S:rxo('[CX3:1]=[CX3:2]>>[C:1]1[C:2]O1',S),'epoxide는 mCPBA가 만들어요.')],
 [('1) O3; 2) Zn, H3O+','aldehyde에서 멈춰요.'),('1) OsO4; 2) NaHSO3','OH 둘이 붙고 C=C는 끊어지지 않아요.'),('mCPBA','epoxide가 생겨요.')],
 ['뜨겁고 산성인 KMnO4는 C=C를 끊고 끝까지 산화해요.','H가 하나 달린 탄소는 COOH가 돼요.','H가 없는 탄소는 산화가 멈춰 ketone으로 남아요.'],lv=5)
# ───── 23·24 alkyne ─────
TY=['CCC#C','CCCC#C','CC(C)C#C','C#CC1=CC=CC=C1','C#CC1CCCCC1','CC(C)CC#C','C#CCC1=CC=CC=C1']
IY=['CC#CC','CCC#CCC','CCCC#CCCC']
Rn('hgalk','alkyne에 물: methyl ketone',[(23,5),(23,1)],'H2O, H2SO4, HgSO4',lambda S:rxo('[C:3][C:1]#[CH1:2]>>[C:3][C:1](=O)[C:2]',S) or rxo('[c:3][C:1]#[CH1:2]>>[c:3][C:1](=O)[C:2]',S),TY,[('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1][C:2]=O','aldehyde는 hydroboration으로 만들어요.'),('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1](O)=[C:2]','enol은 잠깐 생겼다가 더 안정한 ketone으로 바뀌어요.'),('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1](O)[C:2]','alcohol이 아니에요. enol을 거쳐 C=O가 남아요.')],
 [('1) R2BH; 2) H2O2, NaOH','물이 끝 탄소에 붙어 aldehyde가 돼요.'),('H2, Lindlar catalyst','수소가 붙어 cis-alkene이 돼요.'),('NaNH2, NH3','끝 H를 떼어 acetylide가 돼요.'),('KMnO4, H3O+','삼중결합이 끊어져요.')],
 ['Hg²⁺가 삼중결합을 당기고 물이 더 치환된 안쪽 탄소에 붙어요.','먼저 OH가 C=C에 달린 enol이 생겨요.','enol은 바로 H 자리를 옮겨 methyl ketone이 돼요.'],h='물이 붙은 첫 생성물은 enol이에요.')
Rn('hbalk','alkyne hydroboration: aldehyde',[(23,2),(23,5)],'1) R2BH; 2) H2O2, NaOH',lambda S:rxo('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1][C:2]=O',S),TY,[('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1](=O)[C:2]','methyl ketone은 H2SO4, HgSO4로 만들어요.'),('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1]=[C:2]O','enol은 바로 aldehyde로 바뀌어요.'),('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1][C:2](=O)O','COOH까지 산화되지는 않아요.')],
 [('H2O, H2SO4, HgSO4','안쪽 탄소에 O가 붙어 methyl ketone이 돼요.'),('H2, Lindlar catalyst','cis-alkene이 돼요.'),('1) O3; 2) H2O','삼중결합이 끊어져요.')],
 ['큰 R2BH의 B가 덜 붐비는 끝 탄소에 붙어요.','H2O2가 B를 OH로 바꿔 enol이 생겨요.','enol이 바로 바뀌어 끝 탄소가 CHO인 aldehyde가 돼요.'])
def cis(S,z):
    m=M(rx1('[C:1]#[C:2]>>[C:1]=[C:2]',S))
    for b in m.GetBonds():
        if b.GetBondTypeAsDouble()==2 and not b.GetIsAromatic():
            n=lambda a,o:[x.GetIdx() for x in m.GetAtomWithIdx(a).GetNeighbors() if x.GetIdx()!=o][0]
            i,j=b.GetBeginAtomIdx(),b.GetEndAtomIdx();b.SetStereoAtoms(n(i,j),n(j,i));b.SetStereo(Chem.BondStereo.STEREOCIS if z else Chem.BondStereo.STEREOTRANS)
    return Chem.MolToSmiles(m)
IY2=['CC#CC','CCC#CCC','CC#CCC','CC(C)C#CC','CC#CC1=CC=CC=C1','CCCC#CC','CC#CCC(C)C','CCC#CC1CCCCC1']
Rn('lind','Lindlar: cis로 멈추기',[(23,3),(23,6)],'H2, Lindlar catalyst',lambda S:cis(S,1),IY2,[(lambda S:cis(S,0),'trans는 Na, NH3로 만들어요.'),('[C:1]#[C:2]>>[C:1][C:2]','단일결합까지 갔어요. Lindlar 촉매는 alkene에서 멈춰요.'),('[C:1]#[C:2]>>[C:1](=O)[C:2]','물이 없으니 O가 붙지 않아요.')],
 [('Na, NH3 (l)','trans-alkene이 돼요.'),('H2, Pd/C','alkane까지 가요.'),('NaBH4','삼중결합과 반응하지 않아요.'),('NaNH2, NH3','떼어 낼 끝 H가 없어요.')],
 ['Lindlar 촉매는 일부러 힘을 뺀 Pd예요. 이중결합에서 멈춰요.','H 둘이 촉매 표면에서 같은 면에 붙어요.','그래서 가지 둘이 같은 쪽에 있는 cis-alkene이 돼요.'],h='H가 어느 면에서 붙는지 보세요.')
Rn('dissm','Na, NH3: trans로 멈추기',[(23,3),(23,6)],'Na, NH3 (l)',lambda S:cis(S,0),IY2,[(lambda S:cis(S,1),'cis는 Lindlar 촉매로 만들어요.'),('[C:1]#[C:2]>>[C:1][C:2]','alkane까지 가지 않아요.'),('[C:1]#[C:2]>>[C:1](N)=[C:2]','NH3는 용매이고 H⁺를 줄 뿐이에요.')],
 [('H2, Lindlar catalyst','cis-alkene이 돼요.'),('H2, Pd/C','alkane까지 가요.'),('NaNH2, NH3','센 염기예요. 끝 H가 없으면 할 일이 없어요.'),('NaBH4','삼중결합과 반응하지 않아요.')],
 ['Na가 전자를 하나씩 건네고 NH3가 H⁺를 건네요.','중간체에서 큰 가지 둘이 서로 멀리 떨어져요.','그래서 trans-alkene이 돼요.'])
Rn('hbr2','alkyne에 HBr 둘',[(23,4),(23,0)],'HBr (2 equiv)',lambda S:rxo('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1](Br)(Br)[C:2]',S),TY[:6],[('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1](Br)[C:2]Br','둘째 Br도 첫 Br이 있는 탄소에 붙어요.'),('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1][C:2](Br)Br','Br은 더 치환된 탄소에 붙어요.'),('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1](Br)=[C:2]','HBr을 하나만 썼을 때의 생성물이에요.')],
 [('HBr (1 equiv)','bromoalkene에서 멈춰요.'),('Br2 (1 equiv)','Br이 두 탄소에 하나씩 붙어요.'),('HBr, ROOR','Br이 끝 탄소에 붙어요.')],
 ['첫 HBr: H는 끝 탄소에, Br은 안쪽 탄소에 붙어요.','둘째 HBr: Br의 전자쌍이 옆자리 +를 도와줘서 Br이 같은 탄소에 또 붙어요.','한 탄소에 Br이 둘 달린 geminal dibromide가 돼요.'],lv=4)
def acet(R):return f'[#6:3][C:1]#[CH1:2]>>[#6:3][C:1]#[C:2]{R}'
for rg,r,nm in(('CH3I','C','me'),('CH3CH2Br','CC','et'),('PhCH2Br','CC1=CC=CC=C1','bn')):
    Rn('acet'+nm,'acetylide로 사슬 늘리기',[(24,1),(24,5)],f'1) NaNH2, NH3; 2) {rg}',(lambda r:lambda S:rxo(acet(r),S))(r),TY,[(lambda S,r=r:rxo(f'[#6:3][C:1]#[CH1:2]>>[#6:3][C:1]({r})=[C:2]',S),'삼중결합은 그대로 남아요. 끝 H만 바뀌어요.'),(acet('N'),'NH2⁻는 염기로만 일해요. 붙지 않아요.'),(lambda S,r=r:rxo(acet('C'+r) if r!='C' else acet('CC'),S),'새로 붙은 탄소 수가 하나 많아요.'),(lambda S,r=r:rxo(f'[#6:3][C:1]#[CH1:2]>>[#6:3][C:1][C:2]{r}',S),'수소가 붙은 그림이에요. 환원제가 없어요.')],
     [(f'1) NaOH, H2O; 2) {rg}','NaOH로는 끝 H(pKa 25)를 떼지 못해요.'),(f'{rg}, AlCl3','benzene 고리에 쓰는 조건이에요.'),('1) NaNH2, NH3; 2) (CH3)3CBr','3차 halide에서는 E2가 일어나요.')],
     lambda S,P:['끝 alkyne의 H는 pKa 25예요. NH2⁻(짝산 pKa 36)가 떼어 낼 수 있어요.','생긴 acetylide 음이온은 센 탄소 친핵체예요.',f'1차 halide를 SN2로 쳐서 C–C 결합이 생겨요. 탄소가 {nC(S)}개에서 {nC(P)}개가 돼요.'],h='1)에서 떼고 2)에서 붙여요.')
