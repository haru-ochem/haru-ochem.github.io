# 수업마다 핵심 질문과 답(key.txt)을 les.js에 넣음
import json
K={}
for l in open('/home/claude/v22/key.txt').read().strip().split('\n'):
    a,q,b=l.split('|');t,i=map(int,a.split('.'));K[t-1,i]=[q,b]
p='/home/claude/app/les.js';s=open(p).read();j=s.index('const LES=')+10;L,e=json.JSONDecoder().raw_decode(s[j:])
for (t,i),v in K.items():L[t][i]['w']=v
open(p,'w').write(s[:j]+json.dumps(L,ensure_ascii=False,separators=(',',':'))+s[j+e:]);print('넣음',len(K))
