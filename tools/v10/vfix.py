# 만든 변형을 마지막으로 다듬음: 그리기 판에 없는 원소(S, P, I, Si…)를 그려야 하는 문제 빼기, 영어 단수, 이름표
import json,re
n=0;C={};w=0
for i in range(1,47):
    p=f'/home/claude/app/vb/{i}.js';t=open(p).read();j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
    for k in list(D):
        L=[]
        for o in D[k]:
            if o['t']=='draw' and re.search(r'S|P|I|Si|B(?!r)|Mg|Li|Na',re.sub(r'Cl|Br','',o['f']+o['g'])):n+=1;continue
            for f in('q',):
                x=re.sub(r'\b1 bonds\b','1 bond',o[f]);w+=x!=o[f];o[f]=x
            L.append(o)
        D[k]=L;C[k]=len(L)
    open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
p='/home/claude/app/vbn.js';t=open(p).read();j=t.index('{');D,e=json.JSONDecoder().raw_decode(t[j:])
for k in D:D[k][3]=C[k]
open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:]);print('뺌',n,'고침',w,'남음',sum(C.values()),min(C.values()))
