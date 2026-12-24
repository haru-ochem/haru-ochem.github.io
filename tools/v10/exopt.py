# 예제 쪽에 문제은행의 보기를 붙임(골라 보고 풀이를 열 수 있게). 다시 돌려도 같은 결과
import json,re,random
Q={}
for i in range(1,47):
    t=open(f'/home/claude/app/qb/{i}.js').read();j=t.index(']=')+2
    for o in json.JSONDecoder().raw_decode(t[j:])[0]:Q[o['id']]=o
p='/home/claude/app/ex.js';s=open(p).read();j=s.index('Object.entries(')+15;D,e=json.JSONDecoder().raw_decode(s[j:]);n=0
for k,E in D.items():
    q=Q.get(E['i']);E.pop('o',None);E.pop('v',None)
    if q:
        for a in('ko','e','k'):
            if q.get(a):E[a]=q[a]
    if not q or q['t']!='choice':continue
    L=[[(x[0] if x[0][0]!='§' else ''),(q['os'][a] if q.get('os') else x[0][1:] if x[0][0]=='§' else ''),int(a==q['a']),x[2]] for a,x in enumerate(q['o'])]
    random.Random(k).shuffle(L);E['o']=L;n+=1
open(p,'w').write(s[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j+e:]);print(n)
