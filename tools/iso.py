# 구조 모아서 세기(iso.js)의 자료를 만듦. 구조를 하나도 빠짐없이 만들어 문제은행의 정답 수와 맞춰 봄. 쓰기: python3 tools/iso.py <앱 폴더>
import sys,json,re,itertools,subprocess,os
from rdkit import Chem,RDLogger
from rdkit.Chem import rdDepictor
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers as ES
from rdkit.Chem.rdMolDescriptors import CalcMolFormula as F
RDLogger.DisableLog('rdApp.*');rdDepictor.SetPreferCoordGen(True)
A=sys.argv[1].rstrip('/')+'/';HERE=os.path.dirname(os.path.abspath(__file__))
VAL={'C':4,'N':3,'O':2,'S':2,'Cl':1,'Br':1}
can=lambda m:Chem.MolToSmiles(m)
def grow(f):
    # 분자식의 모든 구조: 원자를 하나씩 붙이고, 남은 불포화도는 결합 차수와 고리로 채움
    D=dict((a,int(b or 1)) for a,b in re.findall(r'([A-Z][a-z]?)(\d*)',f));H=D.pop('H',0);hv=[a for a in D for _ in range(D[a])]
    u=(sum((VAL[a]-2) for a in hv)+2-H)//2
    X=set();st={()} ;cur={'C':D.get('C',0)}
    # 뼈대 나무
    lay={('C',(('C',1),)):0};S={'C':{'C':1}}
    for _ in range(len(hv)-1):
        N={}
        for s,c in S.items():
            m=Chem.MolFromSmiles(s)
            for a in D:
                if c.get(a,0)>=D[a]:continue
                for at in m.GetAtoms():
                    if at.GetTotalNumHs()<1:continue
                    w=Chem.RWMol(m);j=w.AddAtom(Chem.Atom(a));w.AddBond(at.GetIdx(),j,Chem.BondType.SINGLE)
                    try:Chem.SanitizeMol(w)
                    except:continue
                    N[can(w)]={**c,a:c.get(a,0)+1}
        S=N
    T=set(S)
    for _ in range(u):
        N=set()
        for s in T:
            m=Chem.MolFromSmiles(s);Chem.Kekulize(m,True)
            for x,y in itertools.combinations(m.GetAtoms(),2):
                if x.GetTotalNumHs()<1 or y.GetTotalNumHs()<1:continue
                w=Chem.RWMol(m);b=w.GetBondBetweenAtoms(x.GetIdx(),y.GetIdx())
                if b is None:w.AddBond(x.GetIdx(),y.GetIdx(),Chem.BondType.SINGLE)
                elif b.GetBondType()==Chem.BondType.SINGLE:b.SetBondType(Chem.BondType.DOUBLE)
                elif b.GetBondType()==Chem.BondType.DOUBLE:b.SetBondType(Chem.BondType.TRIPLE)
                else:continue
                for q in w.GetAtoms():q.SetNoImplicit(False);q.SetNumExplicitHs(0)
                try:
                    z=w.GetMol();Chem.SanitizeMol(z);N.add(can(z))
                except:pass
        T=N
    R=[s for s in T if F(Chem.MolFromSmiles(s))==f]
    return R
has=lambda s,*q:all(Chem.MolFromSmiles(s).HasSubstructMatch(Chem.MolFromSmarts(x)) for x in q)
def only(L,q=None,no=None,ring=None):
    o=[]
    for s in L:
        m=Chem.MolFromSmiles(s)
        if q and not has(s,q):continue
        if no and has(s,no):continue
        if ring is not None and bool(m.GetRingInfo().NumRings())!=ring:continue
        o.append(s)
    return o
def ster(L,mir=True):
    # 입체까지: mir=False면 거울상은 하나로
    o=[]
    for s in L:
        seen=set()
        for x in ES(Chem.MolFromSmiles(s)):
            c=can(x);w=Chem.Mol(x)
            for a in w.GetAtoms():
                if a.GetChiralTag()!=Chem.ChiralType.CHI_UNSPECIFIED:a.InvertChirality()
            e=can(Chem.MolFromSmiles(can(w)));c=can(Chem.MolFromSmiles(c))
            if c in seen or not mir and e in seen:continue
            seen.add(c);o.append(c)
    return o
