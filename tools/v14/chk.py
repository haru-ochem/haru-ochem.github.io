import pickle,re,collections,difflib
from rdkit import Chem,RDLogger
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
RDLogger.DisableLog('rdApp.*')
Q=pickle.load(open('/tmp/Q.pkl','rb'))
L=[q for u in (Q.values() if isinstance(Q,dict) else Q) for q in (u if isinstance(u,list) else u.values())]
print(len(L),'문제')
def m(s):
    x=Chem.MolFromSmiles(s); return x
def can(s):
    x=m(s); return Chem.MolToSmiles(x) if x else None
def bad(*a):print(*a)
nul=collections.Counter()
for q in L:
    i=q['id'];t=q['t']
    for k in('q','ko','h'):
        if not q.get(k) and not(k=='h' and t=='essay'):nul[k]+=1;bad('빈',k,i)
    if not q.get('e'):bad('빈 풀이',i)
    o=q.get('o') or []
    if t=='choice':
        a=q.get('a');
        if len(o)!=4:bad('보기 수',i,len(o))
        S=[x[0][1:] if x[0].startswith('§') else None for x in o]
        if all(S):
            c=[can(s) for s in S]
            if None in c:bad('구조 못읽음',i,S)
            if len(set(c))!=len(c):bad('같은 구조 보기',i,S)
        if len({x[0].strip().lower() for x in o})!=len(o):bad('같은 글 보기',i)
        for n,x in enumerate(o):
            if n!=a and not x[2]:bad('까닭 없음',i,n)
        os=q.get('os')
        if os:
            c=[can(s) if s else s for s in os]
            if len(os)!=len(o) or len(set(c))!=len(c):bad('os',i,os)
    if t=='draw':
        g=q.get('g');
        if not can(g):bad('과녁',i,g)
        for p in q.get('p') or []:
            if can(p[0])==can(g):bad('함정=과녁',i,p)
            if not can(p[0]):bad('함정 못읽음',i,p)
        if q.get('f') and not can(q['f']):bad('시작',i,q['f'])
    sp=q.get('sp')
    if sp:
        T=q.get('g') if t=='draw' else (o[q['a']][0][1:] if o and o[q['a']][0].startswith('§') else (q.get('os') or [None]*4)[q['a']] if o else None)
        if not T:bad('스펙트럼 답 구조 없음',i,t);continue
        f=CalcMolFormula(m(T))
        if sp.get('f') and sp['f']!=f:bad('분자식',i,sp['f'],f,T)
        x=Chem.AddHs(m(T));nh=sum(a.GetSymbol()=='H' for a in x.GetAtoms())
        if sp.get('h') and sum(r[1] for r in sp['h'])!=nh:bad('H 수',i,sum(r[1] for r in sp['h']),nh,T)
        if sp.get('c'):
            r=len(set(a for a,at in zip(Chem.CanonicalRankAtoms(m(T),breakTies=False),m(T).GetAtoms()) if at.GetSymbol()=='C'))
            if len(sp['c'])!=r:bad('C 신호',i,len(sp['c']),r,T)
print(nul)
