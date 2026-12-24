# 새 단원의 개념마다 예제 하나: 문제은행에서 그 개념의 쉬운 문제를 골라 붙임
import json,re,random,sys
sys.path.insert(0,'/tmp')
from ld import load
Q=load();p='/home/claude/app/ex.js';s=open(p).read();j=s.index('Object.entries(')+15;D,e=json.JSONDecoder().raw_decode(s[j:])
AD={'10-9','18-9','24-8','27-7','34-9','34-10','35-10','45-10','45-11'}
for k in list(D):
    if int(k.split('-')[0])>=46 or k in AD:del D[k]
def num(o):
    u=o.get('u') or '';a=o['a'];a=f'{a:g}' if isinstance(a,float) else str(a)
    return (a+('' if u in('개','%','°','쌍','번','순위','당량') else ' ')+u).strip().replace('-','−')
n=0
for t in[11,19,25,28,35,36,46]+list(range(47,56)):
    cs=sorted({o['c'] for o in Q[t]})
    for c in cs:
        if t<47 and f'{t-1}-{c}' not in AD:continue
        L=[o for o in Q[t] if o['c']==c and o['t'] in('choice','number') and 'U' not in o and 'N' not in o and (o['t']!='choice' or o['o'][o['a']][0][0]!='§') and len(o['e'])>=2 and len(o['q'])<230]
        L.sort(key=lambda o:({3:0,4:1,2:2,5:3,6:4,1:5}[o['s']],o['t']!='choice',o['id']))
        if not L:continue
        o=L[0];N={'q':o['q'],'ko':o['ko'],'e':o['e'],'i':o['id']}
        if isinstance(o.get('m'),str):N['m']=o['m']
        if o['t']=='choice':
            N['a']=o['o'][o['a']][0];X=[[(x[0] if x[0][0]!='§' else ''),(x[0][1:] if x[0][0]=='§' else ''),int(a==o['a']),x[2]] for a,x in enumerate(o['o'])];random.Random(f'{t-1}-{c}').shuffle(X);N['o']=X
        else:N['a']=num(o)
        D[f'{t-1}-{c}']=N;n+=1
open(p,'w').write(s[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j+e:]);print('새 예제',n,'모두',len(D))
