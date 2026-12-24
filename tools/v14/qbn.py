import sys,re,json
from lib import *
a=sys.argv[1]
Q=loadq(a);L=[[sum(1 for q in Q[t] if q['s']==s and q['t']!='essay') for s in range(1,7)] for t in range(46)]
p=a+'/qbn.js';s=open(p).read();old=json.loads(re.search(r'QBN=(\[\[.*?\]\])',s).group(1))
print(old==L,sum(map(sum,old)),sum(map(sum,L)))
if len(sys.argv)>2:open(p,'w').write(s.replace(json.dumps(old,separators=(',',':')),json.dumps(L,separators=(',',':'))))
KT={'prod':lambda o:o.get('rx') and len(o['rx'])<3,'reag':lambda o:o.get('rx') and o['rx'][1]=='?','back':lambda o:o.get('rx') and o['rx'][0]=='?','match':lambda o:o['t']=='match','order':lambda o:o['t']=='order','rank':lambda o:o['t']=='rank','spec':lambda o:bool(o.get('sp')),'ster':lambda o:bool(o.get('m2')) or bool(re.search(r'meso|\(\d[RS]|achiral|resolved',o['q']) and '-T' in o['id'])}
K={k:{str(t):sum(bool(f(o)) for o in Q[t] if o['t']!='essay') for t in range(46) if any(f(o) for o in Q[t] if o['t']!='essay')} for k,f in KT.items()}
C=[sorted({o['c'] for o in Q[t] if o['t']!='essay'}) for t in range(46)]
s=open(p).read()
ok=json.loads(re.search(r'QBK=(\{.*\})',s).group(1));oc=json.loads(re.search(r'QBC=(\[\[.*?\]\])',s).group(1))
print('QBK',ok==K,'QBC',oc==C)
if len(sys.argv)>2:
    s=re.sub(r'QBK=\{.*\}','QBK='+json.dumps(K,separators=(',',':')),s);s=re.sub(r'QBC=\[\[.*?\]\]','QBC='+json.dumps(C,separators=(',',':')),s);open(p,'w').write(s)
