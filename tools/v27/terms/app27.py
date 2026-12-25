p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
R("id:`${x.n}|${r[0]}|${H[j+1]}`","id:`${TNO(x)}|${TOL(x,r[0])}|${TOL(x,H[j+1])}`")
R("const factsOf=x=>","const TNO=x=>OLDT[x.n]?.[0]??x.n,TOL=(x,v)=>{const m=OLDT[x.n]?.[1];return m?.[v]??(m&&v.includes(', 전자쌍 ')?v.split(', 전자쌍 ').map(w=>m[w]??w).join(', 전자쌍 '):v)};\nconst factsOf=x=>")
R("z=G.tx?.[x.n]","z=G.tx?.[TNO(x)]",2)
R("z=(G.tx??={})[s.X[0].n]","z=(G.tx??={})[TNO(s.X[0])]");R("G.tx[s.X[0].n]=","G.tx[TNO(s.X[0])]=")
s=s.replace("x.n==='고리 모양 전이상태'","x.n==='고리형 협동 반응의 규칙'").replace("'이름 짓는 말':1,'고리와 의자':2","'명명법의 어간':1,'고리 무리와 A값':2").replace("'몸속의 반응','고리 모양 전이상태의 반응'","'대사','고리형 협동 반응'").replace("key=x.n==='고리 모양 전이상태'","key=x.n==='고리형 협동 반응의 규칙'")
open(p,'w').write(s)
r='/home/claude/app/ref.js';t=open(r).read();t=t.replace("'CH3','치환기 끝'","'CH3','methyl 치환기'");open(r,'w').write(t)
