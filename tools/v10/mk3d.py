# 입체 자료 → app/m3d.js. 분자: RDKit MMFF94로 계산한 구조. 회전·고리 뒤집기: 각도를 고정하고 다시 계산. 오비탈: Slater 오비탈의 등치면
import json,math,numpy as np
from rdkit import Chem,RDLogger
from rdkit.Chem import AllChem,rdForceFieldHelpers as FF,rdMolTransforms as MT,rdMolAlign
from scipy.optimize import minimize
RDLogger.DisableLog('rdApp.*')
def build(s,n=30,seed=7):
    m=Chem.AddHs(Chem.MolFromSmiles(s));ids=AllChem.EmbedMultipleConfs(m,n,randomSeed=seed)
    E=[e for _,e in AllChem.MMFFOptimizeMoleculeConfs(m,maxIters=5000)];k=int(np.argmin(E));X=m.GetConformer(k).GetPositions();return m,X
def orient(X,m=None):
    X=X-X.mean(0);u,s,v=np.linalg.svd(X,full_matrices=True);R=v if np.linalg.det(v)>0 else np.diag([1,1,-1])@v;return X@R.T
def pack(m,X,F=None):
    return {'e':[a.GetSymbol() for a in m.GetAtoms()],'x':[int(round(v*100)) for v in np.asarray(X).ravel()],'b':[[b.GetBeginAtomIdx(),b.GetEndAtomIdx(),{1.0:1,2.0:2,3.0:3,1.5:1.5}[b.GetBondTypeAsDouble()]] for b in m.GetBonds()],**({'q':[[a.GetIdx(),a.GetFormalCharge()] for a in m.GetAtoms() if a.GetFormalCharge()]} if any(a.GetFormalCharge() for a in m.GetAtoms()) else {})}
D=lambda X,i,j:np.linalg.norm(X[i]-X[j])*100
def A(X,i,j,k):
    a,b=X[i]-X[j],X[k]-X[j];return math.degrees(math.acos(a@b/np.linalg.norm(a)/np.linalg.norm(b)))
OUT={}
def add(k,s,**o):
    m,X=build(s,**o);OUT[k]=pack(m,orient(X));return m,X
# ── 기본 분자. 실험값과 견줌
chk=[]
def cmp(n,v,ref):chk.append((n,round(v,1),ref,round(v-ref,1)))
m,X=add('CH4','C');cmp('CH4 C–H',D(X,0,1),108.7);cmp('CH4 각',A(X,1,0,2),109.5)
m,X=add('NH3','N');cmp('NH3 N–H',D(X,0,1),101.2);cmp('NH3 각',A(X,1,0,2),106.7)
m,X=add('H2O','O');cmp('H2O O–H',D(X,0,1),95.8);cmp('H2O 각',A(X,1,0,2),104.5)
m,X=add('BF3','FB(F)F')if False else (None,None)
r=1.313;OUT['BF3']={'e':['B','F','F','F'],'x':[int(round(v*100)) for v in np.array([[0,0,0],*[[r*math.cos(t),r*math.sin(t),0] for t in(math.pi/2,math.pi*7/6,math.pi*11/6)]]).ravel()],'b':[[0,1,1],[0,2,1],[0,3,1]]} # 실험값 131.3 pm, 120°
m,X=add('C2H6','CC');cmp('C2H6 C–C',D(X,0,1),153.5)
m,X=add('C2H4','C=C');cmp('C2H4 C=C',D(X,0,1),133.9);cmp('C2H4 HCH',A(X,2,0,3),117.4)
m,X=add('C2H2','C#C');cmp('C2H2 C≡C',D(X,0,1),120.3)
m,X=add('benzene','c1ccccc1');cmp('benzene C–C',D(X,0,1),139.7)
m,X=add('allene','C=C=C');cmp('allene C=C',D(X,0,1),130.8)
m,X=add('CH2O','C=O');cmp('CH2O C=O',D(X,0,1),120.5)
m,X=add('acetic','CC(=O)O');add('acetate','CC(=O)[O-]');add('CO2','O=C=O');add('CH3OH','CO');add('acetamide','CC(=O)N');add('aspirin','CC(=O)Oc1ccccc1C(=O)O');add('caffeine','Cn1cnc2c1c(=O)n(C)c(=O)n2C')
for k,s in {'cis2':'C/C=C\\C','trans2':'C/C=C/C','c3':'C1CC1','c4':'C1CCC1','c5':'C1CCCC1','c6':'C1CCCCC1','cisdec':'[H][C@@]12CCCC[C@]1([H])CCCC2','transdec':'[H][C@@]12CCCC[C@@]1([H])CCCC2','norb':'C1CC2CCC1C2','epox':'C1CO1','cyclohexene':'C1=CCCCC1','glucose':'OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O','butadiene':'C=CC=C','pyridine':'c1ccncc1','pyrrole':'c1cc[nH]c1','ibuprofen':'CC(C)Cc1ccc(cc1)[C@H](C)C(=O)O','morphine':'CN1CC[C@]23[C@@H]4[C@H]1CC5=C2C(=C(C=C5)O)O[C@H]3[C@H](C=C4)O','penicillin':'CC1(C)S[C@@H]2[C@H](NC(=O)Cc3ccccc3)C(=O)N2[C@H]1C(=O)O','biphenyl':'c1ccc(cc1)c1ccccc1','adam':'C1C2CC3CC1CC(C2)C3','cot':'C1=CC=CC=CC=C1','tBuCation':'C[C+](C)C'}.items():add(k,s)
for k,want in(('transdec',180),('cisdec',60)):
    o=OUT[k];X=np.array(o['x']).reshape(-1,3);nb=lambda i:[b if a==i else a for a,b,_ in o['b'] if i in(a,b)];q=[i for i,e in enumerate(o['e']) if e=='C' and sum(o['e'][j]=='C' for j in nb(i))==3];h=[[j for j in nb(i) if o['e'][j]=='H'][0] for i in q]
    b1,b2,b3=X[q[0]]-X[h[0]],X[q[1]]-X[q[0]],X[h[1]]-X[q[1]];n1,n2=np.cross(b1,b2),np.cross(b2,b3);print(k,'H–C–C–H',round(math.degrees(math.acos(n1@n2/np.linalg.norm(n1)/np.linalg.norm(n2)))),want)
