import pickle,re,sys,warnings;warnings.filterwarnings('ignore')
from names2 import toks,can,Q,py2opsin
H={}
al=set()
for t in Q:
    for o in Q[t]:
        if o['t'] in('draw','choice'):al|=set(toks(o.get('h','')))|set(toks(o['q'].split('+')[0]))
al=sorted(x for x in al if len(x)>4);R=dict(zip(al,py2opsin(al,output_format='SMILES')))
n=0
print('== 힌트에 답 이름')
for t in Q:
    if t<18:continue
    for o in Q[t]:
        if o['t']=='draw' and 'g' in o:
            G=can(o['g'] if isinstance(o['g'],str) else o['g'][0])
            if any(R.get(x) and can(R[x])==G for x in toks(o['h'])):n+=1;print(o['id'],o['h'][:75])
print(n)
print('== 질문 이름과 출발 구조')
for t in Q:
    for o in Q[t]:
        if o['t']=='draw' and o.get('f'):
            N=[x for x in toks(o['q'].split('+')[0]) if R.get(x)]
            P=set(can(x) for x in o['f'].split('.'))|{can(o['f'])}|{can(o['g']) if isinstance(o['g'],str) else 0}
            if N and not any(can(R[x]) in P for x in N):print(o['id'],o['q'][:90],'|',o['f'],'|',o['g'])
