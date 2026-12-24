import re,json,warnings;warnings.filterwarnings('ignore')
from lib import loadq
from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
from py2opsin import py2opsin
Q=loadq();P=[]
for t in Q:
    for o in Q[t]:
        if o['t']=='choice' and o.get('os'):
            for x,s in zip(o['o'],o['os']):
                if s and re.search(r'[/\\@]',s):P.append((o['id'],x[0],s))
        if o['t']=='match':
            for l,r in enumerate(o['a']):
                a=o['l'][l];b=o['r'][r];a=a[0] if isinstance(a,list) else a;b=b[0] if isinstance(b,list) else b
                if re.search(r'[/\\@]',a+b):print('짝',o['id'],o['q'][:60],a,b,o.get('rx'),o.get('m'))
        elif o.get('rx') and re.search(r'[/\\@]',json.dumps(o['rx'])):print('rx',o['id'],o['rx'],'→',o['o'][o['a']][0] if o['t']=='choice' else o.get('g') or [o['o'][i] for i in o['a']])
nm=[re.sub(r'\(meso\)','',re.sub(r'^Racemic ','',re.sub(r'\s*\([^()]*[a-z ,=−]{6,}.*\)$','',p[1]))).strip() for p in P]
R=py2opsin(nm,output_format='SMILES')
mir=lambda s:s.replace('@@','#1').replace('@','@@').replace('#1','@')
c=lambda s:Chem.CanonSmiles(s)
for p,n,r in zip(P,nm,R):
    if not r:print('못읽음',p);continue
    ok=c(r)==c(p[2]) or (not re.search(r'\d?[RS][,)]',n) and c(mir(r))==c(p[2]))
    if not ok:print('X',p,r)
print(len(P))
