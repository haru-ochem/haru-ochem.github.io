# src.py + pages.json → 앱에 넣을 vsrc.js
import json,re,subprocess,collections
from src import M,O
R=json.load(open('/home/claude/mcm/pages.json'));T=json.load(open('/tmp/bt.json'))
P=open('/home/claude/mcm/t.txt',errors='replace').read().split('\f')
def sec(n):
    # 장 첫 쪽의 차례에서 제목을 얻고, 그 제목이 본문에 다시 나오는 쪽을 찾음
    c=int(n.split('.')[0]);first=min(R[str(c)].values());op=None
    for i in range(20,len(P)):
        m=re.search(r'(?m)^\s{0,6}'+re.escape(n)+r'\s+([^\n•]{5,90})$',P[i])
        if m and op is None and '%d.1 '%c in P[i] and '%d.2 '%c in P[i]:op=i;t=re.sub(r'\s+',' ',m[1]).strip()[:14];continue
        if op is not None:
            z=re.sub(r'\s+',' ',P[i])
            for h in re.finditer(re.escape(n)+' '+re.escape(t),z):
                if not re.search(r'(FIGURE|TABLE|MECHANISM|Section) $',z[:h.start()]) :return i-17,n+' '+t
V=json.loads(subprocess.run(['node','-e','const {V}=require("/tmp/ld.js");const D={};for(const t in V)for(const k in V[t])D[k]=V[t][k].map(o=>[o.q,(o.rx||[]).join(">"),(o.o&&o.a!=null&&o.t==="choice"?(o.o[o.a]||[])[0]:""),o.m||(o.rx||[""])[0]||""]);console.log(JSON.stringify(D))'],capture_output=True,text=True).stdout)
assert set(V)==set(M),(set(V)^set(M))
S={};out={};cnt=collections.Counter()
for k,v in M.items():
    ex={}
    for i,(q,rx,an,mo) in enumerate(V[k]):
        r=v
        for pat,to in O.get(k,[]):
            if re.search(pat[2:],mo) if pat.startswith('m:') else re.search(pat,q) or rx and re.search(pat,rx):r=to;break
        if r!=v:ex.setdefault(r,[]).append(i)
        cnt['책에 없음' if not r else '절' if r[0]=='§' else '문제']+=1
        if r and r[0]!='§':c,n=r.split('-');assert n in R[c],(k,r)
        elif r and r not in S:
            z=sec(r[1:]);assert z,r;S[r]=z;print(r,z)
    # 다른 문제에서 온 것은 차례 번호를 구간으로 줄여 적음
    def rg(L):
        o=[];s=p=L[0]
        for x in L[1:]+[None]:
            if x==p+1 if x is not None else False:p=x;continue
            o.append(str(s) if s==p else f'{s}-{p}');s=p=x
        return ','.join(o)
    out[k]=v if not ex else [v,{r:rg(L) for r,L in ex.items()}]
    for pat,to in O.get(k,[]):
        if to not in ex:print('안 쓰인 갈래',k,pat,to)
print(cnt,sum(cnt.values()))
pg={c:[R[c][str(i)] for i in range(1,len(R[c])+1)] for c in R}
js="""// 전공책(McMurry 10판, OpenStax) 문제 번호마다 인쇄된 쪽수와, 변형 유형마다 바탕이 된 문제. tools/v31이 만듦
// BKP[장]=[1번의 쪽수, 2번의 쪽수…], BKS={절: 쪽수}, VSR={유형: 장-번호 또는 §절, 묻는 것이 다른 문제는 [기본, {장-번호: 차례 번호}]}
const BKP=%s;
const BKS=%s;
const VSR=%s;
"""%(json.dumps(pg,separators=(',',':')),json.dumps({k:v[0] for k,v in S.items()},ensure_ascii=False,separators=(',',':')),json.dumps(out,ensure_ascii=False,separators=(',',':')))
open('/home/claude/app/vsrc.js','w').write(js);print(len(js))
