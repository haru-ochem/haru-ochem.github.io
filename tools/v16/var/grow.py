# 변형 문제를 늘림: 유형마다 '같은 작용기 하나만 가진' 새 출발 물질을 찾아 EX에 더함
# 1) 지금 쓰는 출발 물질에서 작용기 묶음을 읽음
# 2) 후보 분자 가운데 같은 묶음이고 반응 자리가 하나뿐인 것만 고름
# 3) 반응 함수를 실제로 돌려 생성물이 나오는 것만 남김
import sys,json,itertools,collections
sys.path.insert(0,'/home/claude/v16/var')
import x2,vlib
from vlib import FAM,M,can,EX,nC
from rdkit import Chem
from r1 import RNA

G={ # 작용기: 알아보는 조각
 'alkene':'[CX3;!$(C=O)]=[CX3]','alkyne':'[CX2]#[CX2]','arene':'c1ccccc1',
 'RBr':'[CX4][Br,I]','RCl':'[CX4][Cl]','ArX':'c[Br,I,Cl,F]',
 'OH':'[CX4][OX2H]','ArOH':'c[OX2H]','ether':'[CX4][OX2][CX4,c]','epox':'C1OC1',
 'ald':'[CX3H1](=O)[#6]','ket':'[#6][CX3](=O)[#6]','acid':'C(=O)[OX2H]',
 'ester':'[CX3](=O)[OX2][#6]','amide':'C(=O)[NX3]','nitrile':'C#N','acyl':'C(=O)[Cl,Br]',
 'anh':'C(=O)OC(=O)','amine':'[NX3;H2,H1,H0;!$(NC=O);!$(N=O);!$([N+])]','nitro':'[N+](=O)[O-]',
 'SH':'[SX2H]','sulfide':'[#6][SX2][#6]','acetal':'[CX4]([OX2][CX4])[OX2][CX4]',
 'ring':'[R]','C=N':'[CX3]=[NX2]','diene':'C=CC=C','enone':'C=CC=O',
}
GM={k:Chem.MolFromSmarts(v) for k,v in G.items()}
def prof(s):
    m=M(s);return frozenset(k for k,q in GM.items() if m.HasSubstructMatch(q))
def cnt(s,k):
    return len(M(s).GetSubstructMatches(GM[k]))

# ── 후보 분자 모음: 뼈대 × 작용기 ──
SK=['CCCC','CCCCC','CCCCCC','CCCCCCC','CCCCCCCC','CC(C)C','CC(C)CC','CCC(C)C','CC(C)(C)C','CC(C)CCC',
    'CCC(C)CC','CC(C)CCCC','CCCC(C)C','CC(C)(C)CC','CCC(CC)CC',
    'C1CC1','C1CCC1','C1CCCC1','C1CCCCC1','C1CCCCCC1','C1CCCCCCC1','CC1CCCCC1','CCC1CCCCC1','C1CCC(C)CC1',
    'CC1CCCC1','C1CC(C)CCC1','CC1(C)CCCCC1',
    'c1ccccc1','Cc1ccccc1','CCc1ccccc1','COc1ccccc1','Clc1ccccc1','Brc1ccccc1','Fc1ccccc1','CC(C)c1ccccc1',
    'Cc1ccc(C)cc1','CC(C)(C)c1ccccc1','CCCc1ccccc1','c1ccc2ccccc2c1','c1ccsc1','c1cc[nH]c1']
