import sys,json,shutil,collections
sys.path.insert(0,'/home/claude/v15')
from lib import loadq,saveq
Q=loadq();O=loadq('/tmp/v15t');A='/home/claude/app'
new={q['id']:q for q in json.load(open('/tmp/out.json'))}
old={o['id']:o for t in O for o in O[t]};c=collections.Counter()
for t in Q:
    for i,o in enumerate(Q[t]):
        if o['id'] in old:
            a=json.dumps(o,sort_keys=True,ensure_ascii=False);b=old[o['id']]
            if a!=json.dumps(b,sort_keys=True,ensure_ascii=False):
                x={k for k in set(o)|set(b) if o.get(k)!=b.get(k)};c['옛 문제 되돌림 '+','.join(sorted(x))]+=1
            Q[t][i]=dict(b)
        elif o['id'] in new:
            h=[v for v in new[o['id']].get('v',[])];o['v']=(h+[v for v in o.get('v',[]) if v not in h])[:3]
        else:c['모르는 번호']+=1
        o=Q[t][i]
        if o['t']=='charge' and 'N' in o:del o['N'];c['charge N 지움']+=1
print(c,'옛 문제 빠짐',len(set(old)-{o['id'] for t in Q for o in Q[t]}))
saveq(Q)
shutil.rmtree(A+'/vb');shutil.copytree('/tmp/v15t/vb',A+'/vb');shutil.copy('/tmp/v15t/vbn.js',A+'/vbn.js')
