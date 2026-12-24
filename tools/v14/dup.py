import pickle,re,difflib,collections
from rdkit import Chem
Q=pickle.load(open('/tmp/Q.pkl','rb'))
def can(s):
    m=Chem.MolFromSmiles(s);return Chem.MolToSmiles(m,isomericSmiles=False) if m else s
D=collections.defaultdict(list)
T=[]
for u in Q.values():
    for q in u:
        T.append((q['id'],re.sub(r'[^a-z0-9 ]','',q['q'].lower()),q['t'],q))
        a=None
        if q['t']=='choice':
            a=q['o'][q['a']][0]
            if a.startswith('§'):a=can(a[1:])
            elif q.get('os'):a=can(q['os'][q['a']])
        if q['t']=='draw':D[('d',can(q['g']),can(q.get('f') or ''))].append(q['id'])
        if q.get('rx') and '?' not in str(q['rx']):
            D[('r',can(str(q['rx'][0])),str(q['rx'][1]))].append(q['id'])
for k,v in D.items():
    if len(v)>1:print(k,v)
W=[set(t[1].split()) for t in T]
n=0
for i in range(len(T)):
    for j in range(i+1,len(T)):
        A,B=W[i],W[j]
        if len(A)<5 or len(B)<5:continue
        r=len(A&B)/len(A|B)
        if r>=.72 and T[i][1]!=T[j][1]:print(round(r,2),T[i][0],T[j][0],'|',T[i][3]['q'][:95],'|',T[j][3]['q'][:95]);n+=1
print(n)
