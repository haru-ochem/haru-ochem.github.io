# 유형표(vbn.js)의 다섯째 칸: 문제마다 난이도(1~5)와 푸는 방식(고르기 0, 계산 1, 그리기 2, 짚기 3)을 글자 하나로. 글자 = 'A' + (난이도-1)*4 + 방식
import re,json
from vp import F
p='/home/claude/app/vbn.js';s=open(p).read();i=s.index('const VF=')+9;D,e=json.JSONDecoder().raw_decode(s[i:])
TY={'choice':0,'number':1,'draw':2,'tap':3,'rank':3}
for k in D:
    D[k]=D[k][:4]+[''.join(chr(65+(o['s']-1)*4+TY[o['t']]) for o in F[k])]
    assert len(D[k][4])==D[k][3],(k,D[k][3],len(D[k][4]))
s=s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[i+e:]
s=re.sub(r'^// 변형 문제의 유형:.*',"// 변형 문제의 유형: 이름, 자료가 있는 단원, 쓰이는 [단원, 개념], 문제 수, 문제마다 난이도와 방식(tools/v14/vbi.py). 문제는 vb/번호.js",s,count=1)
open(p,'w').write(s);print(len(D),sum(len(x[4]) for x in D.values()))
