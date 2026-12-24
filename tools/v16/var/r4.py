from r3 import *
# ───── 28 여러 단계 ─────
def one(sm):return lambda S:rxo(sm,S)
PS={ # 이름:(시약, 함수, 한 줄)
'hbr':('HBr',lambda S:None if hasc(S,'[CX3;H2,H1]=[CX3;H1][CX4;H0,H1]') else add(S,'Br',''),'Br이 더 치환된 탄소에 붙어요'),
'hbrr':('HBr, ROOR',lambda S:add(S,'','Br'),'Br이 덜 치환된 끝 탄소에 붙어요'),
'bh3':('BH3, THF; then H2O2, NaOH',lambda S:add(S,'','O'),'OH가 덜 치환된 끝 탄소에 붙어요'),
'hg':('Hg(OAc)2, H2O; then NaBH4',lambda S:add(S,'O',''),'OH가 더 치환된 탄소에 붙어요'),
'cn':('NaCN, DMSO',one('[CX4;H1,H2:1][Br]>>[C:1]C#N'),'탄소가 하나 늘며 CN이 붙어요'),
'n3':('NaN3, DMF',one('[CX4;H1,H2:1][Br]>>[C:1]N=[N+]=[N-]'),'N3가 붙어요'),
'pbr':('PBr3',one('[CX4;H1,H2:1][OX2H]>>[C:1]Br'),'OH가 Br로 바뀌어요'),
'pcc':('PCC, CH2Cl2',one('[CX4;H1,H2:1][OX2H]>>[C:1]=O'),'OH가 C=O로 산화돼요'),
'cr':('Na2Cr2O7, H2SO4',lambda S:rxo(CO2,S) or rxo('[CX4;H1:1][OX2H]>>[C:1]=O',S),'끝까지 산화돼요'),
'me':('CH3MgBr, ether; then H3O+',one('[CX3;!$(C(=O)[O,N]):1]=[OX1:2]>>[C:1](C)[O:2]'),'C=O의 탄소에 CH3가 붙어요'),
'nab':('NaBH4, CH3OH',one('[CX3;!$(C(=O)[O,N]):1]=[OX1:2]>>[C:1][O:2]'),'C=O가 OH로 줄어요'),
'wit':('Ph3P=CH2',one('[CX3;!$(C(=O)[O,N]):1]=[OX1:2]>>[C:1]=C'),'C=O가 C=CH2로 바뀌어요'),
'lah':('LiAlH4, ether; then H2O',lambda S:rxo('[C:1]#[N:2]>>[C:1][N:2]',S),'C≡N이 CH2NH2로 줄어요'),
'hyc':('H3O+, heat',one('[C:1]#[N:2]>>[C:1](=O)O'),'C≡N이 COOH로 바뀌어요'),
'tbu':('t-BuOK, t-BuOH, heat',lambda S:elim(S,1)[0] if hasc(S,'[CX4][Br]') and hasc(S,'[CX4;!H0][CX4][Br]') else None,'HBr이 빠져 바깥쪽 alkene이 돼요'),
'eto':('NaOEt, EtOH, heat',lambda S:elim(S,0)[0] if hasc(S,'[CX4;!$([CH2][C]):1][Br]') and hasc(S,'[CX4;!H0][CX4][Br]') else None,'HBr이 빠져 더 치환된 alkene이 돼요'),
'ace':('NaNH2; then CH3Br',one('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1]#[C:2]C'),'끝에 CH3가 붙어요'),
'acee':('NaNH2; then CH3CH2Br',one('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1]#[C:2]CC'),'끝에 CH2CH3가 붙어요'),
'lin':('H2, Lindlar catalyst',lambda S:cis(S,1) if hasc(S,'[#6]C#C[#6]') else rxo('[C:1]#[C:2]>>[C:1]=[C:2]',S),'cis-alkene에서 멈춰요'),
'na':('Na, NH3',lambda S:cis(S,0) if hasc(S,'[#6]C#C[#6]') else None,'trans-alkene이 돼요'),
'hga':('H2O, H2SO4, HgSO4',one('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1](=O)[C:2]'),'methyl ketone이 돼요'),
'bha':('R2BH; then H2O2, NaOH',one('[#6:3][C:1]#[CH1:2]>>[#6:3][C:1][C:2]=O'),'aldehyde가 돼요'),
'o3':('O3; then Zn, H3O+',lambda S:ozo(S) if hasc(S,'[CX3]=[CX3]') else None,'C=C가 끊어져 C=O가 돼요'),
'mcp':('mCPBA',lambda S:rxo('[CX3;!$(C=O):1]=[CX3:2]>>[C:1]1[C:2]O1',S),'epoxide가 돼요'),
'mg':('Mg, ether; then CO2; then H3O+',one('[CX4:1][Br]>>[C:1]C(=O)O'),'탄소가 하나 늘며 COOH가 붙어요'),
'fis':('CH3OH, H2SO4',one('[CX3:1](=[OX1:2])[OX2H]>>[C:1](=[O:2])OC'),'COOH가 methyl ester가 돼요'),
}
S2=['C=CCCC','CC(C)=C','C=CC(C)C','C=C1CCCCC1','C=CC1=CC=CC=C1','CCC#C','CC(C)C#C','C#CC1=CC=CC=C1','CCCO','CC(C)CO','CCCCO','OCC1=CC=CC=C1','OC1CCCCC1','CCC(C)O','CCCBr','CC(C)CBr','BrC1CCCCC1','CCC(C)=O','O=C1CCCCC1','CC(=O)C1=CC=CC=C1','CCC=O','CC(C)C=O','C#CCCC','C=CCC(C)C']
fs=F('syn2','두 단계 합성',[(28,5),(28,1),(28,4),(28,3)]);fp=F('syn2p','두 단계 뒤의 생성물',[(28,5),(28,2)])
BAD={('hbr','cn'):lambda S:hasc(S,'[CX3;H0]=')}
def run(S,a,b):
    x=PS[a][1](S)
    if not x or '.' in x:return None,None
    y=PS[b][1](x)
    if not y or can(y)==can(S) or '.' in y:return x,None
    return x,can(y)
