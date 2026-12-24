import sys,json,re,collections
sys.path.insert(0,'/home/claude/v15')
from lib import loadq,saveq
Q=loadq()
new=json.load(open('/tmp/out.json'))
# 1) 이미 들어간 -B 문제는 모두 지우고 새로 넣음(여러 번 돌려도 같은 결과)
for t in Q:Q[t]=[o for o in Q[t] if '-B' not in o['id']]
# 2) 늦게 배우는 말이 든 문제는 그 단원을 배운 뒤에 나오게 N을 붙임
gu=json.load(open('/tmp/gu.json'))
W=re.compile(r"[A-Za-z][A-Za-z0-9'\u2019\-]*")
late=0
for q in new:
    t=int(q['id'][:2])-1
    txt=[q.get('q',''),q.get('h','')]+[o[0] for o in q.get('o',[])]+list(q.get('e',[]))+list(q.get('rx',[]) or [])
    mx=-1
    for s in txt:
        for w in W.findall(str(s)):
            u=gu.get(w.lower())
            if u is not None and u>mx:mx=u
    if mx>t:q['N']=max(mx,q.get('N',-1));late+=1
    Q.setdefault(t,[]).append(q)
print('늦은 말 때문에 미룬 문제',late)
for t in Q:Q[t].sort(key=lambda o:(o['s'],o['c'],o['id']))
saveq(Q)
print('단원별 수',{t+1:len(Q[t]) for t in sorted(Q)})
print('모두',sum(len(v) for v in Q.values()))
