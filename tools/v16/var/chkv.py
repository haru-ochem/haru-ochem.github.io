# 유형마다 '출발 물질 → 생성물'의 원자 수 차이가 모두 같아야 해요. 다르면 반응이 다르게 일어난 것
import sys,collections,json;sys.path.insert(0,'.')
import x2,vlib
from vlib import FAM,M
from rdkit import Chem
def f(s):
    c=collections.Counter()
    for x in s.split('.'):
        m=M(x)
        for a in m.GetAtoms():c[a.GetSymbol()]+=1;c['H']+=a.GetTotalNumHs()
    return c
bad=[];n=0
for k,fam in FAM.items():
    D=collections.defaultdict(list)
    for q in fam.L:
        rx=q.get('rx')
        if not rx or len(rx)<2 or '?' in rx:continue
        a=rx[0];b=q['o'][q['a']][0][1:] if q['t']=='choice' and q['o'][q['a']][0][0]=='§' else q.get('g')
        if not b:continue
        try:d=f(b);e=f(a)
        except Exception:continue
        key=tuple(sorted((x,d[x]-e[x]) for x in set(d)|set(e) if d[x]-e[x]))
        D[key].append((a,b));n+=1
    if len(D)>1:
        o=sorted(D.items(),key=lambda x:-len(x[1]))
        for key,L in o[1:]:
            if len(L)<=max(1,len(o[0][1])//6):bad.append((k,key,L[:2],len(L),len(o[0][1])))
print('본 변형',n,'튀는 것',len(bad))
for b in bad[:25]:print(b)
