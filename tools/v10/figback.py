# 원본에 그림이 있는데 앱 문제에서 빠진 것을 되살림
import json,glob,re,sys
Q={}
def w(x):
    if isinstance(x,dict):
        if x.get('id') and x.get('smiles'):Q[x['id']]=x['smiles']
        for y in x.values():w(y)
    elif isinstance(x,list):
        for y in x:w(y)
for f in glob.glob('/home/claude/haru-ochem.github.io/orgo-v7/parts_min/*.json'):w(json.load(open(f)))
n=0
for i in range(1,47):
    p=f'/home/claude/app/qb/{i}.js';t=open(p).read();j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
    for o in D:
        if o['t']=='essay' or any(o.get(k) for k in('m','m2','rx','sp','f','os')) or o['id'] not in Q:continue
        need=re.search(r'\b(this|shown|above|below)\b',o['q'],re.I)
        print('★' if need else ' ',o['id'],o['t'],Q[o['id']],'|',o['q'][:100])
        if o['t']=='number' or need:o['m']=Q[o['id']];n+=1
    if 'go' in sys.argv:open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
print(n)