def sub(s,frag,at=None,times=1):
    # s의 H를 frag로 하나씩 바꾼 것 모두. at은 바꿀 수 있는 원자 번호
    T={(can(Chem.MolFromSmiles(s)))};m0=Chem.MolFromSmiles(s);T={s}
    for _ in range(times):
        N=set()
        for x in T:
            m=Chem.MolFromSmiles(x)
            for a in m.GetAtoms():
                if a.GetTotalNumHs()<1 or at and not at(a):continue
                f=Chem.MolFromSmiles(frag);w=Chem.RWMol(Chem.CombineMols(m,f));w.AddBond(a.GetIdx(),m.GetNumAtoms(),Chem.BondType.SINGLE)
                for q in w.GetAtoms():
                    if q.GetIdx()==a.GetIdx():q.SetNoImplicit(False);q.SetNumExplicitHs(0)
                z=w.GetMol();Chem.SanitizeMol(z);N.add(can(z))
        T=N
    return sorted(T)
def dbl(s,ok):
    m=Chem.MolFromSmiles(s);o=set()
    for b in m.GetBonds():
        i,j=b.GetBeginAtomIdx(),b.GetEndAtomIdx()
        if not ok(i,j) or min(m.GetAtomWithIdx(i).GetTotalNumHs(),m.GetAtomWithIdx(j).GetTotalNumHs())<1:continue
        w=Chem.RWMol(m);w.GetBondBetweenAtoms(i,j).SetBondType(Chem.BondType.DOUBLE);z=w.GetMol();Chem.SanitizeMol(z);o.add(can(z))
    return sorted(o)
ch=lambda n,lo,*bag:[[f'n{k}',([['C',n-k]] if n>k else [])+[list(b) for b in bag]] for k in range(n,lo-1,-1)]
AR='[c;H1]'
arC=lambda a:a.GetIsAromatic()
Z={}   # 문제 번호: (시작과 붙일 것, 모든 구조, 안 되는 것을 만들었을 때 할 말)
def put(ids,st,al,no=''):
    for i in ids.split():Z[i]=(st,al,no)
