p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
R("fo?()=>{dir=1;V={tab:'unit',t:V.t,p:'var',vu:","()=>{dir=1;V={tab:'unit',t:V.t,p:'var',sg:1,vu:")
R(",vt:t};render()}:null),ROW1(IC.test",",vt:t};render()}),ROW1(IC.test")
R("F=famsAt(t),fo=F.some(k=>famOpen(k,t)),u=G.exams","F=famsAt(t),u=G.exams")
R("['변형 훈련',()=>{V={tab:'ex',p:'var'}}],...U.map((u,i)=>['변형: '+u[0],()=>{V={tab:'ex',p:'var',vu:i}}])","['변형 골라 풀기',()=>{V={tab:'ex',p:'var'}}],['변형 유형별',()=>{V={tab:'ex',p:'var',sg:1}}],...U.map((u,i)=>['변형: '+u[0],()=>{V={tab:'ex',p:'var',sg:1,vu:i}}])")
R("()=>{V={tab:'ex',p:'var',vu:U.findIndex","()=>{V={tab:'ex',p:'var',sg:1,vu:U.findIndex")
open(p,'w').write(s)
p='/home/claude/app/index.html';s=open(p).read()
R(".vsub[hidden]{display:none}",".vsub[hidden]{display:none}.vpk>.item{border-top:1px solid var(--line)}.vpk>.item:first-child{border-top:0}")
open(p,'w').write(s)
