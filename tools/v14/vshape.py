from vlib import *
import collections
V,X=loadv()
F={k:V[t][k] for t in V for k in V[t]}
for k,L in F.items():
    c=collections.Counter();rg=collections.Counter();qs=collections.Counter()
    for o in L:
        rx=o.get('rx');sh=o['t']+('' if not rx else ':R'+''.join('?' if x=='?' else 'x' for x in rx[::1]))
        c[sh]+=1
        if rx and rx[1]!='?':rg[rx[1]]+=1
        if o['t']=='draw':rg[o.get('x')]+=1
        if not rx:qs[re.sub(r'[A-Z]?[a-z0-9,()-]*\d[\w,()-]*','#',o['q'])[:70]]+=1
    print(k,dict(c),dict(rg.most_common(4)),[q for q,_ in qs.most_common(2)])
