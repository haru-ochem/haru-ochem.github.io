# 앞의 괄호 덩어리가 잘려 나간 문장을 원본 자료와 견주어 되살림
import json,re,glob,sys
S=set()
def w(x):
    if isinstance(x,str):
        if re.search('[가-힣]',x):S.add(x)
    elif isinstance(x,list):[w(y) for y in x]
    elif isinstance(x,dict):[w(y) for y in x.values()]
for f in glob.glob('/home/claude/haru-ochem.github.io/orgo-v7/parts_min/*.json')+['/home/claude/v7/db0.json','/home/claude/v7/Q.json']:w(json.load(open(f)))
nz=lambda t:re.sub(r'\s+','',t)
IDX={}
for x in S:
    for s in re.split(r'(?<=[.?!]) +|\n',x):
        s=s.strip();m=re.match(r'((?:\((?:[^()]|\([^()]*\))*\)|\[[^\]]*\])+)(?=\S)',s) or re.match(r'(\((?:[^()]|\([^()]*\))*\))\s',s)
        if not m or re.fullmatch(r'\([1-9가-하]\)|\[[^\]]*[가-힣]{2}[^\]]*\]',m[1]):continue
        r=nz(s[m.end():])[:12]
        if len(r)>=4:IDX.setdefault(r,set()).add(m[1])
print(len(S),len(IDX));n=0;go='go' in sys.argv
def fx(t,i):
    global n
    out=[]
    for s in re.split(r'(?<=[요다]\. )',t):
        if not s.startswith(('(','[')):
            k=nz(s)[:12];h=IDX.get(k)
            if h and len(h)==1 and (len(k)>=8 or re.match(r'[^가-힣A-Z]',k)):
                p=next(iter(h))
                n+=1;print(i,'|',p,'+',s[:70]);s=p+s
        out.append(s)
    return ''.join(out)
def walk(x,i,k=None):
    if isinstance(x,str):return fx(x,i) if re.search('[가-힣]',x) and k not in('q','id') else x
    if isinstance(x,list):return [walk(y,i,k) for y in x]
    if isinstance(x,dict):return {a:walk(b,i,a) for a,b in x.items()}
    return x
for i in range(1,47):
    p=f'/home/claude/app/qb/{i}.js';t=open(p).read();j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
    D=[walk(o,o['id']) for o in D]
    if go:open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
print(n)
