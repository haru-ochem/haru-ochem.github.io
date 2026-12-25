# 종이에 그린 그림과 견줄 비슷한 그림: 정답마다 자리, 결합, 탄소 수, 입체가 하나씩 다른 분자 셋. 좌표까지 담아 pp/1.js로
import sys,json,re,random
sys.path.insert(0,'/tmp');from ld import load
src=open('/home/claude/haru-ochem.github.io/tools/v14/mkxy.py').read().split("if __name__=='__main__'")[0];sys.argv=['x'];exec(src)
from rdkit import Chem
from rdkit.Chem import Descriptors
RDL=__import__('rdkit').RDLogger;RDL.DisableLog('rdApp.*')
A='/home/claude/app'
def T():
    S={}
    for L in load().values():
        for o in L:
            if o['t']=='draw' and '.' not in o['g'] and not o.get('al'):S[o['g']]=[p[0] for p in o.get('p') or []]
    nm=open(A+'/nm.js').read();i=nm.index('const NMD=')+10;D=json.JSONDecoder().raw_decode(nm[i:])[0]
    for d in D:
        for x in d[7]:S.setdefault(x[0],[x[6][0]] if x[6] else [])
    return S
can=lambda m:Chem.MolToSmiles(m)
def fin(m):
    try:
        m=m.GetMol() if hasattr(m,'GetMol') else m;Chem.SanitizeMol(m);s=can(m)
        if '.' in s:return None
        m=Chem.MolFromSmiles(s)
        if m is None:return None
        for a in m.GetAtoms():
            if sum(b.GetBondTypeAsDouble()==2 for b in a.GetBonds())>1 and a.GetSymbol()=='C':return None
            if a.GetNumRadicalElectrons():return None
        for p in('[OX2H][CX3]=[CX3]','[#7][CX3]=[CX3]','[OX2][OX2]','[CX4]([OX2H])[OX2H]','[r3,r4]=,#[r3,r4]','[#7][F,Cl,Br,I]','[OX2][F,Cl,Br,I]','[r]#[r]'):
            if m.HasSubstructMatch(Chem.MolFromSmarts(p)):return None
        return s
    except Exception:return None
def moves(m):
    out=[]
    for b in m.GetBonds():
        if b.IsInRing() or b.GetBondTypeAsDouble()!=1:continue
        for a,c in((b.GetBeginAtom(),b.GetEndAtom()),(b.GetEndAtom(),b.GetBeginAtom())):
            f=Chem.FragmentOnBonds(m,[b.GetIdx()],addDummies=False);fr=Chem.GetMolFrags(f);mine=next(x for x in fr if c.GetIdx() in x)
            if len(mine)>m.GetNumAtoms()/2 or len(fr)<2:continue
            for n in a.GetNeighbors():
                if n.GetIdx()==c.GetIdx() or n.GetSymbol()!='C' or n.GetTotalNumHs()<1:continue
                w=Chem.RWMol(m);w.RemoveBond(a.GetIdx(),c.GetIdx());w.AddBond(n.GetIdx(),c.GetIdx(),Chem.BondType.SINGLE)
                for x in w.GetAtoms():x.SetChiralTag(Chem.ChiralType.CHI_UNSPECIFIED);x.SetNoImplicit(False) if not x.GetFormalCharge() else None
                s=fin(w)
                if s:out.append((s,'자리'))
    return out
def bonds(m):
    out=[]
    for b in m.GetBonds():
        a,c=b.GetBeginAtom(),b.GetEndAtom()
        if b.GetIsAromatic():continue
        o=b.GetBondTypeAsDouble()
        if o==2 and a.GetSymbol()==c.GetSymbol()=='C':
            for x,y in((a,c),(c,a)):
                for n in x.GetNeighbors():
                    bn=m.GetBondBetweenAtoms(x.GetIdx(),n.GetIdx())
                    if n.GetIdx()!=y.GetIdx() and n.GetSymbol()=='C' and n.GetTotalNumHs()>0 and bn.GetBondTypeAsDouble()==1 and not n.GetIsAromatic():
                        w=Chem.RWMol(m);w.GetBondBetweenAtoms(a.GetIdx(),c.GetIdx()).SetBondType(Chem.BondType.SINGLE);w.GetBondBetweenAtoms(x.GetIdx(),n.GetIdx()).SetBondType(Chem.BondType.DOUBLE);[z.SetStereo(Chem.BondStereo.STEREONONE) for z in w.GetBonds()];s=fin(w);s and out.append((s,'결합'))
        if o in(2,3):
            w=Chem.RWMol(m);w.GetBondBetweenAtoms(a.GetIdx(),c.GetIdx()).SetBondType({2:Chem.BondType.SINGLE,3:Chem.BondType.DOUBLE}[int(o)]);[z.SetStereo(Chem.BondStereo.STEREONONE) for z in w.GetBonds()];s=fin(w);s and out.append((s,'결합'))
        elif o==1 and a.GetSymbol()==c.GetSymbol()=='C' and a.GetTotalNumHs() and c.GetTotalNumHs() and not b.IsInRing():
            w=Chem.RWMol(m);w.GetBondBetweenAtoms(a.GetIdx(),c.GetIdx()).SetBondType(Chem.BondType.DOUBLE);s=fin(w);s and out.append((s,'결합'))
    return out