npair=collections.Counter()
for S in S2:
    ways={}
    for a in PS:
        for b in PS:
            if a==b:continue
            # 고리나 3차에서 SN2가 안 되는 길, 두 자리가 함께 반응하는 길은 뺌
            x,y=run(S,a,b)
            if y and M(y).GetNumAtoms()<=14:ways[(a,b)]=(x,y)
    K=list(ways);fs.r.shuffle(K);n=0
    for a,b in K:
        if n>=7:break
        if npair[(a,b)]>=4 or a in('cr','fis','nab','wit') and b in('o3',):continue
        x,y=ways[(a,b)];D=[]
        same=[k for k in K if ways[k][1]==y]
        if len(same)>1:pass
        for k in K:
            if ways[k][1]!=y and (k[0]==a or k[1]==b or fs.r.random()<.25):
                i=0 if k[0]!=a else 1;D.append((f'1) {PS[k[0]][0]}; 2) {PS[k[1]][0]}'.replace('; then',' →').replace('; 2)','; 2)'),None,f'{i+1}단계에서 {PS[k[i]][2]}. 원하는 것과 달라요.'))
        if len(D)<3:continue
        fs.r.shuffle(D);t=f'1) {PS[a][0]}; 2) {PS[b][0]}'.replace('; then',' →')
        c0,c1=nC(S),nC(y)
        L=[f'탄소 수부터 세요. {c0}개에서 '+(f'{c1}개로 늘었으니 탄소를 붙이는 단계가 있어요.' if c1>c0 else f'{c1}개로 줄었으니 자르는 단계가 있어요.' if c1<c0 else f'{c1}개 그대로예요. 작용기만 바꾸면 돼요.'),f'1단계: {PS[a][2]}.',f'2단계: {PS[b][2]}.']
        fs.ch('Which sequence carries out this synthesis?','이 합성에 알맞은 차례는 무엇일까요?',[(t,)]+D[:3],L,lv=5,h='탄소 수와 작용기 자리를 견주세요.',rxn=[S,'?',y])
        W=[(ways[k][1],f'{PS[k[1]][2]}. 2단계 시약이 달라요.') for k in K if k[0]==a and ways[k][1]!=y][:2]+[(ways[k][1],f'{PS[k[0]][2]}. 1단계 시약이 달라요.') for k in K if k[1]==b and ways[k][1]!=y][:2]+[(x,'1단계까지만 간 모습이에요.')]
        fp.ch('What is the final product?','마지막 생성물은 무엇일까요?',[('§'+y,)]+[('§'+u,None,v) for u,v in W],L[1:],lv=4,h='한 단계씩 그려 가세요.',rxn=[S,t])
        n+=1;npair[(a,b)]+=1
