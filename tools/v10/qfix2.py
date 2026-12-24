import sys,re;sys.path.insert(0,'/tmp')
from ql import *
n=0
def f(s):
    a=s
    s=re.sub(r'([개회쌍종])!(?=\s|$)',r'\1예요.',s);s=re.sub(r'(?<=[가-힣\)°0-9A-Za-z])!+(?=[\s)]|$)','.',s);s=s.replace('..','.').replace('.)',')')
    s=re.sub(r' 풀이를 시작할 때, ','에서 ',s)
    m=re.match(r'구조 이성질체 = 분자식 동일 \+ 연결 순서 다름 \((.+?) \((.+)\)\)예요\.?$',s)
    if m:s=f'구조 이성질체는 분자식이 같고 이어진 순서가 달라요. 여기서는 {m[1]}예요. {m[2].strip()}.' if '아님' not in m[1] else f'구조 이성질체는 분자식이 같아야 해요. 여기서는 {m[2]}, 이성질체가 아니에요.'
    return s
for t in range(1,47):
    h,L=load(t)
    for o in L:
        if o['t']=='essay':continue
        b=json.dumps(o,ensure_ascii=False);o['k']=f(o['k']);o['e']=[f(x) for x in o['e']]
        if o.get('h'):o['h']=f(o['h'])
        if o['t']=='choice':
            for y in o['o']:y[2]=f(y[2])
        if o.get('y') and isinstance(o['y'],dict):o['y']={k:f(v) for k,v in o['y'].items()}
        n+=b!=json.dumps(o,ensure_ascii=False)
    save(t,h,L)
print(n)
for t,i in((3,'03-79'),(3,'03-81'),(5,'P05-31'),(3,'03-54')):
    o=[o for o in load(t)[1] if o['id']==i][0];print(o['q'],o['o'][o['a']] if o['t']=='choice' else '',o['k'],o['e'])
