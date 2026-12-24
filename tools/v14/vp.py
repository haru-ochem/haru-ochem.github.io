import sys
from vlib import *
V,_=loadv();F={k:V[t][k] for t in V for k in V[t]}
def P(o):
    if o['t']=='choice':r=' / '.join(('*' if i==o['a'] else '')+x[0] for i,x in enumerate(o['o']))
    elif o['t']=='number':r=str(o['a'])
    elif o['t']=='rank':r=' > '.join(o['o'])
    elif o['t']=='tap':r=f"{o['w']} n{o.get('n')} {o.get('y')}"
    else:r=str(o.get('g'))
    return ' | '.join(x for x in [o['q'],str(o.get('m') or ''),str(o.get('m2') or ''),str(o.get('rx') or ''),json.dumps(o['sp']) if o.get('sp') else ''] if x)+' -> '+r
if __name__=='__main__':
    n=int(sys.argv[1]);w=int(sys.argv[2])
    for k in sys.argv[3:]:
        print('##',k)
        for o in F[k][:n]:print(o['id'].split('-')[-1],P(o)[:w])