# 방향족 순서
fo=F('arsyn','benzene에 붙이는 순서',[(36,8),(36,5)])
G_={'Br':('Br2, FeBr3','Br','op'),'NO2':('HNO3, H2SO4','[N+](=O)[O-]','m'),'COCH3':('CH3COCl, AlCl3','C(C)=O','m'),'CH3':('CH3Cl, AlCl3','C','op'),'SO3H':('SO3, H2SO4','S(=O)(=O)O','m'),'Cl':('Cl2, AlCl3','Cl','op')}
for a in G_:
    for b in G_:
        if a==b:continue
        A,B=G_[a],G_[b]
        if B[1][0]=='C' and A[2]=='m':continue
        d='4' if A[2]=='op' else '3'
        mk=lambda u,v,d:f'{u if u[0]!="[" and u[0]!="S" and len(u)<3 else ""}'
        ar=lambda u,v,p:can({'3':f'c1({u})cccc({v})c1','4':f'c1({u})ccc({v})cc1','2':f'c1({u})ccccc1({v})'}[p])
        p=ar(A[1],B[1],d);e='4' if B[2]=='op' else '3'
        nm=lambda g:f'{g}{"은" if g in("SO3H",) else "는"}'
        if d!=e and not(A[1][0]=='C' and B[2]=='m'):
            fo.ch('Which order of steps gives this product?','이 생성물을 얻으려면 어떤 순서여야 할까요?',[(f'1) {A[0]}; 2) {B[0]}',),(f'1) {B[0]}; 2) {A[0]}',None,f'{ul(b)} 먼저 붙이면 {"para" if e=="4" else "meta"} 이성질체가 나와요.'),(f'{A[0]} and {B[0]} in one flask','두 시약을 한꺼번에','두 반응이 뒤섞여 자리를 정할 수 없어요.'),(f'1) {A[0]} (2 equiv); 2) NaOH','첫 시약을 2당량 쓰고 NaOH',f'{a}만 두 번 붙어요.')],[f'생성물에서 두 기가 {"para" if d=="4" else "meta"} 자리에 있어요.',f'{a}{"은" if a in("Br",) else "는"} '+('ortho와 para로 이끌어요.' if A[2]=='op' else 'meta로 이끌어요.')+f' {b}{"은" if b=="Br" else "는"} '+('ortho와 para로 이끌어요.' if B[2]=='op' else 'meta로 이끌어요.'),f'그래서 {ul(a)} 먼저 붙이고 {ul(b)} 나중에 붙여요.'],lv=5,rxn=['C1=CC=CC=C1','?',p],h='먼저 붙은 기가 다음 자리를 정해요.')
        fo.ch('What is the main product of this two-step synthesis?','두 단계 합성의 주생성물은 무엇일까요?',[('§'+p,)]+[('§'+ar(A[1],B[1],q),None,('para' if q=='4' else 'meta' if q=='3' else 'ortho')+' 자리예요. '+(f'먼저 붙은 {a}는 meta로 이끌어요.' if d=='3' else f'먼저 붙은 {a}는 ortho와 para로 이끌고, ortho는 좁아 덜 생겨요.' if q=='2' else f'먼저 붙은 {a}는 ortho와 para로 이끌어요.')) for q in '432' if q!=d]+[('§'+can(f'c1({A[1]})ccccc1'),None,'1단계까지만 간 모습이에요.')],[f'1단계에서 {a}{"이" if a=="Br" else "가"} 붙어요.',f'{a}{"은" if a=="Br" else "는"} '+('ortho와 para로 이끌어요. 덜 좁은 para가 주로 생겨요.' if A[2]=='op' else 'meta로 이끌어요.'),f'2단계에서 {b}{"이" if b=="Br" else "가"} 그 자리에 붙어요.'],lv=4,rxn=['C1=CC=CC=C1',f'1) {A[0]}; 2) {B[0]}'])
