import re,json
from lib import loadq
from rdkit import Chem,RDLogger
from rdkit.Chem import rdCIPLabeler
RDLogger.DisableLog('rdApp.*')
def lab(s):
    m=Chem.MolFromSmiles(s)
    if m is None:return '못읽음'
    rdCIPLabeler.AssignCIPLabels(m)
    return ''.join(a.GetProp('_CIPCode') for a in m.GetAtoms() if a.HasProp('_CIPCode'))+''.join(b.GetProp('_CIPCode') for b in m.GetBonds() if b.HasProp('_CIPCode'))
Q=loadq();n=0
for t in sorted(Q):
    for o in Q[t]:
        s=json.dumps(o,ensure_ascii=False).replace('\\\\','\\')
        L=[x for x in re.findall(r'(?<=[§"|.>~ ])[A-Za-z0-9@+\-\[\]()=#/\\%]*(?:[/\\][A-Za-z\[(]|@)[A-Za-z0-9@+\-\[\]()=#/\\%]*',s) if Chem.MolFromSmiles(x)]
        if not L:continue
        n+=1;seen=[]
        for x in L:
            if x not in seen:seen.append(x)
        A=''
        if o['t']=='choice':A=' | '.join(('*' if i==o['a'] else '')+(x[0]+'='+lab(x[0][1:]) if x[0].startswith('§') else x[0][:40]) for i,x in enumerate(o['o']))
        elif o.get('g'):A='→'+str(o['g'])+'='+lab(str(o['g']).split('.')[0])
        else:A=str(o.get('a',''))[:60]
        print(o['id'],o['q'][:150],'| m:',[f'{x}={lab(x)}' for x in seen if not('§'+x in s)][:5],'|',A)
print(n)
