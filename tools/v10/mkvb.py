# 변형 문제의 구조식 좌표를 vb/단원.js에 붙임. 이미 xy.js에 있는 것은 뺌
import json,re,os,io,contextlib
import mk2d
XY=json.loads(re.search(r'const XY=(\{.*\});',open('/home/claude/app/xy.js').read()).group(1))
def codes(q):
    for x in [q.get('m'),*(q.get('m2') or []),*[r for i,r in enumerate(q.get('rx') or []) if i%2==0],q.get('f'),q.get('g'),*[o[0][1:] for o in (q.get('o') or []) if isinstance(o,list) and o[0][0]=='§'],*[p[0] for p in q.get('p') or []]]:
        if x and x!='?':
            yield from x.split('.')
if __name__=='__main__':
    T={};A=set()
    for t in range(1,47):
        s=open(f'/home/claude/app/vb/{t}.js').read().split('\n;(')[0];i=s.index(']=')+2;d=json.loads(s[i:].rstrip().rstrip(';'));T[t]=(s.rstrip(),{c for L in d.values() for q in L for c in codes(q)});A|=T[t][1]
    new=sorted(x for x in A if x not in XY);O=mk2d.run(new);miss=[x for x in new if x not in O];print('구조',len(A),'새로',len(new),'못 만듦',miss[:10])
    json.dump(sorted(A|set(XY)),open('all_smi.json','w'))
    for t,(s,c) in T.items():
        x={k:O[k] for k in sorted(c) if k in O};open(f'/home/claude/app/vb/{t}.js','w').write(s+'\n;(window.XYV??=[]).push('+json.dumps(x,separators=(',',':'))+');\n')