m,X=add('c3','C1CC1');cmp('cyclopropane C–C',D(X,0,1),151.0)
# ── 거울상
for k,s in {'chfclbr':('F[C@](Cl)(Br)[H]','F[C@@](Cl)(Br)[H]'),'ala':('N[C@@H](C)C(=O)O','N[C@H](C)C(=O)O'),'but2ol':('CC[C@H](C)O','CC[C@@H](C)O'),'carvone':('CC1=CC[C@H](CC1=O)C(C)=C','CC1=CC[C@@H](CC1=O)C(C)=C'),'lactic':('C[C@H](O)C(=O)O','C[C@@H](O)C(=O)O')}.items():
    m,X=build(s[0]);X=orient(X);a=pack(m,X)
    c=[x[0] for x in Chem.FindMolChiralCenters(m,useLegacyImplementation=False)];lab=dict(Chem.FindMolChiralCenters(m,useLegacyImplementation=False));Y=X*np.array([-1,1,1])
    m2=Chem.Mol(m);cf=m2.GetConformer(0)
    for i in range(m2.GetNumAtoms()):cf.SetAtomPosition(i,Y[i].tolist())
    ctr=c[0];nb=sorted([x.GetIdx() for x in m.GetAtomWithIdx(ctr).GetNeighbors()],key=lambda i:-m.GetAtomWithIdx(i).GetAtomicNum()*100-m.GetAtomWithIdx(i).GetDegree())
    # 중심과 두 기를 맞추면 나머지 둘이 엇갈림
    P=np.array([Y[ctr],Y[nb[0]],Y[nb[1]]]);Q=np.array([X[ctr],X[nb[0]],X[nb[1]]]);pc,qc=P[0],Q[0]
    def frame(o,a,b):
        e1=(a-o)/np.linalg.norm(a-o);t=(b-o);e3=np.cross(e1,t);e3/=np.linalg.norm(e3);return np.array([e1,np.cross(e3,e1),e3])
    # 두 기가 이루는 각의 가운데 방향을 맞춤
    R=frame(*Q).T@frame(*P);Z=(Y-pc)@R.T+qc
    OUT['mir_'+k]={**a,'y':[int(round(v*100)) for v in Y.ravel()],'z':[int(round(v*100)) for v in Z.ravel()],'c':ctr,'rs':[lab[ctr],{'R':'S','S':'R'}[lab[ctr]]],'nb':nb}