# ───── 13 자리옮김 ─────
fr=F('shift','carbocation 자리옮김',[(13,8),(14,9),(21,2)])
SH=[('CC(C)C=C','CC(C)[CH+]C','C[C+](C)CC','H','CC(C)(Br)CC','CC(C)C(C)Br'),('CC(C)(C)C=C','CC(C)(C)[CH+]C','C[C+](C)C(C)C','CH3','CC(C)(Br)C(C)C','CC(C)(C)C(C)Br'),('CC1CCCCC1C=C' if 0 else 'C=CC1CCCCC1','C[CH+]C1CCCCC1','CC[C+]1CCCCC1','H','CCC1(Br)CCCCC1','CC(Br)C1CCCCC1'),('C=CC1(C)CCCCC1','C[CH+]C1(C)CCCCC1','C[C+]1CCCCC1C' if 0 else 'C[C+]1(CCCCC1)' if 0 else 'CC(C)[C+]1CCCCC1','CH3','CC(C)C1(Br)CCCCC1','CC(Br)C1(C)CCCCC1'),('CC(CC)C=C','CCC(C)[CH+]C','CC[C+](C)CC','H','CCC(C)(Br)CC','CCC(C)C(C)Br'),('CC(C)(CC)C=C','CCC(C)(C)[CH+]C','CC[C+](C)C(C)C','CH3','CCC(C)(Br)C(C)C','CCC(C)(C)C(C)Br'),('C=CC1CCCC1' if 0 else 'CC1CCCCC1O',None,None,None,None,None)]
for al,c1,c2,mv,p,q in SH[:-1]:
    L=[f'H⁺가 끝 탄소에 붙어 2차 carbocation이 생겨요.',f'옆 탄소에 탄소가 더 많이 붙어 있어요. {"H" if mv=="H" else "CH3"}가 전자쌍을 데리고 한 칸 옮기면 3차가 돼요.','3차가 더 안정하니 Br⁻는 옮겨 간 자리에 붙어요.']
    fr.ch('What is the major product of HBr addition?','HBr이 붙으면 주로 무엇이 생길까요?',[('§'+p,),('§'+q,None,'처음 생긴 2차 양이온에 바로 붙은 그림이에요. 옆으로 옮기면 더 안정한 3차가 돼요.'),('§'+add(al,'','Br'),None,'끝 탄소에 붙는 것은 과산화물이 있을 때예요.'),('§'+add(al,'Br','Br'),None,'HBr은 Br을 하나만 줘요.')],L,lv=5,rxn=[al,'HBr'],h='처음 생긴 양이온 옆을 보세요.')
    fr.ch('Which carbocation forms after the shift?','자리옮김이 끝나면 어떤 carbocation이 될까요?',[('§'+c2,),('§'+c1,None,'옮기기 전의 2차 양이온이에요.'),('§'+(c1.replace('C[CH+]','[CH2+]C') if c1.startswith('C[CH+]') else c1.replace('[CH+]C','C[CH2+]')),None,'1차 양이온이라 훨씬 불안정해요.')],[L[1],'옮긴 뒤에는 + 전하가 떠난 자리에 남아요.'],lv=4,m=c1,h='옮겨 간 것이 떠난 자리가 +가 돼요.')
    fr.ch('Which group moves in this rearrangement?','이 자리옮김에서 옮겨 가는 것은 무엇일까요?',[('H with its electron pair (hydride shift)' if mv=='H' else 'CH3 with its electron pair (methyl shift)','전자쌍을 데리고 가는 H (hydride shift)' if mv=='H' else '전자쌍을 데리고 가는 CH3 (methyl shift)'),('CH3 with its electron pair (methyl shift)' if mv=='H' else 'H with its electron pair (hydride shift)','CH3 (methyl shift)' if mv=='H' else 'H (hydride shift)','옆 탄소에 H가 있으면 H가 먼저 옮겨 가요.' if mv=='H' else '옆 탄소에 옮겨 갈 H가 없어요.'),('H+ without electrons','전자 없이 가는 H⁺','전자쌍을 두고 가면 새 결합을 만들 수 없어요.'),('Br-','Br⁻','아직 붙지 않았어요.')],['+ 전하 바로 옆 탄소를 보세요.','그 탄소에 H가 있으면 H가, 없으면 CH3가 전자쌍을 데리고 옮겨 가요.','옮겨 간 뒤에 더 안정한 양이온이 될 때만 일어나요.'],lv=3,pair=[c1,c2] if 0 else None,m=c1,key=[c1,mv])
