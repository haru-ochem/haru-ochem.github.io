# 글로 적힌 ¹H NMR 자료를 그림으로도 보이게: qb의 sx에 {f,h,i}를 넣음. H의 합이 답의 H와 꼭 맞을 때만. 쓰기: python3 tools/spec53.py <앱 폴더>
import re,json,sys
from rdkit import Chem
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
A=(sys.argv[1] if len(sys.argv)>1 else '/home/claude/app').rstrip('/')
W=dict(singlet='s',doublet='d',triplet='t',quartet='q',multiplet='m',broad='br s',br='br s')
K={'34-B13-54':[[1.3,3,'t'],[4.1,2,'s'],[4.3,2,'q']],'34-B13-57':[[1.2,3,'t'],[2.6,2,'q'],[7.1,2,'d'],[7.4,2,'d']],'34-B17-75':[[1.2,3,'t'],[2.6,2,'q'],[5.5,1,'br s'],[6.8,2,'d'],[7.1,2,'d']],'34-B18-55a':[[.99,3,'t'],[1.34,6,'s'],[1.61,2,'q'],[1.65,1,'br s']]}
def mult(x):
    for w in re.findall(r'[a-z]+',x.replace('br s','broad')):
        w=W.get(w,w)
        if w in('s','d','t','q','m','br s','quintet','sextet','septet'):return w
    return '?'
def parse(q):
    H=[]
    q=re.sub(r'two 2 ?H doublets at ([\d.]+) and ([\d.]+) δ',lambda m:(H.extend([[float(m[1]),2,'d'],[float(m[2]),2,'d']]),'')[1],q)
    for m in re.finditer(r'((?:\d+\.?\d*(?:, and |, | and |[–-])?)+) ?δ \(([^)]*)\)',q):
        v=[float(x) for x in re.findall(r'\d+\.?\d*',m[1])];n=re.search(r'(\d+) ?H',m[2])
        if not n:return None
        n=int(n[1])
        if re.search('[–-]',m[1]):v=[sum(v)/len(v)]
        elif len(v)>1 and not re.search(r'each|doublets',m[2]):return None
        k='d' if 'doublets' in m[2] else mult(re.sub(r'\d+ ?H','',m[2]).replace('each','').replace('CH=CH',''))
        if re.search('OH|D2O',m[2]):k='br s'
        H+=[[x,n,k] for x in v]
    if not H:
        b=re.split(r'(?:1H NMR:?|¹H NMR:?)',q);b=b[1] if len(b)>1 else q
        for m in re.finditer(r'(\d+\.?\d*)(?:-(\d+\.\d*))? ?\(((?:\d ?H)[^)]*|[a-z]+, ?\d+H)\)',b):
            v=float(m[1]) if not m[2] else (float(m[1])+float(m[2]))/2;n=int(re.search(r'(\d+) ?H',m[3])[1]);k='br s' if re.search('D2O|br',m[3]) else mult(re.sub(r'\d+ ?H','',m[3]));H.append([round(v,2),n,k])
    return H
ok=no=0
NM={'34-82':'CCNCC','35-64':'CCC(=O)c1ccccc1','35-65':'CC(C)C(C)=O','35-61':'CCOC(C)=O','35-62':'CCC(=O)OC','35-63':'COC(=O)c1ccccc1','35-66':'CC(C)(C)C=O','35-68':'COc1ccc(C)cc1','35-67':'CC(O)c1ccccc1','35-69':'CCCBr','35-81':'CC(=O)OCc1ccccc1','35-84':'CCCC(N)=O','35-82':'CCOC(=O)c1ccc(C)cc1','P35-23':'CC(N)c1ccccc1','P35-21':'CCCC(=O)CCC','P42-13':'CCOC(=O)CC','35-B17-56':'Cc1cc(C(C)(C)C)c(O)c(C(C)(C)C)c1','35-100':'CCOC(=O)c1ccccc1'}
for u in(34,35,42):
    p=f'{A}/qb/{u}.js';s=open(p).read();i=s.index(']=')+2;e=s.rindex(']')+1;L=json.loads(s[i:e])
    for o in L:
        o.pop('sx',None)
        if o.get('sp') or not re.search(r'\d ?H\b',o['q']):continue
        g=o['g'] if o['t']=='draw' else NM.get(o['id']) or(o['o'][o['a']][0][1:] if o['t']=='choice' and o['o'][o['a']][0][0]=='§' else None)
        if not g:continue
        H=K.get(o['id']) or parse(o['q']);M=Chem.AddHs(Chem.MolFromSmiles(g));n=sum(a.GetAtomicNum()==1 for a in M.GetAtoms())
        if not H or sum(x[1] for x in H)!=n or len(H)<2:no+=1;print('건너뜀',o['id'],H,n);continue
        ir=re.search(r'IR(?: broad)? ?((?:\d{4}(?:[–-]\d{4})?(?:, | and )?)+)',o['q']);o['sx']={'f':CalcMolFormula(M),'h':H,**({'i':ir[1].strip(', ')} if ir else {})};ok+=1
    open(p,'w').write(s[:i]+json.dumps(L,ensure_ascii=False,separators=(',',':'))+s[e:])
print('그림을 붙인 문제',ok,'건너뜀',no)