# ── 회전: 이면각을 고정하고 나머지를 풀어 줌
def scan(s,d,step=10,ref=None):
    m,X=build(s);FR=[];
    for k in range(0,360,step):
        mm=Chem.Mol(m);cf=mm.GetConformer(0);MT.SetDihedralDeg(cf,*d,float(k));p=FF.MMFFGetMoleculeProperties(mm);f=FF.MMFFGetMoleculeForceField(mm,p,confId=cf.GetId());f.Initialize();f.MMFFAddTorsionConstraint(*d,False,float(k),float(k),1e5);f.Minimize(maxIts=4000);Y=cf.GetPositions()
        # 앞뒤 탄소를 축에 놓고 앞쪽 기를 고정
        o=(Y[d[1]]+Y[d[2]])/2;ax=Y[d[2]]-Y[d[1]];ax/=np.linalg.norm(ax);u=Y[d[0]]-Y[d[1]];u-=u@ax*ax;u/=np.linalg.norm(u);w=np.cross(ax,u);FR.append((Y-o)@np.array([ax,u,w]).T)
    return m,FR
def frames(k,m,FR,**o):OUT[k]={**pack(m,FR[0]),'f':[[int(round(v*100)) for v in F.ravel()] for F in FR],**o};del OUT[k]['x']
m=Chem.AddHs(Chem.MolFromSmiles('CC'));m2,FR=scan('CC',(2,0,1,5));frames('rot_ethane',m2,FR,d=[2,0,1,5])
m2,FR=scan('CCCC',(0,1,2,3));frames('rot_butane',m2,FR,d=[0,1,2,3])
# ── cyclohexane 뒤집기: Cremer–Pople 좌표 (Q=0.57 Å)
def ring(th,ph,Q=.57):
    q2,q3=Q*math.sin(th),Q*math.cos(th);z=np.array([math.sqrt(1/3)*q2*math.cos(ph+4*math.pi*j/6)+math.sqrt(1/6)*q3*(-1)**j for j in range(6)]);p0=np.array([[1.45*math.cos(j*math.pi/3),1.45*math.sin(j*math.pi/3)] for j in range(6)])
    def cost(p):
        P=np.c_[p.reshape(6,2),z];s=0
        for i in range(6):s+=100*(np.linalg.norm(P[i]-P[(i+1)%6])-1.535)**2+8*(np.linalg.norm(P[i]-P[(i+2)%6])-2.52)**2
        return s+.02*((p.reshape(6,2)-p0)**2).sum()
    return np.c_[minimize(cost,p0.ravel(),method='BFGS').x.reshape(6,2),z]
def withH(P,me=None):
    X=[*P];H=[]
    for i in range(6):
        a,b=P[i-1]-P[i],P[(i+1)%6]-P[i];a/=np.linalg.norm(a);b/=np.linalg.norm(b);bis=-(a+b);bis/=np.linalg.norm(bis);n=np.cross(a,b);n/=np.linalg.norm(n);n*=np.sign(n[2]) if abs(n[2])>1e-6 else 1
        for s in(1,-1):
            d=bis*math.cos(math.radians(53.5))+s*n*math.sin(math.radians(53.5));H.append((i,s,d))
    return H
def path():
    L=[]
    for t in np.linspace(0,90,10):L.append((t,30))
    for f in np.linspace(30,90,9)[1:]:L.append((90,f))
    for t in np.linspace(90,180,10)[1:]:L.append((t,90))
    return L
FRc=[];FRm=[]
for t,f in path():
    P=ring(math.radians(t),math.radians(f));H=withH(P);X=[*P,*[P[i]+1.10*d for i,s,d in H]];FRc.append(np.array(X))
    # 0번 탄소의 위쪽 자리에 CH3
    Y=[*P];
    for i,s,d in H:Y.append(P[i]+(1.53 if(i,s)==(0,1) else 1.10)*d)
    ax=H[0][2];c=Y[6];r=P[1]-P[0];r-=r@ax*ax;r/=np.linalg.norm(r);w=np.cross(ax,r)
    for k in range(3):
        a=math.radians(60+120*k);Y.append(c+1.09*(ax*math.cos(math.radians(70.5))+(r*math.cos(a)+w*math.sin(a))*math.sin(math.radians(70.5))))
    FRm.append(np.array(Y))