fs_=F('noshift','옮길까, 그대로 있을까',[(13,8)])
for c,yes in(('CC(C)[CH+]C',1),('C[C+](C)C',0),('CC[CH+]C',0),('CC(C)(C)[CH+]C',1),('C[CH+]C1CCCCC1',1),('CC[C+](C)CC',0),('C[CH+]C1=CC=CC=C1',0),('CC1CCCC[CH+]1',1),('C[C+]1CCCCC1',0),('CCC(C)[CH+]CC',1),('CC(C)C[CH+]C',0),('C[CH+]C=C',0)):
    fs_.yn('Will this carbocation rearrange?','이 carbocation은 자리를 옮길까요?',[('Yes, to a more stable carbocation','네, 더 안정한 쪽으로 옮겨요') if yes else ('No, a shift would not make it more stable','아니요, 옮겨도 더 안정해지지 않아요'),('No, a shift would not make it more stable','아니요, 옮겨도 더 안정해지지 않아요','한 칸만 옮기면 3차가 돼요.') if yes else ('Yes, to a more stable carbocation','네, 더 안정한 쪽으로 옮겨요','한 칸 옮겨도 더 안정한 양이온이 되지 않아요.')],['+ 전하 바로 옆 탄소들을 보세요.','H나 CH3가 한 칸 옮겼을 때 3차, allyl, benzyl이 되면 옮겨 가요.' if yes else '이미 3차이거나 공명으로 안정하거나, 옮겨도 같은 차수라 그대로 있어요.'],lv=3,m=c)
# ───── 14 입체 ─────
fi=F('inv','SN2의 뒤집힘',[(14,1),(30,8)])
CH=[('CC[C@H](C)Br','2-bromobutane'),('CCC[C@H](C)Br',''),('C[C@H](CC1=CC=CC=C1)Br'.replace(')Br',')Br'),''),('CC(C)[C@H](C)Br',''),('CCC[C@H](CC)Br',''),('CC[C@H](C)OS(=O)(=O)C',''),('CC(C)C[C@H](C)Br','')]
NU=[('NaCN','C#N'),('NaN3','N=[N+]=[N-]'),('NaSCH3','SC'),('CH3CO2Na','OC(C)=O')]
flip=lambda s:s.replace('@@','!').replace('@','@@').replace('!','@')
for s,_ in CH:
    lg='OS(=O)(=O)C' if 'OS' in s else 'Br'
    for z in(s,flip(s)):
        for rg,X in NU:
            keep=z[:-len(lg)]+X;assert '@' in keep;p=flip(keep)
            fi.ch('What is the product of this SN2 reaction?','이 SN2 반응의 생성물은 무엇일까요?',[('§'+p,),('§'+keep,None,'입체가 그대로예요. SN2는 뒤에서 쳐서 우산처럼 뒤집혀요.'),('§'+keep.replace('[C@H]','C').replace('[C@@H]','C'),None,'입체가 섞이는 것은 SN1이에요. 여기서는 한쪽만 나와요.'),('§'+(rxo('[CX4;!H0:3][CX4:1]([#6:4])[Br,O]>>[C:3]=[C:1][#6:4]',z) or 'C=CC'),None,'이 친핵체는 약한 염기라 제거보다 치환이 빨라요.')],['좋은 친핵체와 DMSO이니 SN2예요.','친핵체는 이탈기의 정반대 쪽에서 들어와요.','그래서 가운데 탄소의 배열이 뒤집혀요. 쐐기는 점선으로, 점선은 쐐기로 바뀌어요.'],lv=4,h='이탈기의 반대쪽에서 들어와요.',rxn=[z,rg+', DMSO'])
