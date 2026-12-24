# 문제마다 변형 유형을 다시 고름: 정답의 시약, 글의 닮음, 배우는 개념을 함께 봄
import json,re,sys,os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
A='/home/claude/app/'
def load(p,z=None):
    t=open(p).read();j=t.index('=[') +1 if z is None else z(t);D,e=json.JSONDecoder().raw_decode(t[j:]);return t,j,D,e
VF=json.load(open('/tmp/vf.json'))
Q=[];
for i in range(1,47):
    t,j,D,e=load(A+f'qb/{i}.js')
    for o in D:Q.append((i,o))
import glob
VB={}
for i in range(1,47):
    
    if not os.path.exists(A+f'vb/{i}.js'):continue
    t=open(A+f'vb/{i}.js').read();j=t.index(']={')+2
    VB.update(json.JSONDecoder().raw_decode(t[j:])[0])
W=lambda s:re.sub('[₀-₉]',lambda m:str(ord(m[0])-0x2080),str(s))
def txt(o):
    a=''
    if o.get('o') and isinstance(o.get('a'),int):a=str(o['o'][o['a']][0])
    P=[o.get('q',''),o.get('q',''),o.get('ko',''),a,a,' '.join(map(str,o.get('e') or [])),' '.join(map(str,o.get('rx',['',''])[1:2]*3)),str(o.get('h',''))]
    return W(' '.join(P))
def tok(s):
    s=re.sub(r'§\S+',' ',s)
    out=[]
    for x in re.findall(r"[A-Za-z][A-Za-z0-9()\-]*|[가-힣]{2,}|[π]",s):
        if re.match('[가-힣]',x):x=re.sub(r'(이에요|예요|해요|돼요|어요|아요|에서|으로|에게|까지|부터|이|가|을|를|은|는|의|에|로|와|과|도|만)$','',x) or x
        elif not re.search('[A-Z].*[A-Z0-9]',x):x=x.lower()
        out.append(x)
    return out
F=[];FT=[]
for k,L in VB.items():
    if k not in VF:continue
    seen=set()
    for o in L:
        t=txt(o)
        if t in seen:continue
        seen.add(t);F.append(k);FT.append(t)
if __name__=='__main__':
    V=TfidfVectorizer(tokenizer=tok,lowercase=False,token_pattern=None,sublinear_tf=True,min_df=1,max_df=.12);X=V.fit_transform(FT+[txt(o) for _,o in Q]);n=len(FT);S=(X[n:]@X[:n].T).toarray()
    K=list(VF);ix={k:[i for i,f in enumerate(F) if f==k] for k in K};R=np.stack([np.sort(S[:,ix[k]],1)[:,-4:].mean(1) for k in K],1)
    json.dump({'K':K,'R':np.round(R,3).tolist()},open('/tmp/sim.json','w'));print(R.shape,len(VB),n)