def length(m):
    out=[]
    for a in m.GetAtoms():
        if a.GetSymbol()=='C' and a.GetDegree()==1 and a.GetTotalNumHs()==3 and m.GetNumAtoms()>3:
            w=Chem.RWMol(m);w.RemoveAtom(a.GetIdx());s=fin(w);s and out.append((s,'탄소 수'))
            w=Chem.RWMol(m);i=w.AddAtom(Chem.Atom(6));w.AddBond(a.GetIdx(),i,Chem.BondType.SINGLE);s=fin(w);s and out.append((s,'탄소 수'))
        elif a.GetSymbol()=='C' and a.GetTotalNumHs()>0:
            w=Chem.RWMol(m);i=w.AddAtom(Chem.Atom(6));w.AddBond(a.GetIdx(),i,Chem.BondType.SINGLE);s=fin(w);s and out.append((s,'탄소 수'))
    return out
def ster(m):
    out=[]
    from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers
    if any(a.GetChiralTag()!=Chem.ChiralType.CHI_UNSPECIFIED for a in m.GetAtoms()) or any(b.GetStereo()>1 for b in m.GetBonds()):
        n=Chem.Mol(m);Chem.RemoveStereochemistry(n)
        for x in EnumerateStereoisomers(n):
            out.append((Chem.MolToSmiles(x),'입체'))
    return out
out={};need=set();few=[]
for s,tr in T().items():
    m=Chem.MolFromSmiles(s)
    if m is None:few.append(s);continue
    me=can(m);r=random.Random(s);pk=[];seen={me};flat=Chem.MolToSmiles(m,isomericSmiles=False)
    def take(L,n):
        L=sorted(set(L));r.shuffle(L);k=0
        for x,w in L:
            if len(pk)>=3 or k>=n:break
            if x in seen:continue
            # 입체를 정하지 않은 같은 분자는 헷갈리는 보기가 못 됨
            if w!='입체' and Chem.MolToSmiles(Chem.MolFromSmiles(x),isomericSmiles=False)==flat:continue
            seen.add(x);pk.append([x,w]);k+=1
    st=ster(m);take(st,3 if st else 0);take(moves(m),2);take(bonds(m),1);take(length(m),1);take(moves(m),3);take(length(m),3);take(bonds(m),3)
    if len(pk)<2:few.append(s);continue
    out[s]=pk;need|={x for x,_ in pk}
XYs=open(A+'/xy.js').read()+open(A+'/xy2.js').read()+open(A+'/xy0.js').read()
new=[x for x in sorted(need) if json.dumps(x)+':' not in XYs]
co=ns['run'](new);bad=[x for x in new if x not in co]
for s in list(out):
    out[s]=[p for p in out[s] if p[0] not in bad]
    if len(out[s])<2:del out[s];few.append(s)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
open(A+'/pp/1.js','w').write("'use strict';\n// 종이에 그린 뒤 견줄 비슷한 그림과 그 좌표. tools/v38/ppx.py가 만듦\nwindow.PPX="+J(out)+";\nfor(const[k,v]of Object.entries("+J(co)+"))if(!Object.hasOwn(XY,k))XY[k]=v;\n")
print('정답',len(out),'못 만듦',len(few),few[:12],'새 그림',len(co),'좌표 못 만듦',len(bad));import collections;print(collections.Counter(w for v in out.values() for _,w in v),collections.Counter(len(v) for v in out.values()))
