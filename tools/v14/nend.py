# 문장으로 끝나지 않은 풀이·힌트·까닭 찾기
import json,re,sys
def bank(p='/home/claude/app/qb'):
    for t in range(1,47):
        s=open(f'{p}/{t}.js').read();yield t,json.loads(s[s.index('=[')+1:].rstrip().rstrip(';'))
END=re.compile(r'(요|까|다|죠|네|세요)[)\]’”"\']*[.?!]?[)”"\']*$')
def lines(o):
    if o.get('h'):yield 'h',o['h']
    if o.get('k'):yield 'k',o['k']
    for i,x in enumerate(o.get('e') or []):yield f'e{i}',x
    if o['t']=='choice':
        for i,x in enumerate(o['o']):
            if len(x)>2 and x[2]:yield f'w{i}',x[2]
    if isinstance(o.get('y'),dict):
        for k,x in o['y'].items():yield 'y'+k,x
if __name__=='__main__':
    n=N=0;from collections import Counter;C=Counter()
    out=open('/tmp/nend.txt','w')
    for t,L in bank():
        for o in L:
            for k,x in lines(o):
                N+=1
                if not isinstance(x,str):continue
                P=[p for p in re.split(r'(?<=[가-힣)])\. ',x)]
                if any(not END.search(p.strip()) for p in P if re.search('[가-힣]',p)):n+=1;C[t]+=1;out.write(f"{o['id']} {k} {x}\n")
                elif not re.search('[가-힣]',x):C['nk']+=1;out.write(f"{o['id']} {k}* {x}\n")
    print(n,N,C)
