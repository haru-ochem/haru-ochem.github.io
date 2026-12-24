# 글 속 이름과 그 문제의 구조식 견주기 (그리기 문제: 목표, 함정, 출발)
import pickle,re,sys,warnings;warnings.filterwarnings('ignore')
from py2opsin import py2opsin
from rdkit import Chem,RDLogger
RDLogger.DisableLog('rdApp.*')
def can(s,st=False):
    m=Chem.MolFromSmiles(s) if s else None
    if not m:return None
    for a in m.GetAtoms():
        if a.GetIsotope() and 0:a.SetIsotope(0)
    return Chem.MolToSmiles(m,isomericSmiles=st)
Q=pickle.load(open('/tmp/Q.pkl','rb'))
TK=re.compile(r"(?:\([0-9RSEZ,±+\-]+\)-)?[A-Za-z0-9\[(][A-Za-z0-9,()'\-\[\].]*[a-z]{3,}(?: (?:acid|bromide|chloride|iodide|alcohol|ether|acetate|cyanide|oxide|anhydride|group|benzoate|formate|propanoate|butanoate|ketone|amine|fluoride|sulfide|tosylate|ethanoate|carbonate|phosphate|nitrite|azide|hydroxide|chloride))*")
def toks(s):
    r=[]
    for x in TK.findall(s):
        x=x.strip('.,')
        while x.count('(')>x.count(')') and x.startswith('('):x=x[1:]
        while x.count(')')>x.count('(') and x.endswith(')'):x=x[:-1]
        r.append(x)
    return r
D=[o for t in Q for o in Q[t] if o['t']=='draw']
al=set()
for o in D:
    for s in [o['q']]+o['e']+[o.get('k','')]+list((o.get('x') or o.get('p') or {}).values() if isinstance(o.get('x') or o.get('p'),dict) else []):al|=set(toks(s))
al=sorted(x for x in al if len(x)>4)
R=dict(zip(al,py2opsin(al,output_format='SMILES')))
print(len(D),len(al),D[0].keys(),{k:D[0][k] for k in('f','g','p','x') if k in D[0]})
import json
n=0
for o in D:
    g=o['g'] if isinstance(o['g'],list) else [o['g']]
    G={can(x) for x in g if can(x)}
    tr=dict((a,b) for a,b in (o.get('p') or []))
    for sm,tx in (tr or {}).items():
        nm=[x for x in toks(tx)[:1] if R.get(x)]
        if nm and tx.strip().startswith(nm[0]) and can(R[nm[0]])!=can(sm):n+=1;print('함정',o['id'],sm,'|',tx[:70])
    nm=[x for s in o['e'] for x in toks(s) if R.get(x) and '-' in x]
    if nm and not any(can(R[x]) in G for x in nm):n+=1;print('목표',o['id'],o['g'],'|',nm[:6])
print(n)
