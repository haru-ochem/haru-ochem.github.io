# qbn.js(단계별, 유형별, 원서 장별 문제 수)를 지금 문제은행에서 다시 셈
import sys,json,re,collections
A=(sys.argv[1] if len(sys.argv)>1 else '/home/claude/app').rstrip('/')+'/'
def load():
    o={}
    for t in range(1,56):
        s=open(f'{A}qb/{t}.js').read();o[t]=json.loads(s[s.index(']=')+2:s.rindex(']')+1])
    return o
Q=load();T=sorted(Q);D=lambda x:json.dumps(x,separators=(',',':'))
KT={'prod':lambda o:o.get('rx') and len(o['rx'])<3,'reag':lambda o:o.get('rx') and o['rx'][1]=='?','back':lambda o:o.get('rx') and o['rx'][0]=='?','match':lambda o:o['t']=='match','order':lambda o:o['t']=='order','rank':lambda o:o['t']=='rank','spec':lambda o:bool(o.get('sp')),'ster':lambda o:bool(o.get('m2')) or bool(re.search(r'meso|\(\d[RS]|achiral|resolved',o['q']) and '-T' in o['id'])}
P={t:[o for o in Q[t] if o['t']!='essay'] for t in T}
N=[[sum(o['s']==s for o in P[t]) for s in range(1,7)] for t in T];C=[sorted({o['c'] for o in P[t]}) for t in T]
K={k:{str(t-1):sum(bool(f(o)) for o in P[t]) for t in T if any(f(o) for o in P[t])} for k,f in KT.items()}
B={}
for t in T:
    for o in P[t]:
        if o.get('bk'):c=o['bk'].split('-')[0];B.setdefault(c,collections.Counter())[str(t-1)]+=1
B={c:B[c] for c in sorted(B,key=int)}
p=A+'qbn.js';s=open(p).read();o0=s
for k,v in(('QBN',N),('QBC',C),('QBK',K),('BKN',B)):s=re.sub(rf'(const {k}=).*?;\n',lambda m:m[1]+D(v)+';\n',s+('\n' if not s.endswith('\n') else ''),count=1)
open(p,'w').write(s);print('모두',sum(map(sum,N)),'서술형',sum(o['t']=='essay' for t in T for o in Q[t]),'원서',sum(sum(x.values()) for x in B.values()))
