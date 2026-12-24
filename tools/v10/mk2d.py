# 앱에 나오는 모든 구조식의 그림 좌표 → app/xy.js. 결합 길이는 모두 30으로 맞춤
import json,re,math,sys
from rdkit import Chem,RDLogger
from rdkit.Chem import rdDepictor
from rdkit.Geometry import Point3D
RDLogger.DisableLog('rdApp.*')
src=open('/home/claude/app_v24/db.js').read()
XYK=json.loads(re.search(r'const XYK=(\[.*?\]);\n',src).group(1))
Q=json.loads(re.search(r'const XYQ=(\{.*\});',open('/home/claude/app/qxy.js').read()).group(1)) if __import__('os').path.exists('/home/claude/app/qxy.js') else json.load(open('xyq_keys.json'))
codes=json.load(open('/tmp/codes.json')) if __import__('os').path.exists('/tmp/codes.json') else json.load(open('codes.json'))
extra=open('extra.smi').read().split('\n') if __import__('os').path.exists('extra.smi') else []
keys=list(dict.fromkeys([*XYK,*Q,*[c for c in codes if '[H]' not in c],*[e.strip() for e in extra if e.strip()]]))
json.dump(list(Q),open('xyq_keys.json','w'));json.dump(codes,open('codes.json','w'))
def rot(P,a):c,s=math.cos(a),math.sin(a);return[(x*c-y*s,x*s+y*c) for x,y in P]
def lay(m):
    ri=m.GetRingInfo();bridged=any(ri.NumBondRings(b.GetIdx())>1 for b in m.GetBonds()) and any(len(set(a)&set(b))>2 for i,a in enumerate(ri.AtomRings()) for b in ri.AtomRings()[i+1:]);big=any(len(r)>8 for r in ri.AtomRings())
    rdDepictor.SetPreferCoordGen(bridged or big);rdDepictor.Compute2DCoords(m,canonOrient=True)
    c=m.GetConformer();P=[(c.GetAtomPosition(i).x,c.GetAtomPosition(i).y) for i in range(m.GetNumAtoms())]
    # 겹침이 있으면 다른 방식으로
    def clash(P):return min([math.dist(P[i],P[j]) for i in range(len(P)) for j in range(i)] or [9])
    if clash(P)<.75:
        rdDepictor.SetPreferCoordGen(not(bridged or big));rdDepictor.Compute2DCoords(m);c=m.GetConformer();R=[(c.GetAtomPosition(i).x,c.GetAtomPosition(i).y) for i in range(m.GetNumAtoms())]
        if clash(R)>clash(P):P=R
    return P,bridged
def score(P,m):
    X=[p[0] for p in P];Y=[p[1] for p in P];w=max(X)-min(X);h=max(Y)-min(Y);s=0
    # 가로로 눕고, 결합이 30° 눈금에 맞고, C=O는 위로
    s+=h*1.0-w*.35
    for b in m.GetBonds():
        a=math.degrees(math.atan2(P[b.GetEndAtomIdx()][1]-P[b.GetBeginAtomIdx()][1],P[b.GetEndAtomIdx()][0]-P[b.GetBeginAtomIdx()][0]))%30;s+=min(a,30-a)*.03
        i,j=b.GetBeginAtom(),b.GetEndAtom()
        for u,v in((i,j),(j,i)):
            if u.GetSymbol() in'ON' and u.GetDegree()==1 and v.GetDegree()>=3:s-=(P[u.GetIdx()][1]-P[v.GetIdx()][1])*(.45 if b.GetBondTypeAsDouble()==2 else .02)
    n=len(P);cx=sum(X)/n;s+=(X[0]-cx)*.09
    for a in m.GetAtoms():
        N=[x.GetIdx() for x in a.GetNeighbors()]
        if len(N)==4 and sum(m.GetAtomWithIdx(i).GetDegree()==1 for i in N)>=3 and not a.IsInRing():
            for i in N:
                t=math.degrees(math.atan2(P[i][1]-P[a.GetIdx()][1],P[i][0]-P[a.GetIdx()][0]))%90;s+=min(t,90-t)*.02
    return s
