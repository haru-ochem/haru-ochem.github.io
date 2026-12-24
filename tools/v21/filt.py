import json,re,collections,random,sys
from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
E=json.load(open('/tmp/extra.json'))
P=lambda s:Chem.MolFromSmarts(s)
BAD={'고리 7이상':'[r7,r8,r9,r10,r12]','pyrrole류':'[nH]','고리 가지 둘(입체 애매)':'[CX4;R;!$([CX4;R]([#6;!R])([#6;!R]))]([!#1;!R])@[CX4;R]([!#1;!R])','neopentyl':'[CX4H2;!R]([F,Cl,Br,I,$([OX2H]),$([OX2]S)])C([CH3])([CH3])[CH3]','t-Bu ortho':'[CX4]([CH3])([CH3])([CH3])c(:c[!#1;!a]):c'}
BAD={k:P(v) for k,v in BAD.items()}
ringsub=P('[CX4;R]([!#1;!R])')
def ok1(s):
    m=Chem.MolFromSmiles(s)
    if m is None:return 'x'
    if m.GetNumHeavyAtoms()>13:return '큼'
    for k,p in BAD.items():
        if m.HasSubstructMatch(p):return k
    # 지방족 고리에 가지 달린 탄소가 둘 이상이면 입체가 정해지지 않음
    for r in m.GetRingInfo().AtomRings():
        if any(m.GetAtomWithIdx(i).GetIsAromatic() for i in r):continue
        sub=[i for i in r if m.GetAtomWithIdx(i).GetHybridization()==Chem.HybridizationType.SP3 and any(n.GetIdx() not in r for n in m.GetAtomWithIdx(i).GetNeighbors())]
        if len(sub)>1 and '@' not in s:return '입체 애매'
    # 벤젠 고리의 가지: 큰 알킬이 ortho면 제외, 가지 셋 이상 제외
    for r in m.GetRingInfo().AtomRings():
        if len(r)==6 and all(m.GetAtomWithIdx(i).GetIsAromatic() for i in r):
            S=[(k,[n for n in m.GetAtomWithIdx(i).GetNeighbors() if n.GetIdx() not in r]) for k,i in enumerate(r)];S=[k for k,x in S if x]
            if len(S)>2:return '가지 셋'
    if m.HasSubstructMatch(P('c([CX4;!H3;!$([CX4][O,N,F,Cl,Br,I,S]);!$([CX4]C(=O));!$([CX4]C#N);!$([CX4][CX4H2][O,N,Cl,Br,I])]):c([!#1;!$([F,Cl,Br])])')):return '큰 ortho'
    return ''
NO2=P('[N+](=O)[O-]');ARX=P('c[Br,I]')
C=collections.Counter();R={}
for k in E:
    for q in E[k]:
        S=set()
        for f in('m','f','g'):
            if q.get(f):S|=set(q[f].split('.'))
        for x in q.get('rx') or []:
            if Chem.MolFromSmiles(x) and re.fullmatch(r'[A-Za-z0-9@\[\]()=#+\\/.-]+',x) and not re.fullmatch(r'(HBr|HI|HCl|Br2|H2|PBr3|SOCl2|PCC|NBS)',x):S|=set(x.split('.'))
        for o in q.get('o') or []:
            t=o[0] if isinstance(o,list) else o
            if t[0]=='§':S|=set(t[1:].split('.'))
        for f in q.get('m2') or []:S|=set(f.split('.'))
        S={s for s in S if s and s!='?'}
        why=next((w for w in map(ok1,S) if w),'')
        rg=' '.join(q.get('rx') or [])+' '+str(q.get('x') or '')
        ms=[m for m in map(Chem.MolFromSmiles,S) if m]
        if not why and re.search('LiAlH4|DIBAL|Mg|CuLi|H2, Pd|N2H4|Li,|NaBH3CN',rg) and any(m.HasSubstructMatch(NO2) for m in ms):why='nitro 안 맞음'
        if not why and re.search('Mg,|H2, Pd|Li,|CuLi',rg) and k!='mgx' and any(m.HasSubstructMatch(ARX) for m in ms):why='aryl Br 안 맞음'
        C[why or 'ok']+=1
        if not why:R.setdefault(k,[]).append(q)
print(C);print({k:len(v) for k,v in R.items()})
json.dump(R,open('/tmp/extra2.json','w'),ensure_ascii=False)
