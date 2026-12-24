import pickle,re,sys
sys.path.insert(0,'.')
from lib import loadq
def strs(o):
    for k,v in o.items():
        if k in('id','v','os','m','g','f','rx','t','hl'):continue
        st=[(k,v)]
        while st:
            k2,x=st.pop()
            if isinstance(x,str):yield k2,x
            elif isinstance(x,list):st+=[(k2,y) for y in x]
            elif isinstance(x,dict):st+=[(k2,y) for y in x.values()]
def scan(Q,rx):
    r=[]
    for t in Q:
        for o in Q[t]:
            for k,s in strs(o):
                m=re.search(rx,s)
                if m:r.append((o['id'],k,s,m))
    return r
