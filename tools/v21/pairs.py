import json,collections
exec(open('/tmp/ext.py').read().split("A=lv(")[0]);B=lv('/home/claude/app')
import sys
R=collections.defaultdict(lambda:collections.defaultdict(set))
for k in B:
    for q in B[k]:
        x=q.get('rx')
        if x and len(x)==3:
            a=x[0] if x[0]!='?' else q['o'][q['a']][0][1:];b=x[2];r=x[1]
        elif x and len(x)==2 and q['t']=='choice':a,r,b=x[0],x[1],q['o'][q['a']][0][1:]
        elif q['t']=='draw' and q.get('f'):a,r,b=q['f'],q.get('x'),q['g']
        else:continue
        R[k][(a,b)].add(q['t'][0]+('?' if x and '?' in x else ''))
def show(ks):
    for k in ks:
        print('##',k,len(R[k]));print(' ; '.join(f'{a}>>{b}' for a,b in R[k]))
if len(sys.argv)>1:show(sys.argv[1].split(',') if sys.argv[1]!='all' else R)
else:print({k:len(v) for k,v in R.items()})
