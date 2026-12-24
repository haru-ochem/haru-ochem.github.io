# 물음과 보기에 나온 이름·축약식 가운데 앱이 아직 구조를 모르는 것을 찾아 db.js(NAMEX/XYK)와 xy.js에 더함
import sys,re,json,collections
sys.path.insert(0,'/home/claude/v15');sys.path.insert(0,'/home/claude/haru-ochem.github.io/tools')
from lib import loadq
from cond import cond
from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
from py2opsin import py2opsin
A='/home/claude/app/';s=open(A+'db.js').read()
i=s.index('const XYK=')+10;K,e=json.JSONDecoder().raw_decode(s[i:]);j=s.index('const NAMEX=')+12;N,e2=json.JSONDecoder().raw_decode(s[j:])
Q=loadq();T=collections.Counter()
fl=lambda t:re.sub('[₀-₉]',lambda m:str('₀₁₂₃₄₅₆₇₈₉'.index(m[0])),t).replace('–','-').replace('−','-').replace('≡','≡')
rgx=re.compile(r"(?<![A-Za-z\d])[(\[]?[A-Za-z\d][\w,'()\[\]=≡#+⁺⁻-]*")
for t in Q:
    for o in Q[t]:
        if o['t']=='essay':continue
        for x in [o['q']]+[y[0] for y in o.get('o',[]) if isinstance(y,list) and y[0][0]!='§']+[y for y in o.get('o',[]) if isinstance(y,str) and y[0]!='§']:
            x=fl(x)
            for m in rgx.findall(x):T[m.rstrip(".,'-+=")]+=1
            for m in re.finditer(r"([\w,'()-]+(?:yl|yne|ene|oic|ic|ium|ous) [a-z]+)",x):T[m[1]]+=1
unk=[w for w in T if len(w)>2 and w not in N and w[:1].lower()+w[1:] not in N]
form=[w for w in unk if re.fullmatch(r"[A-Zα-ω()\[\]\dHCNOFSPIBrlLi=≡#-]+",w) and re.search('C',w) and re.search(r'\d|=|≡',w)]
new={}
for w in form:
    try:x=cond(w)
    except Exception:x=None
    if x and re.search('[a-zA-Z]',x):new[w]=x
WD=set(re.findall(r'(?:`|/)([a-z -]+)=',open(A+'lexicon.js').read()))
name=[w for w in unk if w not in form and w not in WD and re.search(r'(ane|ene|yne|ol|al|one|ate|oic acid|ide|ine|ile|ether|acid|oxide|ate)s?$',w) and re.search(r'(meth|eth|prop|but|pent|hex|hept|oct|non|dec|phen|benz|cyclo|tolu|anil|pyrid|fur|pyrr|indol|naphth|acet|styr)',w,re.I)]
r=py2opsin(name) if name else []
for w,x in zip(name,r):
    if x:new[w]=x
ok={}
for w,x in new.items():
    m=Chem.MolFromSmiles(x)
    if m is None or not 2<=m.GetNumHeavyAtoms()<=16 or '.' in x:continue
    Chem.Kekulize(m,clearAromaticFlags=True);ok[w]=Chem.MolToSmiles(m,kekuleSmiles=True)
print('모르는 말',len(unk),'식',len(form),'이름',len(name),'더함',len(ok))
print('못 읽은 식',[w for w in form if w not in ok][:50]);print('못 읽은 이름',[w for w in name if w not in ok][:40]);print(list(ok.items())[:12])
ix={k:n for n,k in enumerate(K)}
for w,x in ok.items():
    if x not in ix:ix[x]=len(K);K.append(x)
    N[w]=ix[x]
D=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
s=s[:i]+D(K)+s[i+e:j]+D(N)+s[j+e2:];open(A+'db.js','w').write(s)
# 좌표
import os;os.chdir('/home/claude/v10');src=open('mk2d.py').read();src='import json,re,math,sys\n'+src[src.index('from rdkit import'):src.index("src=open(")]+src[src.index('def rot('):src.index("if __name__==")];ns={};exec(src,ns)
y=open(A+'xy.js').read();XY=json.loads(re.search(r'const XY=(\{.*?\});',y).group(1));q=[x for x in set(ok.values()) if x not in XY];out=ns['run'](q);XY.update(out);print('좌표',len(q),len(out))
open(A+'xy.js','w').write(re.sub(r'const XY=\{.*?\};',lambda m:'const XY='+json.dumps(XY,separators=(',',':'))+';',y,flags=re.S))