fz=F('synanti','붙는 면과 입체',[(30,7),(22,6),(22,1)])
RX=[('Br2, CH2Cl2','Br','Br','anti','반대 면'),('1) OsO4; 2) NaHSO3','O','O','syn','같은 면'),('1) mCPBA; 2) H3O+','O','O','anti','반대 면'),('D2, Pd/C','[2H]','[2H]','syn','같은 면'),('Cl2, CH2Cl2','Cl','Cl','anti','반대 면'),('KMnO4, NaOH, cold','O','O','syn','같은 면')]
AE=[('C/C=C\\C','cis'),('C/C=C/C','trans'),('CC/C=C\\CC','cis'),('CC/C=C/CC','trans'),('C1=CCCCC1','cis'),('C1=CCCC1','cis'),('C(/C1=CC=CC=C1)=C/C1=CC=CC=C1','trans')]
ME=('One meso compound','meso 화합물 하나');RA=('A racemic pair of enantiomers','거울상 한 쌍 (racemic)');SI=('One pure enantiomer','거울상 하나만');DI=('Two diastereomers that are not mirror images','서로 거울상이 아닌 부분입체 이성질체 둘')
for al,g in AE:
    for rg,x,y,f_,k in RX:
        m=M(al);
        ring='1' in al and al.startswith('C1')
        meso=(f_=='syn')==(g=='cis')
        # 실제 구조로 확인
        i,j=[b for b in m.GetSubstructMatches(Chem.MolFromSmarts('[CX3]=[CX3]')) if not m.GetAtomWithIdx(b[0]).GetIsAromatic()][0]
        # 결과 구조 만들기: syn/anti를 좌표 대신 규칙으로 정하고 RDKit으로 meso인지 확인
        w=Chem.RWMol(m);e=w.GetBondBetweenAtoms(i,j);e.SetStereo(Chem.BondStereo.STEREONONE);e.SetBondType(Chem.BondType.SINGLE)
        for b in w.GetBonds():b.SetBondDir(Chem.BondDir.NONE)
        ids=[]
        for q,s in((i,x),(j,y)):
            at=Chem.Atom({'O':8,'Br':35,'Cl':17,'[2H]':1}[s]);
            if s=='[2H]':at.SetIsotope(2)
            n=w.AddAtom(at);w.AddBond(q,n,Chem.BondType.SINGLE);ids.append(n)
        q=w.GetMol();Chem.SanitizeMol(q)
        from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers
        Chem.AssignStereochemistry(q,True,True)
        iso=sorted(set(Chem.MolToSmiles(z) for z in EnumerateStereoisomers(q)))
        ms=[z for z in iso if can(flip(z))==can(z)];ch=[z for z in iso if can(flip(z))!=can(z)]
        if not ms or not ch:continue
        ans,oth=(ME,RA) if meso else (RA,ME)
        L=[f'이 반응은 두 기가 {k}에서 붙어요({f_}).',('고리' if ring else f'{g}-alkene')+f'에 {f_}{chr(32) if 0 else ''}{'으로' if f_=='syn' else '로'} 붙은 결과를 그려 보세요.'+(' 고리에서는 두 H가 cis예요.' if ring else ''),'분자 안에 거울면이 있어 두 중심이 서로 지워요. 그래서 meso예요.' if meso else '거울면이 없어요. 위와 아래에서 똑같이 붙으니 거울상 둘이 반반 나와요.','규칙: cis+syn, trans+anti는 meso. cis+anti, trans+syn은 racemic.']
        fz.ch('Which best describes the product?','생성물을 가장 잘 설명한 것은 무엇일까요?',[ans,(oth[0],oth[1],'붙는 면을 다시 보세요. '+(f'{g}에 {f_}이면 '+('거울면이 생겨요.' if meso else '거울면이 없어요.'))),(SI[0],SI[1],'chiral한 도움 없이는 한쪽 거울상만 나오지 않아요.'),(DI[0],DI[1],'한 가지 면으로만 붙어서 부분입체 이성질체가 섞이지 않아요.')],L,lv=5,rxn=[al,rg],h='붙는 면(syn, anti)과 alkene의 모양(cis, trans)을 함께 보세요.')
        good=ms[0] if meso else ch[0];bad=ch[0] if meso else ms[0]
        fz.ch('Which structure is formed?' if meso else 'Which structure is one of the products?','생기는 구조는 무엇일까요?' if meso else '생성물에 들어 있는 구조는 무엇일까요?',[('§'+good,),('§'+bad,None,f'{"anti로" if f_=="syn" else "syn으로"} 붙은 모습이에요. 이 반응은 {f_}이에요.'),('§'+(rxo('[CX3;!$(C=O):1]=[CX3:2]>>[C:1]1[C:2]O1',al) if x!='O' or 'mCPBA' not in rg else can(al)),None,'삼각 고리는 mCPBA만 썼을 때의 생성물이에요.' if x!='O' or 'mCPBA' not in rg else '반응하지 않은 출발 물질이에요.')],L[:3],lv=5,rxn=[al,rg],h='먼저 붙는 면을 정하세요.')
