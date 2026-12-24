import sys,json,collections,re,math,os
sys.path.append('/home/claude/v10');from ql import load,save
import x2,vlib
from vlib import FAM,polish,can,M
polish()
# ── 점검 ──
bad=[];lg=collections.Counter();lt=collections.Counter()
for k,f in FAM.items():
    for q in f.L:
        t=json.dumps(q,ensure_ascii=False)
        if re.search(r'None|nan|\{|\}\}|  ',re.sub(r'"(y)":\{[^}]*\}','',t)[1:-1].replace('"y": {','')) and 'None' in t:bad.append((k,t[:200]))
        if q['t']=='choice':
            o=[x[0] for x in q['o']];
            if len(set(o))<len(o):bad.append((k,'겹침',o))
            for i,x in enumerate(q['o']):
                if i!=q['a'] and not x[2]:bad.append((k,'까닭 없음',x))
            if o[0][0]!='§' and len(o)>2:
                L=[len(x) for x in o];lt[k]+=1;lg[k]+=L[q['a']]==max(L) and L.count(max(L))==1 and L[q['a']]>=1.25*sorted(L)[-2]
        for e in q['e']:
            if len(e)>150:bad.append((k,'긴 풀이',e))
            if re.search('[A-Z]\\d?이에요예요|예요이에요|는은|\\.\\.',e):bad.append((k,'조사',e))
print('이상',len(bad));[print(b) for b in bad[:20]]
print('정답이 눈에 띄게 긴 유형',[(k,lg[k],lt[k]) for k in lt if lg[k]>.5*lt[k] and lt[k]>2])
if len(sys.argv)<2:sys.exit()
# ── 짝짓기 ──
STOP=set('the of in is are a an to and or which what how with for this that does do most from on by at it its be as into has have not can one two more than when each their there these those will would if 무엇 일까요 어느 것 은 는 이 가 을 를 의 에 로 와 과 그래서 있어요 없어요 해요 돼요'.split())
def tok(s):
    s=re.sub(r'§\S+',' ',s);w=re.findall(r"[A-Za-z][A-Za-z\-]{2,}|SN[12]|E[12]\b|[A-Z][A-Za-z0-9]*\d[A-Za-z0-9]*|[가-힣]{2,}",s)
    r=[]
    for x in w:
        x=x.lower()
        if '가'<=x[0]<='힣':x=x[:3] if len(x)>3 else x
        if x not in STOP:r.append(x)
    return r
qt=lambda q:' '.join([q['q'],q['q'],q.get('ko',''),q.get('k',''),*(x[0]+' '+(x[1] or '') for x in q.get('o',[]) if isinstance(x,list)),*(q.get('rx') or []),q.get('x','') if isinstance(q.get('x'),str) else ''])
FV={};df=collections.Counter()
for k,f in FAM.items():
    c=collections.Counter()
    for q in f.L[:40]:c.update(set(tok(qt(q))))
    n=min(40,len(f.L)) or 1;c.update({w:n*2 for w in tok(f.ko)});FV[k]={w:v/n for w,v in c.items()}
    df.update(FV[k].keys())
N=len(FAM);idf={w:math.log(1+N/(1+d)) for w,d in df.items()}
def vec(c):
    v={w:x*idf.get(w,0) for w,x in c.items()};z=math.sqrt(sum(x*x for x in v.values())) or 1;return {w:x/z for w,x in v.items()}
FV={k:vec(c) for k,c in FV.items()}
rg=lambda s:re.sub(r'[^a-z0-9]','',re.sub(r'°c|heat|cat|solvent|equiv|excess','',s.lower()))
FR={k:collections.Counter(rg(q['rx'][1]) for q in f.L if q.get('rx') and q['rx'][1]!='?') for k,f in FAM.items()}
FT={k:collections.Counter(q['t'] for q in f.L) for k,f in FAM.items()}
tot=0;few=[];use=collections.Counter();sample=[]
for t in range(1,47):
    h,L=load(t)
    for q in L:
        v=vec(collections.Counter(tok(qt(q))));R=[]
        for k,f in FAM.items():
            T={a for a,_ in f.tc}
            if t not in T and not(q.get('rx') and FR[k].get(rg(q['rx'][1]))):continue
            s=8*sum(x*FV[k].get(w,0) for w,x in v.items())
            if (t,q['c']) in f.tc:s+=2.2
            if t in T:s+=.8
            else:s-=2
            if q.get('rx') and q['rx'][1]!='?' and FR[k].get(rg(q['rx'][1])):s+=5*FR[k][rg(q['rx'][1])]/len(f.L)+1.5
            if q['t'] in FT[k]:s+=.5
            if len(f.L)<4:s-=1
            R.append((s,k))
        R.sort(reverse=True);P=[]
        n=0
        for s,k in R:
            if P and (s<R[0][0]-1.6 and n>=8 or len(P)>=3):break
            P.append(k);n+=len(FAM[k].L)
        q['v']=P;tot+=1;use.update(P)
        if n<4:few.append((q['id'],P,n))
        if len(sample)<4000:sample.append((t,q['id'],q['c'],round(R[0][0],1),q['q'][:80],P))
    if sys.argv[1]=='go':save(t,h,L)
print('문제',tot,'변형 4개 미만',len(few),few[:8]);print('안 쓰인 유형',[k for k in FAM if not use[k]])
json.dump(sample,open('/tmp/vs.json','w'),ensure_ascii=False)
if sys.argv[1]=='go':
    os.makedirs('/home/claude/app/vb',exist_ok=True);H=collections.defaultdict(dict);IDX={}
    for k,f in FAM.items():
        t=f.tc[0][0];it=[]
        for i,q in enumerate(f.L):
            z={x:y for x,y in q.items() if x not in('fam','k') and y not in('',None)};z['id']=f'V{k}-{i}'
            it.append(z)
        H[t][k]=it;IDX[k]=[f.ko,t,[list(x) for x in dict.fromkeys(map(tuple,f.tc))],len(it)]
    for t in range(1,47):open(f'/home/claude/app/vb/{t}.js','w').write(f'(window.VBD??={{}})[{t-1}]='+json.dumps(H.get(t,{}),ensure_ascii=False,separators=(',',':'))+';\n')
    open('/home/claude/app/vbn.js','w').write('// 변형 문제의 유형: 이름, 자료가 있는 단원, 쓰이는 [단원, 개념], 문제 수. 문제는 vb/번호.js (만드는 도구: tools/var)\nconst VF='+json.dumps(IDX,ensure_ascii=False,separators=(',',':'))+';\n')
    S=set()
    for f in FAM.values():
        for q in f.L:
            for x in [q.get('m'),*(q.get('m2') or []),*[r for i,r in enumerate(q.get('rx') or []) if i%2==0],q.get('f'),q.get('g'),*[o[0][1:] for o in (q.get('o') or []) if isinstance(o,list) and o[0][0]=='§'],*[p[0] for p in q.get('p') or []]]:
                if x and x!='?':S.add(x)
    json.dump(sorted(S),open('smi.json','w'));print('구조식',len(S))
