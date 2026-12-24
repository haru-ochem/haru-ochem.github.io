import sys,json,collections
sys.path.append('/home/claude/v10');from ql import load
import x2
from vlib import FAM
C=json.load(open('/home/claude/v10/cards.json'))
print('유형',len(FAM),'문제',sum(len(f.L) for f in FAM.values()))
av=collections.Counter();tp=collections.Counter()
for f in FAM.values():
    for t,c in f.tc:av[t,c]+=len(f.L)
    for t in {t for t,_ in f.tc}:tp[t]+=len(f.L)
for t in range(1,47):
    _,L=load(t);n=collections.Counter(q['c'] for q in L)
    low=[f'{c}:{C[t-1][1][c][0][:14]}({n[c]}→{av[t,c]})' for c in sorted(n) if av[t,c]<max(4,n[c])]
    print(t,C[t-1][0],len(L),'변형',tp[t],'| 모자람',' '.join(low))
