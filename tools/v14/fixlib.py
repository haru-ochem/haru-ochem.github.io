# 읽으면서 고친 것: fix/NN.py 안에서 F(id, q=, ko=, h=, k=, e=[...], o={번호:(en,ko,why)}, a=, y={}, ...)  R(id, '옛글','새글')  D(id) 는 뺌
import sys;sys.path.insert(0,'/home/claude/v14')
from lib import *
FX={};RP=[];DEL=set()
def F(i,**k):FX.setdefault(i,{}).update(k)
def R(i,a,b):RP.append((i,a,b))
def D(*i):DEL.update(i)
def run():
    for f in sorted(glob.glob('/home/claude/v14/fix/[0-9]*.py')):exec(compile(open(f).read(),f,'exec'),globals())
def apply(Q):
    I=idx(Q);miss=[]
    def sub(o,a,b):
        n=0
        def w(x):
            nonlocal n
            if isinstance(x,str):
                c=x.count(a);n+=c;return x.replace(a,b) if c else x
            if isinstance(x,list):return [w(y) for y in x]
            if isinstance(x,dict):return {k:w(v) for k,v in x.items()}
            return x
        for k in list(o):
            if k not in('id','v'):o[k]=w(o[k])
        return n
    for i,a,b in RP:
        if i not in I or not sub(I[i],a,b):miss.append((i,a))
    for i,d in FX.items():
        if i not in I:miss.append((i,'없는 문제'));continue
        o=I[i]
        for k,v in d.items():
            if k=='o' and isinstance(v,dict):
                for n,p in v.items():
                    if isinstance(p,str):o['o'][n][2]=p
                    else:
                        c=list(o['o'][n])+['']*(3-len(o['o'][n]));o['o'][n]=[p[j] if j<len(p) and p[j] is not None else c[j] for j in range(3)]
            elif v is None:o.pop(k,None)
            else:o[k]=v
        if 'k' in d and 'e' not in d and False:pass
    if '_go' in globals():miss+=_go(Q)
    for t in Q:Q[t]=[o for o in Q[t] if o['id'] not in DEL]
    return miss
def SC(i,rx,opts,h,e,k='',**kw):
    # 구조식 보기 문제 바꾸기: opts=[(SMILES,왜)…], 까닭이 빈 것이 정답
    o=[['§'+s,'§'+s,w] for s,w in opts];a=[n for n,(s,w) in enumerate(opts) if not w];assert len(a)==1,(i,a)
    F(i,rx=rx,o=o,a=a[0],h=h,e=e,k=k,**kw)
def TX(i,rx,opts,h,e,k='',**kw):
    # 글 보기(시약) 문제 바꾸기: opts=[(글,왜)…]
    o=[[s,s,w] for s,w in opts];a=[n for n,(s,w) in enumerate(opts) if not w];assert len(a)==1,(i,a)
    F(i,rx=rx,o=o,a=a[0],h=h,e=e,k=k,**kw)
def CHT(i,q,ko,opts,h,e,k='',**kw):
    # 글 보기 문제 통째로 바꾸기: opts=[(en,ko,왜)…]
    a=[n for n,x in enumerate(opts) if not x[2]];assert len(a)==1,i
    F(i,q=q,ko=ko,o=[list(x) for x in opts],a=a[0],h=h,e=e,k=k,**kw)
# 스펙트럼을 읽고 그리는 문제
def SP(i,q,ko,g,p,sp,h,e,k=''):F(i,q=q,ko=ko,f='',x='',g=g,p=p,sp=sp,h=h,e=e,k=k)
Qe,Qk='Draw the structure that fits these data.','이 자료에 맞는 구조를 그리세요.'