bonds=[[i,(i+1)%6,1] for i in range(6)]
OUT['flip']={'e':['C']*6+['H']*12,'b':bonds+[[H[0],6+n,1] for n,H in enumerate(withH(ring(0,0)))],'f':[[int(round(v*100)) for v in F.ravel()] for F in FRc],'path':[[round(t),round(f)] for t,f in path()]}
OUT['flipme']={'e':['C']*6+['C']+['H']*11+['H']*3,'b':bonds+[[H[0],6+n,1] for n,H in enumerate(withH(ring(0,0)))]+[[6,18+k,1] for k in range(3)],'f':[[int(round(v*100)) for v in F.ravel()] for F in FRm]}
cmp('chair C–C',D(FRc[0],0,1),153.6);cmp('chair CCC',A(FRc[0],0,1,2),111.4)
# ── SN2: HO⁻ + CH3Br / (S)-2-bromobutane. 결합 길이는 d = d0 − 0.77 ln n, 전이상태에서 n=½
def sn2(groups,N=21):
    F=[];
    for k in range(N):
        t=k/(N-1);s=t*t*(3-2*t);nb=max(1-s,.012);no=max(s,.012);dBr=min(1.94-.77*math.log(nb),4.0);dO=min(1.42-.77*math.log(no),4.0);al=math.radians(108.5+(71.5-108.5)*s) # C–Br와 나머지 기 사이 각
        X=[[0,0,0],[dBr,0,0],[-dO,0,0]];ho=np.array([-dO-.32,.91,0]);X.append(ho.tolist())
        for j,g in enumerate(groups):
            ph=j*2*math.pi/3+.35;u=np.array([math.cos(al),math.sin(al)*math.cos(ph),math.sin(al)*math.sin(ph)]);e1=u;e2=np.array([-math.sin(al),math.cos(al)*math.cos(ph),math.cos(al)*math.sin(ph)]);e3=np.cross(e1,e2)
            for r,b1,b2 in g:X.append((e1*r+e2*b1+e3*b2).tolist())
        F.append(X)
    return F
H1=[(1.09,0,0)]
def me():
    L=[(1.52,0,0)]
    for a in(60,180,300):L.append((1.52+.37,1.03*math.cos(math.radians(a)),1.03*math.sin(math.radians(a))))
    return L
def et():
    L=[(1.52,0,0)];c=1.52+.51
    L+= [(c,1.44,0)]+[(1.52+.37,-.51,.89),(1.52+.37,-.51,-.89)]
    L+= [(c+1.09,1.44+.0,0),(c-.37,1.95,.89),(c-.37,1.95,-.89)]
    return L
F=sn2([H1,H1,H1]);OUT['sn2']={'e':['C','Br','O','H','H','H','H'],'b':[[0,1,'L'],[0,2,'N'],[2,3,1],[0,4,1],[0,5,1],[0,6,1]],'f':[[int(round(v*100)) for v in np.array(X).ravel()] for X in F]}
F=sn2([H1,me(),et()]);OUT['sn2c']={'e':['C','Br','O','H','H','C','H','H','H','C','C','H','H','H','H','H'],'b':[[0,1,'L'],[0,2,'N'],[2,3,1],[0,4,1],[0,5,1],[5,6,1],[5,7,1],[5,8,1],[0,9,1],[9,10,1],[9,11,1],[9,12,1],[10,13,1],[10,14,1],[10,15,1]],'f':[[int(round(v*100)) for v in np.array(X).ravel()] for X in F]}
def rs(F,i):
    X=np.array(F);c=X[0];p=[X[i],X[9],X[5],X[4]];return 'R' if np.dot(np.cross(p[0]-c,p[1]-c),p[2]-c)<0 else 'S'
def rs2(F,i):
    X=np.array(F);a,b,cc=X[i]-X[0],X[9]-X[0],X[5]-X[0];return 'R' if np.dot(a,np.cross(b,cc))>0 else 'S'
# RDKit으로 배치 확인
def chir(F,lg):
    s='CC[CH](C)'+lg;m=Chem.AddHs(Chem.MolFromSmiles(s));from rdkit.Geometry import Point3D
    X=np.array(F);keep={'Br':1,'O':2}[lg];cf=Chem.Conformer(m.GetNumAtoms());order=[10,9,0,5,keep]
    for i,k in enumerate(order):cf.SetAtomPosition(i,X[k].tolist())
    for i in range(5,m.GetNumAtoms()):cf.SetAtomPosition(i,(X[0]+np.random.rand(3)).tolist())
    hs=[a.GetIdx() for a in m.GetAtomWithIdx(2).GetNeighbors() if a.GetSymbol()=='H'];cf.SetAtomPosition(hs[0],X[4].tolist());m.AddConformer(cf);Chem.AssignStereochemistryFrom3D(m);return Chem.FindMolChiralCenters(m,useLegacyImplementation=False)
OUT['sn2c']['rs']=[chir(F[0],'Br')[0][1],chir(F[-1],'O')[0][1]];print('SN2 배치',OUT['sn2c']['rs'])
# ── E2: 2-bromobutane 대신 bromoethane 꼴, anti와 syn 비교는 이면각으로
m2,FR=scan('CCBr',(3,0,1,2),step=10);frames('e2rot',m2,FR,d=[3,0,1,2])
# ── 오비탈: Slater 2s, 2p (C, ζ=1.625), 등치면 0.07
from skimage.measure import marching_cubes
z=1.625
def S2(x,y,zz,c=(0,0,0)):
    r=np.sqrt((x-c[0])**2+(y-c[1])**2+(zz-c[2])**2);return (z**5/(3*math.pi))**.5*r*np.exp(-z*r)
