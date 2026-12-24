import json,collections,re,sys
exec(open('/tmp/ext.py').read().split("A=lv(")[0])
import sys
sys.path.insert(0,'/home/claude/v15')
from lib import loadq
B=lv('/home/claude/app')
Q=[(k,q) for k in B for q in B[k]]+[(q['id'],q) for t in loadq().values() for q in t]
n=lambda r:re.sub(r'[\s₂]|,CH2Cl2|\(cat\.\)','',r).replace('⁺','+').lower()
M=collections.defaultdict(set)
for k,q in Q:
    x=q.get('rx')
    if q['t']=='choice' and x and len(x)>=2:
        if len(x)==2:a,r,b=x[0],x[1],q['o'][q['a']][0][1:]
        elif x[1]=='?':a,r,b=x[0],q['o'][q['a']][0],x[2]
        elif x[0]=='?':a,r,b=q['o'][q['a']][0][1:],x[1],x[2]
        else:continue
        M[(a,n(r))].add(b)
    elif q['t']=='draw' and q.get('f') and q.get('x'):M[(q['f'],n(q['x']))].add(q['g'])
# 시약 기본 성질: 자리옮김 없는 삼차 alkene에는 산 수화와 oxymercuration이 같은 답
hit=collections.Counter()
for k,q in Q:
    x=q.get('rx')
    if q['t']!='choice' or not x or len(x)!=3:continue
    for j,o in enumerate(q['o']):
        if j==q['a']:continue
        if x[1]=='?' and x[2] in M.get((x[0],n(o[0])),()):hit[k]+=1;print('시약',k,x[0],q['o'][q['a']][0],'|',o[0],'|',o[2] if len(o)>2 else '')if hit[k]<3 else 0
        if x[0]=='?' and o[0][0]=='§' and x[2] in M.get((o[0][1:],n(x[1])),()):hit[k]+=1;print('출발',k,x,o[0]) if hit[k]<3 else 0
print(hit)