# ───── SN/E 고르기 ─────
fw=F('sne','SN1, SN2, E1, E2 고르기',[(27,5),(27,2),(27,1),(27,0),(27,3),(27,4),(14,5),(14,10),(14,3),(15,3)])
SB=[('CCCCBr',1,'1차'),('CC(C)CBr',1,'1차'),('CCBr',1,'1차'),('CCC(C)Br',2,'2차'),('BrC1CCCCC1',2,'2차'),('CC(C)Br',2,'2차'),('CC(C)(C)Br',3,'3차'),('CC1(Br)CCCCC1',3,'3차'),('CCC(C)(C)Br',3,'3차'),('CBr',0,'methyl'),('BrCC1=CC=CC=C1','b','1차 benzyl')]
RT=[('NaCN, DMSO','gn','CN⁻은 좋은 친핵체이고 약한 염기예요.'),('NaI, acetone','gn','I⁻는 좋은 친핵체이고 아주 약한 염기예요.'),('NaSH, DMF','gn','HS⁻는 좋은 친핵체이고 약한 염기예요.'),('NaOEt, EtOH, heat','sb','EtO⁻는 센 염기이면서 센 친핵체예요.'),('NaOH, heat','sb','OH⁻는 센 염기이면서 센 친핵체예요.'),('t-BuOK, t-BuOH, heat','bb','t-BuO⁻는 세지만 커서 염기로만 일해요.'),('CH3OH, 25 °C','w','CH3OH는 약한 친핵체이고 약한 염기예요.'),('H2O, 25 °C','w','물은 약한 친핵체이고 약한 염기예요.'),('H2O, heat','wh','물은 약한 친핵체이고 약한 염기예요. 가열하면 제거가 늘어요.')]
def pick(d,r):
    if d==0:return {'gn':'SN2','sb':'SN2','bb':'SN2'}.get(r)
    if d=='b':return {'gn':'SN2','sb':'SN2'}.get(r)
    if d==1:return {'gn':'SN2','sb':'SN2','bb':'E2'}.get(r)
    if d==2:return {'gn':'SN2','sb':'E2','bb':'E2'}.get(r)
    return {'gn':None,'sb':'E2','bb':'E2','w':'SN1','wh':'E1'}.get(r)