put('03-04 03-20 Visocnt-1',ch(5,3),grow('C5H12'))
put('03-31 Visocnt-0',ch(4,3),grow('C4H10'));put('03-14 Visocnt-2',ch(6,3),grow('C6H14'));put('03-69 Visocnt-9',ch(7,3),grow('C7H16'))
put('03-32 Visocnt-6',ch(2,2,('O',1)),grow('C2H6O'));put('03-33 Visocnt-5',ch(3,2,('O',1)),grow('C3H8O'));put('03-38 Visocnt-12',ch(3,2,('N',1)),grow('C3H9N'))
put('03-13 Visocnt-3',ch(3,3,('Cl',1)),grow('C3H7Cl'));put('03-73 Visocnt-4',ch(4,3,('Cl',1)),grow('C4H9Cl'));put('03-23 03-B3-6b',ch(4,3,('Br',1)),grow('C4H9Br'));put('03-B1-30d',ch(3,3,('Br',1)),grow('C3H7Br'))
put('03-74 03-44 Visocnt-7',ch(4,3,('OH',1)),only(grow('C4H10O'),'[OX2H]'));put('03-B3-6a',ch(3,3,('OH',1)),only(grow('C3H8O'),'[OX2H]'));put('03-B17-38',ch(5,3,('OH',1)),only(grow('C5H12O'),'[OX2H]'))
put('03-B3-30 03-45 03-T002',ch(4,2,('O',1)),grow('C4H10O'));put('03-B1-16b',ch(2,2,('N',1)),grow('C2H7N'))
put('Visocnt-8',ch(3,3,('Cl',2)),grow('C3H6Cl2'));put('Visocnt-10',ch(2,2,('Cl',2)),grow('C2H4Cl2'))
put('03-B1-30e',[['n2',[['O',1],['=',1]]],['C1CO1',[]]],grow('C2H4O'))
put('P05-32',[['n3',[['=O',1]]]],only(grow('C3H6O'),'C=O'))
C4=grow('C4H8');C5=grow('C5H10')
put('03-46 03-B1-55',ch(4,3,('=',1)),only(C4,ring=False));put('03-47 Visocnt-11',ch(4,3,('=',1))+[['r4',[]],['r3',[['C',1]]]],C4)
put('03-B4-27',[['r5',[]],['r4',[['C',1]]],['r3',[['C',2]]]],ster(only(C5,ring=True),False))
put('03-B7-43',ch(5,4,('=',1)),ster(only(C5,ring=False)));put('03-B7-44',[['n6',[['=',1]]]],ster(dbl('CCCCCC',lambda i,j:1)))
CO=only(grow('C5H10O'),'[#6]C(=O)[#6,#1]')
CO=[s for s in grow('C5H10O') if has(s,'[CX3;H1,H2](=O)[#6]') or has(s,'[#6]C(=O)[#6]')]
ket=[s for s in CO if has(s,'[#6]C(=O)[#6]')];ald=[s for s in CO if s not in ket]
put('03-B19-54',ch(5,3,('=O',1)),CO);put('03-B3-31c',ch(5,4,('=O',1)),ket,'C=O가 끝에 있어 aldehyde예요. ketone은 C=O 양옆이 모두 탄소예요.');put('03-B3-31d',ch(5,3,('=O',1)),ald,'C=O 양옆이 모두 탄소라 ketone이에요. aldehyde는 C=O가 끝에 있어요.')
put('03-B20-33a',ch(5,3,('COOH',1)),only(grow('C6H12O2'),'C(=O)[OX2H]'))
put('03-B3-31b',ch(5,3,('NH2',1)),only(grow('C5H13N'),'[NX3H2]'))
put('03-B3-31e',ch(4,3,('=O',1),('Oe',1)),[s for s in grow('C4H8O2') if has(s,'[CX3](=O)[OX2][#6]') and not Chem.MolFromSmiles(s).GetRingInfo().NumRings()],'C=O 바로 옆에 O가 있어야 ester예요.')
put('03-B3-5c',ch(4,2,('SS',1)),only(grow('C4H10S2'),'[#6]SS[#6]'),'S–S 양쪽에 모두 탄소가 있어야 해요.')
put('03-B3-6c',ch(4,3,('=O',1),('Se',1)),only(only(grow('C4H8OS'),'C(=O)S[#6]',ring=False),None),'C=O 바로 옆 결합에 S가 들어가야 thioester예요.')
put('03-B9-2',ch(6,4,('#',1)),only(grow('C6H10'),'C#C',ring=False))
put('10-B3-7',ch(5,3,('X',1)),grow('C5H11Cl'))
# 정해진 분자에서 H 하나를 halogen으로
for i,s,x in[('25-B10-20b','CC1CC1','Cl'),('25-B10-20c','CCCC(C)(C)C','Cl'),('25-B3-34','CC(C)CCC(C)C','Cl'),('25-B6-37b','CCC(C)C','Cl'),('25-B6-37c','CC1CCCC1','Cl'),('25-B6-8','CCCC(C)C','Cl'),('25-B3-33','CCCCC','Br')]:put(i,[[s,[[x,1]]]],sub(s,x))
put('12-B6-38',[['CCC(C)C',[['Cl',1]]]],ster(sub('CCC(C)C','Cl')))
# benzene 고리
R=lambda s,*b:[s,[list(x) for x in b],1]
put('33-B15-20a',[R('c1ccccc1',('NO2',2))],sub('c1ccccc1','[N+](=O)[O-]',arC,2));put('33-B15-20c',[R('Oc1ccccc1',('NO2',3))],sub('Oc1ccccc1','[N+](=O)[O-]',arC,3))
put('33-B15-20b',[R('c1ccccc1',('CH3',2),('Br',1))],sorted({y for x in sub('c1ccccc1','C',arC,2) for y in sub(x,'Br',arC)}))
put('33-B15-21',[['c1ccccc1',[['CH3',1],['Cl',1]]]],sorted(set(sub('Cc1ccccc1','Cl'))));put('33-B15-22',[R('CCc1ccccc1',('Br',1))],sub('CCc1ccccc1','Br',arC))
for i,s in[('33-B16-3a','Cc1ccccc1C'),('33-B16-3b','Cc1cccc(C)c1'),('33-B16-3c','Cc1ccc(C)cc1')]:put(i,[R(s,('Cl',1))],sub(s,'Cl',arC))
put('33-B16-1',[R('Cc1ccccc1',('Br',1))],sub('Cc1ccccc1','Br',arC));put('36-B16-50c',[R('O=C(O)c1ccc([N+](=O)[O-])cc1',('Cl',1))],sub('O=C(O)c1ccc([N+](=O)[O-])cc1','Cl',arC))
# 이미 있는 뼈대에 C=C 놓기
def al(i,s,c,ez,no):
    ok=lambda a,b:c in(a,b);L=dbl(s,ok);put(i,[[s,[['=',1]]]],ster(L) if ez else L,no)