def P2(x,y,zz,d,c=(0,0,0)):
    X,Y,Z=x-c[0],y-c[1],zz-c[2];r=np.sqrt(X*X+Y*Y+Z*Z);return (z**5/math.pi)**.5*(X*d[0]+Y*d[1]+Z*d[2])*np.exp(-z*r)
def H1s(x,y,zz,c):
    r=np.sqrt((x-c[0])**2+(y-c[1])**2+(zz-c[2])**2);return (1.2**3/math.pi)**.5*np.exp(-1.2*r)
B=1.8897
def mesh(f,L=6.0,n=30,iso=.09):
    g=np.linspace(-L,L,n);x,y,zz=np.meshgrid(g,g,g,indexing='ij');v=f(x,y,zz);out=[]
    for s in(1,-1):
        if (s*v).max()<iso:continue
        V,T,_,_=marching_cubes(s*v,iso);V=V*(2*L/(n-1))-L;out.append({'s':s,'v':[int(round(q/B*100)) for q in V.ravel()],'t':T.ravel().tolist()})
    return out
ORB={}
ORB['s']=mesh(lambda x,y,w:S2(x,y,w),L=4.6,n=23);ORB['p']=mesh(lambda x,y,w:P2(x,y,w,(0,1,0)),L=4.4,n=25,iso=.13)
T4=[(1,1,1),(-1,-1,1),(-1,1,-1),(1,-1,-1)];T4=[np.array(t)/3**.5 for t in T4]
hy=lambda d,a:(lambda x,y,w,c=(0,0,0):(S2(x,y,w,c)+a*P2(x,y,w,d,c))/math.sqrt(1+a*a))
ORB['sp3']=[mesh(hy(t,3**.5),L=3.6,n=23,iso=.24) for t in T4]
T3=[np.array([math.cos(a),math.sin(a),0]) for a in(math.pi/2,math.pi*7/6,math.pi*11/6)];ORB['sp2']=[mesh(hy(t,2**.5),L=3.6,n=23,iso=.24) for t in T3]+[mesh(lambda x,y,w:P2(x,y,w,(0,0,1)),L=3.6,n=20,iso=.2)]
ORB['sp']=[mesh(hy(np.array(t),1),L=3.8,n=24,iso=.24) for t in((1,0,0),(-1,0,0))]+[mesh(lambda x,y,w,d=d:P2(x,y,w,d),L=3.6,n=20,iso=.2) for d in((0,1,0),(0,0,1))]
h=1.339/2*B;c1,c2=(-h,0,0),(h,0,0)
ORB['pi']=mesh(lambda x,y,w:(P2(x,y,w,(0,0,1),c1)+P2(x,y,w,(0,0,1),c2))/1.6,L=5.2,n=28,iso=.1);ORB['pis']=mesh(lambda x,y,w:(P2(x,y,w,(0,0,1),c1)-P2(x,y,w,(0,0,1),c2))/1.2,L=5.2,n=28,iso=.1)
h=1.535/2*B;c1,c2=(-h,0,0),(h,0,0);a=hy((1,0,0),3**.5);b=hy((-1,0,0),3**.5)
ORB['sig']=mesh(lambda x,y,w:(a(x,y,w,c1)+b(x,y,w,c2))/1.8,L=4.6,n=27,iso=.17);ORB['sigs']=mesh(lambda x,y,w:(a(x,y,w,c1)-b(x,y,w,c2))/.9,L=5.4,n=30,iso=.17)
R6=[(1.397*B*math.cos(k*math.pi/3),1.397*B*math.sin(k*math.pi/3),0) for k in range(6)];ORB['bz']=mesh(lambda x,y,w:sum(P2(x,y,w,(0,0,1),c) for c in R6)/3.2,L=6.2,n=34,iso=.06)
js="'use strict';\n// 입체 자료. tools/v10/mk3d.py가 만듦. 좌표 단위는 0.01 Å. 분자는 MMFF94, 오비탈은 Slater 오비탈의 등치면\nconst M3D="+json.dumps(OUT,separators=(',',':'),ensure_ascii=False)+';\nconst ORB3='+json.dumps(ORB,separators=(',',':'))+';\n'
open('/home/claude/app/m3d.js','w').write(js);print(len(js)//1024,'KB',len(OUT));[print(*c) for c in chk]