WY={('SN2',0):'methyl은 막는 것이 없어 뒤에서 치기 가장 쉬워요.',('SN2','b'):'1차 benzyl은 뒤가 열려 있고 β-H도 없어 치환만 해요.',('SN2',1):'1차라 뒤에서 들어갈 길이 열려 있어요.',('E2',1):'1차라도 큰 염기는 탄소에 닿지 못하고 H를 떼요.',('SN2',2):'2차라도 염기가 약하면 치환이 이겨요.',('E2',2):'2차에서 센 염기를 쓰면 제거가 이겨요.',('E2',3):'3차는 뒤가 막혀 SN2가 안 돼요. 센 염기가 β-H를 떼요.',('SN1',3):'3차라 이탈기가 먼저 떠나 안정한 carbocation이 생기고 용매가 붙어요.',('E1',3):'3차라 carbocation이 먼저 생겨요. 가열하면 H⁺를 잃어 alkene이 돼요.'}
XX={'SN2':'좋은 친핵체가 뒤에서 들어갈 수 있을 때예요.','SN1':'안정한 carbocation과 약한 친핵체일 때예요.','E2':'센 염기가 β-H를 뗄 때예요.','E1':'안정한 carbocation과 약한 염기를 가열할 때예요.'}
for s,d,n in SB:
    for rg,k,w in RT:
        a=pick(d,k)
        if not a:continue
        fw.ch('Which mechanism dominates?','어떤 mechanism이 이길까요?',[(a,)]+[(x,None,XX[x]) for x in('SN1','SN2','E1','E2') if x!=a],[f'기질부터 봐요. 이탈기가 붙은 탄소는 {n}예요.' if n!='methyl' else '기질부터 봐요. 이탈기가 붙은 탄소에 다른 탄소가 없어요.',w,WY[(a,d)]],lv=3 if d in(0,1,3) else 4,rxn=[s,rg],h='기질, 시약, 온도 차례로 보세요.',key=[s,rg])
        if a=='SN2' and d!=0 or a in('E2','SN1'):
            X={'NaCN, DMSO':'C#N','NaI, acetone':'I','NaSH, DMF':'S','NaOEt, EtOH, heat':'OCC','NaOH, heat':'O','t-BuOK, t-BuOH, heat':'OC(C)(C)C','CH3OH, 25 °C':'OC','H2O, 25 °C':'O'}[rg]
            sub=rx1(f'[C:1]Br>>[C:1]{X}',s);z=elim(s,k=='bb') if d not in(0,'b') else (None,[])
            p=sub if a[0]=='S' else z[0]
            W=[(sub,'치환된 그림이에요. '+WY[(a,d)]),(z[0],'제거된 그림이에요. '+WY[(a,d)])]+[(q,'덜 생기는 쪽 alkene이에요. '+('큰 염기는 바깥쪽 H를 떼요.' if k=='bb' else '작은 염기는 더 치환된 alkene을 만들어요.')) for q in z[1] if q!=z[0]]+[(rx1('[C:1]Br>>[C:1]',s),'Br이 H로 바뀐 그림이에요. 환원제가 없어요.')]
            fw.ch('What is the major product?','주생성물은 무엇일까요?',[('§'+p,)]+[('§'+q,None,y) for q,y in W if q and can(q)!=can(p)],[w,WY[(a,d)],'그래서 '+(f'{a}가 이기고 Br 자리가 바뀌어요.' if a[0]=='S' else f'{a}가 이기고 '+('가지가 적은 alkene이 돼요.' if k=='bb' and len(z[1])>1 else '가지가 많은 alkene이 돼요.' if len(z[1])>1 else 'C=C가 생겨요.'))],lv=4 if d!=2 else 5,rxn=[s,rg],h='치환인지 제거인지 먼저 정하세요.')