def run(keys):
    global OUT,bad,BR
    OUT={};bad=[];BR=[]
    for s in keys:
        two=s.endswith('~2');s0=s;s=s[:-2] if two else s
        m=Chem.MolFromSmiles(s) if '.' not in s else None
        s=s0
        if m is None:bad.append(s);continue
        try:Chem.Kekulize(m,clearAromaticFlags=True)
        except Exception:bad.append(s);continue
        n=m.GetNumAtoms();P,br=lay(m)
        if br:BR.append(s)
        L=[math.dist(P[b.GetBeginAtomIdx()],P[b.GetEndAtomIdx()]) for b in m.GetBonds()];d=sorted(L)[len(L)//2] if L else 1.5
        P=[(x/d,y/d) for x,y in P]
        if n==2:P=[(0,0),(1,0)]
        elif n>2 and not br:
            best=None
            for f in(1,-1):
                for k in range(12):
                    R=rot([(x*f,y) for x,y in P],k*math.pi/6);v=score(R,m)
                    if best is None or v<best[0]-1e-6:best=(v,R)
            P=best[1]
        elif br:
            best=None
            for f in(1,-1):
                for g in(1,-1):
                    R=[(x*f,y*g) for x,y in P];v=score(R,m)
                    if best is None or v<best[0]-1e-6:best=(v,R)
            P=best[1]
        if two:P=[(-x,y) if n<9 else (x,-y) for x,y in P]
        c=m.GetConformer()
        for i,(x,y) in enumerate(P):c.SetAtomPosition(i,Point3D(x*1.5,y*1.5,0))
        Chem.WedgeMolBonds(m,c);at=[];xy=[];bs=[]
        # 쐐기가 정말 같은 분자를 뜻하는지 되읽어 확인
        for a in m.GetAtoms():
            h=a.GetTotalNumHs();q=a.GetFormalCharge();e='D' if a.GetIsotope()==2 and a.GetSymbol()=='H' else a.GetSymbol()
            at.append(e+(str(h) if h else '')+('+' if q>0 else '-' if q<0 else '')+('.' if a.GetNumRadicalElectrons() else ''));p=P[a.GetIdx()];xy+=[round(p[0]*30),round(-p[1]*30)]
        for x in m.GetBonds():
            o={1:'-',2:'=',3:'#'}[int(x.GetBondTypeAsDouble())];w=x.GetBondDir()
            if w==Chem.BondDir.BEGINWEDGE:o='^'
            elif w==Chem.BondDir.BEGINDASH:o='v'
            bs.append(f'{x.GetBeginAtomIdx()}{o}{x.GetEndAtomIdx()}')
        OUT[s]='|'.join([' '.join(at),','.join(map(str,xy)),' '.join(bs)])
        if '@' in s or '/' in s or '\\' in s:
            z=Chem.MolFromMolBlock(Chem.MolToMolBlock(m))
            if z is None or Chem.MolToSmiles(z)!=Chem.MolToSmiles(Chem.MolFromSmiles(s.replace('~2',''))):print('입체 다름',s,z and Chem.MolToSmiles(z))

    return OUT
if __name__=='__main__':
    run(keys)
    js="'use strict';\n// 구조식 그림 좌표. tools/v10/mk2d.py가 만듦(RDKit). 원자|좌표|결합, 결합 길이 30\nconst XY="+json.dumps(OUT,separators=(',',':'))+';\n'
    open('/home/claude/app/xy.js','w').write(js);B2=[b for b in bad if '.' not in b];print(len(OUT),'못 만듦',len(bad),len(B2),B2[:60],'다리 고리',len(BR),BR[:8],len(js)//1024,'KB')
