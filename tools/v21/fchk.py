import sys,re,json
sys.path.insert(0,'/home/claude/v15')
from lib import loadq
from rdkit import Chem,RDLogger
from rdkit.Chem.rdMolDescriptors import CalcMolFormula as F
from rdkit.Chem import Descriptors
RDLogger.DisableLog('rdApp.*')
Q=loadq()
sub=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
def fm(s):
    m=Chem.MolFromSmiles(s)
    return re.sub(r'[+-]\d*$','',F(m)) if m else None
FR=re.compile(r'(?<![A-Za-z0-9(–\-)])C(\d+)H(\d+)((?:Br|Cl|F|I|N|O|S)\d*)*(?![A-Za-z0-9(=–\-])')
def norm(f):
    d={}
    for a,n in re.findall(r'([A-Z][a-z]?)(\d*)',f):d[a]=d.get(a,0)+int(n or 1)
    return tuple(sorted(d.items()))
n=0;bad=0
for t in Q:
  for q in Q[t]:
    qt=(q['q']).translate(sub)
    fs=[m.group(0) for m in FR.finditer(qt)]
    a=[]
    if q['t']=='draw':a=[q['g']]+q.get('al',[])
    elif q['t']=='choice' and q['o'][q['a']][0].startswith('§'):a=[q['o'][q['a']][0][1:]]
    if q['t']=='choice' and fs and a:
        for o in q['o']:
            if o[0].startswith('§') and all(norm(fm(o[0][1:]) or 'X')!=norm(f) for f in fs):print('보기식',q['id'],fs,fm(o[0][1:]),o[0])
    if a and fs:
        n+=1
        for s in a:
            if all(norm(fm(s) or 'X')!=norm(f) for f in fs):bad+=1;print('정답식',q['id'],fs,fm(s),s,'|',q['q'][:110])
    # H 수
    hs=[int(x) for x in re.findall(r'\((\d+) H',qt)]
    if q['t']=='draw' and len(hs)>1:
        m=Chem.MolFromSmiles(q['g']);th=sum(x.GetTotalNumHs() for x in m.GetAtoms())
        if sum(hs)!=th:print('H수',q['id'],sum(hs),th,q['g'],'|',q['q'][:200])
    mm=re.search(r'M⁺ ?(?:=|at|of)? ?(\d+)\b',qt)
    if q['t']=='draw' and mm:
        w=round(Descriptors.ExactMolWt(Chem.MolFromSmiles(q['g'])))
        if w!=int(mm[1]):print('질량',q['id'],mm[1],w,q['q'][:120])
print(n,bad)
