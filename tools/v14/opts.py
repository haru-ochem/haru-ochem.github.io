# 보기끼리 같은 구조, 정답과 같은 함정, 못 읽는 구조식
import pickle,re
from rdkit import Chem,RDLogger
RDLogger.DisableLog('rdApp.*')
Q=pickle.load(open('/tmp/Q.pkl','rb'))
def can(s):
    s=re.sub(r'~\d$','',s);m=Chem.MolFromSmiles(s);return Chem.MolToSmiles(m) if m else None
n=0
for t in Q:
    for o in Q[t]:
        S=[]
        if o['t']=='choice':
            S=[x[0][1:] for x in o['o'] if x[0].startswith('§')] or [s for s in (o.get('os') or []) if s]
            T=[x[0].strip().lower() for x in o['o']]
            if len(set(T))<len(T):print('같은 글',o['id'],T)
        C=[can(s) for s in S]
        if None in C:print('못 읽음',o['id'],S)
        if len(set(C))<len(C):print('같은 구조',o['id'],[s for s in S if C.count(can(s))>1])
        if o['t']=='draw':
            g=can(o['g'])
            if not g:print('못 읽음',o['id'],o['g'])
            for a,b in o.get('p') or []:
                if can(a)==g:print('함정=정답',o['id'],a)
                if not can(a):print('못 읽음',o['id'],a)
            if can(o['f'])==g:print('출발=정답',o['id'])
        if o['t']=='match':
            r=[str(x[0] if isinstance(x,list) else x) for x in o['r']] if isinstance(o['r'],list) else []
            c=[can(x[1:]) if x.startswith('§') else x for x in r]
            if len(set(c))<len(c):print('같은 짝',o['id'],r)
        for k in('m','m2'):
            for s in (o.get(k) if isinstance(o.get(k),list) else [o.get(k)] if o.get(k) else []):
                if o['t']!='essay' and isinstance(s,str) and not can(s):print('못 읽음',o['id'],k,s)
        if o.get('rx'):
            for x in o['rx']:pass