al('15-35','CCCC',1,1,'Br이 있던 탄소와 그 이웃 사이에만 생겨요.');Z['15-35'][0][0][0]='CCCC'
al('15-B8-2','CCCC(C)CC',3,1,'OH가 있던 탄소와 그 이웃 사이에만 생겨요.')
al('16-B6-14','CCCCC',1,0,'H⁺가 붙은 뒤 2번 탄소에 +가 와야 해요.');al('16-B6-15','CC1CCCCC1',1,0,'+가 되는 탄소가 C=C에 들어 있어야 해요.')
al('16-B7-24','CCC(C)CC',2,0,'+가 되는 탄소가 C=C에 들어 있어야 해요.');al('16-B7-25','CCC1CCCC(C)C1',2,0,'Br이 붙을 탄소가 C=C에 들어 있어야 해요.')
# 입체: 중심을 눌러 뒤집음. 거울상을 따로 세지 않는 문제는 mir=0
T={}
def flip(ids,s,mir=1):
    for i in ids.split():T[i]=(s,mir)
flip('12-75','CC(Br)C(Br)C');flip('12-76','CC(Br)C(Cl)C');flip('12-78','CC1CCCC(C)C1');flip('12-B19-53d','O=CC(O)C(O)CO');flip('12-B4-33','CC1CC(C)CC(C)C1',0)
flip('12-B4-46','CC(C)C1CCC(C)CC1O',0);flip('12-B4-56','OC1C(O)C(O)C(O)C(O)C1O',0);flip('12-B5-54 47-N38-6','O=CC(O)C(O)C(O)CO');flip('12-B5-62','OC(=O)C1CCC1C(=O)O');flip('12-B5-71','CC(Br)C(Cl)C(Br)C')
flip('12-96','OC1CCC(C)CC1Br');flip('P12-26','CCC1CCCCC1C');flip('P12-28','CC1CCCC(Br)C1');flip('18-B5-72 19-88','CC1CCC(C)CC1');flip('19-32','OC(=O)C(O)C(O)C(=O)O');flip('19-34','CCC(O)C(O)CC')
flip('19-56','ClC1CC1Cl');flip('19-57','ClC1CC1Br');flip('19-87','CC1CCC(C)C1');flip('20-95','CC(O)CCC=CC');flip('20-B17-40','OCCCCCCCCCC=CC=CCCC');flip('P20-16','CC1CCC1C');flip('31-54','CC1OC1C');flip('47-N25-914','OCC(=O)C(O)C(O)CO')
flip('12-B8-21','OC1CCC(C)C1')
Q={}
r=subprocess.run(['node','-e',"const fs=require('fs');const c={};for(let u=1;u<=55;u++)new Function('window',fs.readFileSync(process.argv[1]+'qb/'+u+'.js','utf8'))(c);const o={};for(const t in c.QBD)for(const x of c.QBD[t])if(x.t==='number'||x.t==='choice')o[x.id]=x.t==='number'?[x.a,x.q]:[x.o[x.a][0],x.q];new Function('window',fs.readFileSync(process.argv[1]+'vb/3.js','utf8'))(c);for(const x of c.VBD[2].isocnt)o[x.id]=[x.a,x.q];process.stdout.write(JSON.stringify(o))",A],capture_output=True,text=True).stdout
Q=json.loads(r);W={'one':1,'two':2,'three':3,'four':4,'five':5}
def num(i):
    a=Q[i][0]
    if isinstance(a,(int,float)):return a
    if i=='03-T002':return 7
    m=re.search(r'; (\d+) total|(?<![\w-])(\d+)',a);n=int(next(x for x in m.groups() if x)) if m else W[a.split(',')[0].split()[0].lower()]
    return n+1 if 'OTHER' in Q[i][1] else n