def cands():
    L=set()
    # 사슬·고리에 작용기 하나 붙이기
    tails={'Br':'Br','Cl':'Cl','I':'I','O':'O','OC':'OC','C=O':'C=O','C#N':'C#N','N':'N',
           'C(=O)O':'C(=O)O','C(=O)OC':'C(=O)OC','C(=O)N':'C(=O)N','C(=O)Cl':'C(=O)Cl','S':'S','SC':'SC'}
    for sk in SK:
        for t in tails.values():
            for s in (sk+t, sk+'C'+t):
                try:
                    m=Chem.MolFromSmiles(s)
                    if m and 4<=m.GetNumHeavyAtoms()<=14:L.add(Chem.MolToSmiles(m))
                except Exception:pass
    # alkene, alkyne, ketone, aldehyde, 고리 ketone
    for s in ('CCC=C CCCC=C CCCCC=C CC(C)C=C CC(C)CC=C C=CC1CCCCC1 CC=CC CCC=CC CCC=CCC CC(C)=CC '
              'CC(C)=CCC CC=CC(C)C C1=CCCCC1 C1=CCCCCC1 CC1=CCCCC1 C=Cc1ccccc1 CC=Cc1ccccc1 '
              'C#CCCC C#CCCCC CC#CCC CC#CCCC C#CC1CCCCC1 C#Cc1ccccc1 CC#Cc1ccccc1 '
              'CCC(C)=O CCCC(C)=O CC(C)C(C)=O CCCCC(C)=O CC(=O)C1CCCCC1 O=C1CCCCC1 O=C1CCCCCC1 O=C1CCCC1 '
              'CC1CCC(=O)CC1 CCC(=O)c1ccccc1 CC(=O)c1ccc(C)cc1 CC(=O)c1ccc(Cl)cc1 '
              'CCCC=O CCCCC=O CC(C)CC=O CC(C)C=O O=CC1CCCCC1 O=Cc1ccccc1 O=Cc1ccc(C)cc1 O=Cc1ccc(OC)cc1 '
              'CCC(=O)OC CCCC(=O)OC CC(C)C(=O)OCC CCOC(=O)c1ccccc1 COC(=O)C1CCCCC1 '
              'CCCC(=O)O CC(C)CC(=O)O OC(=O)C1CCCCC1 OC(=O)c1ccc(C)cc1 OC(=O)c1ccc(Cl)cc1 '
              'CCCC#N CC(C)CC#N N#CC1CCCCC1 N#Cc1ccc(C)cc1 '
              'CCCCN CC(C)CN NC1CCCCC1 Nc1ccc(C)cc1 Nc1ccc(Cl)cc1 CCNCC CCN(C)C '
              'CCCO CCCCO CC(C)CO CC(O)CC CC(C)(O)CC OC1CCCCC1 OCC1CCCCC1 CC(O)c1ccccc1 OCc1ccc(C)cc1 '
              'CCOCC CCOC(C)C COC1CCCCC1 CCCOC CC1CO1 CCC1CO1 CCCC1CO1 C1OC1c1ccccc1 '
              'CCC(=O)N(C)C CCCC(N)=O CC(C)C(N)=O '
              'CCC(=O)Cl CCCC(=O)Cl CC(C)C(=O)Cl O=C(Cl)c1ccc(C)cc1 '
              'O=[N+]([O-])c1ccc(C)cc1 O=[N+]([O-])c1ccc(Cl)cc1 CCc1ccc([N+](=O)[O-])cc1 '
              'CCCCBr CCCCCBr CC(C)CCBr CC(C)(C)CBr BrCC1CCCCC1 BrCc1ccc(C)cc1 CCC(C)Br CCCC(C)Br '
              'CC(C)CBr CCCCCCBr BrC1CCCCC1 BrC1CCCC1 CCC(Br)CC CC(C)C(C)Br '
              'CCCCCl CC(C)CCl ClC1CCCCC1 CCCCI CC(C)CI ICC1CCCCC1 '
              'C=CC=C CC=CC=C C=CC(C)=CC CC=CC=CC C1=CCC=CC1 '
              'C=CC(C)=O C=CC(=O)c1ccccc1 CC=CC(C)=O CC=CC=O').split():
        try:
            m=Chem.MolFromSmiles(s)
            if m:L.add(Chem.MolToSmiles(m))
        except Exception:pass
    return sorted(L)
CAND=cands()
print('후보 분자',len(CAND))

ALPHA={'abr','halof','lda','caldol','claisen','aldol0','aldol1','enam','gil','meli'}
AL=Chem.MolFromSmarts('[CX3](=O)[CX4;H1,H2,H3]')
def nalpha(s):
    m=M(s);rk=list(Chem.CanonicalRankAtoms(m,breakTies=False))
    return len({rk[x[2]] for x in m.GetSubstructMatches(AL)})

HAL=Chem.MolFromSmarts('[F,Cl,Br,I]')
def hals(s):
    m=M(s);return frozenset(m.GetAtomWithIdx(i[0]).GetSymbol() for i in m.GetSubstructMatches(HAL))

def grow(fam,want):
    a,k=RNA[fam];subs=list(dict.fromkeys(list(a[5])+list(EX.get(fam,[]))))
    fn=a[4]
    if isinstance(fn,str):
        z=fn;fn=lambda S:vlib.rx1(z,S)
    # 지금 쓰는 출발 물질이 모두 가진 작용기 / 하나라도 가진 작용기
    P=[prof(s) for s in subs if Chem.MolFromSmiles(s)]
    if not P:return []
    must=frozenset.intersection(*P)-{'ring'};may=frozenset.union(*P)
    key=[g for g in must if g not in('arene',)]
    nmax={g:min(cnt(s,g) for s in subs) for g in must}
    hok=frozenset().union(*[hals(s) for s in subs]) if subs else frozenset()
    ok=set(can(s) for s in subs);out=[]
    for s in CAND:
        if len(out)>=want:break
        if can(s) in ok:continue
        p=prof(s)
        if not must<=p:continue
        if not (p-{'ring'})<=may:continue
        if any(cnt(s,g)>nmax[g] for g in must):continue
        if not hals(s)<=hok:continue   # 쓰던 것과 다른 할로젠은 반응성이 달라요
        try:x=fn(s)
        except Exception:x=None
        if not x:continue
        if fam in ALPHA and nalpha(s)!=1:continue   # α 자리가 여럿이면 어느 쪽인지 애매해요
        if fam in('e2z','e2h'):   # Zaitsev와 Hofmann이 같은 물질이면 비교가 안 돼요
            o='e2h' if fam=='e2z' else 'e2z'
            try:
                b,_=RNA[o];g2=b[4];y=g2(s) if not isinstance(g2,str) else vlib.rx1(g2,s)
            except Exception:y=None
            if not y or can(y)==can(x):continue
        try:
            if can(x)==can(s) or not Chem.MolFromSmiles(x):continue
        except Exception:continue
        out.append(s);ok.add(can(s))
    return out

if __name__=='__main__':
    R={};tot=0
    for fam in RNA:
        if fam not in FAM:continue
        a,k=RNA[fam];subs=list(dict.fromkeys(list(a[5])+list(EX.get(fam,[]))))
        n=len(subs)
        g=grow(fam,2*n)
        if g:R[fam]=g;tot+=len(g)
        print(fam,n,'→ +',len(g),flush=True)
    json.dump(R,open('/home/claude/v16/var/ex2.json','w'))
    print('유형',len(R),'새 출발 물질',tot)
