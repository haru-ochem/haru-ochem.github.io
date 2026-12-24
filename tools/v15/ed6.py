p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("['찾기',()=>{V={tab:'ref',f:'SN2'}}]","...Array.from({length:Math.ceil(CARDS.length/6)},(_,k)=>['분자 도감 '+(k+1),()=>{V={tab:'ref',tool:'mol',pg:k}}]),['찾기',()=>{V={tab:'ref',f:'SN2'}}]")
open(p,'w').write(s)
