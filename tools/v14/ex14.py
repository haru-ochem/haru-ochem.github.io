# 예제(ex.js)를 지금 문제은행에서 다시 만듦. 문제 글, 번역, 풀이, 정답, 보기를 모두 새로 가져옴
import json,re,random
from lib import loadq
Q={o['id']:o for t,L in loadq().items() for o in L}
p='/home/claude/app/ex.js';s=open(p).read();j=s.index('Object.entries(')+15;D,e=json.JSONDecoder().raw_decode(s[j:]);n=0
def num(o):
    u=o.get('u') or '';a=o['a'];a=f'{a:g}' if isinstance(a,float) else str(a)
    return (a+('' if u in('개','%','°','쌍','번','순위','당량') else ' ')+u).strip().replace('-','−')
for k,E in D.items():
    q=Q[E['i']];b=json.dumps(E,ensure_ascii=False);N={'q':q['q'],'ko':q['ko'],'e':q['e'],'i':E['i']}
    if q.get('m') and isinstance(q['m'],str):N['m']=q['m']
    if q.get('k'):N['k']=q['k']
    if q['t']=='choice':
        c=q['o'][q['a']];N['a']=c[0]
        L=[[(x[0] if x[0][0]!='§' else ''),(q['os'][a] or '' if q.get('os') else x[0][1:] if x[0][0]=='§' else ''),int(a==q['a']),x[2]] for a,x in enumerate(q['o'])]
        random.Random(k).shuffle(L);N['o']=L
    else:N['a']=num(q)
    D[k]=N;n+=b!=json.dumps(N,ensure_ascii=False)
open(p,'w').write(s[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j+e:]);print('예제 바뀐 것',n)