OUT={};bad=[];S=set()
for i,(st,al,no) in Z.items():
    al=[Chem.MolToSmiles(Chem.MolFromSmiles(x),kekuleSmiles=False) for x in al];k=[]
    for x in al:
        m=Chem.MolFromSmiles(x);Chem.Kekulize(m,True);k.append(Chem.MolToSmiles(m,kekuleSmiles=True))
    if len(set(k))!=len(k) or len(k)!=num(i):bad.append((i,num(i),len(k),k))
    S2=[]
    for s in st:
        b=s[0]
        if not re.fullmatch(r'[nr]\d',b):
            m=Chem.MolFromSmiles(b);Chem.Kekulize(m,True);b=Chem.MolToSmiles(m,kekuleSmiles=True,canonical=False);S.add(b)
        S2.append([b]+s[1:])
    S|=set(k);k.sort(key=lambda s:(s.count('('),s));OUT[i]={'s':S2,'a':k,**({'n':no} if no else {})}
for i,(s,mir) in T.items():
    m=Chem.MolFromSmiles(s);c=[]
    from rdkit.Chem import FindMolChiralCenters
    si=[x for x in Chem.FindPotentialStereo(m)];L=[]
    for x in si:
        if str(x.type)=='Atom_Tetrahedral':L.append(('a',x.centeredOn))
        elif str(x.type)=='Bond_Double':b=m.GetBondWithIdx(x.centeredOn);L.append(('b',x.centeredOn,b.GetBeginAtomIdx(),b.GetEndAtomIdx()))
    M=[];X=[];K=[];ex={};cl={}
    for mask in range(1<<len(L)):
        w=Chem.RWMol(m)
        for j,x in enumerate(L):
            on=mask>>j&1
            if x[0]=='a':w.GetAtomWithIdx(x[1]).SetChiralTag(Chem.ChiralType.CHI_TETRAHEDRAL_CW if on else Chem.ChiralType.CHI_TETRAHEDRAL_CCW)
            else:
                b=w.GetBondWithIdx(x[1]);nb=[[n.GetIdx() for n in w.GetAtomWithIdx(p).GetNeighbors() if n.GetIdx()!=q][0] for p,q in((x[2],x[3]),(x[3],x[2]))];b.SetStereoAtoms(*nb);b.SetStereo(Chem.BondStereo.STEREOTRANS if on else Chem.BondStereo.STEREOCIS)
        z=w.GetMol();sm=Chem.MolToSmiles(z,canonical=False);od=[int(y) for y in re.findall(r'\d+',z.GetProp('_smilesAtomOutputOrder'))];pos0=pos if mask else None;pos={v:u for u,v in enumerate(od)};assert pos0 in(None,pos),i;key=can(Chem.MolFromSmiles(can(z)));v=Chem.Mol(z)
        for a in v.GetAtoms():
            if a.GetChiralTag()!=Chem.ChiralType.CHI_UNSPECIFIED:a.InvertChirality()
        e=can(Chem.MolFromSmiles(can(v)));M.append(sm);X.append(ex.setdefault(key,len(ex)));K.append(cl.setdefault(key if mir else min(key,e),len(cl)))
    if len(cl)!=num(i):bad.append((i,num(i),len(cl)))
    S|=set(M)
    OUT[i]={'m':M,'k':K,**({'x':X} if X!=K else {}),'c':[[pos[v] for v in (x[1:2] if x[0]=='a' else x[2:])] for x in L]}
print('문제',len(OUT),'어긋남',bad)
# 좌표
XY={}
for f,k in(('xy2.js','Object.assign(XY,'),('xy.js','Object.assign(XY,'),('xy0.js','const XY=')):
    s=open(A+f).read();i=s.index(k)+len(k);XY.update(json.JSONDecoder().raw_decode(s[i:])[0])
S={x for x in S if x not in XY};src=open(HERE+'/mkxy.py').read();a=src.index('S|=extra;out={}');b=src.index('print(len(out)');extra=set();b0=bad;exec(src[a:b]);print('새 좌표',len(out),'못 그림',bad)
NX={k:'|'.join([x,','.join(map(str,y)),z]) for k,(x,y,z) in out.items()}
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
open(A+'iso.js','w').write("'use strict';\n// 구조 모아서 세기의 자료(tools/iso.py가 만듦). s 시작 뼈대와 붙일 것, a 모든 구조, n 맞지 않는 구조에 할 말, m 입체를 뒤집은 그림, k 같은 것끼리 묶음, c 뒤집을 자리\nconst ISO="+j(OUT)+";\nObject.assign(XY,"+j(NX)+");\n")
print(os.path.getsize(A+'iso.js'))
