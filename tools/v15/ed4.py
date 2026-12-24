p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("  else{S=g===1?fail(S,D,r):S*(1+","  // 고르기는 찍어 맞힐 수도 있으므로 한 번에 두 배 넘게는 늘리지 않음\n  else{S=g===1?fail(S,D,r):Math.min(Math.max(S,n-d)*2,S*(1+")
R("Math.exp(FW[8]));D=inD(","Math.exp(FW[8])));D=inD(")
R("let D=all.filter(x=>x.at<=d&&!used.has(x.t+'-'+x.c)).slice(0,n-ms.length);\n  if(D.length+ms.length<5)D=D.concat(all.filter(x=>x.at>d&&x.m[2]<d&&!used.has(x.t+'-'+x.c)).slice(0,5-D.length-ms.length));",
"const free=x=>!used.has(x.t+'-'+x.c),per={},turn=L=>{const a=[],b=[];for(const x of L)(per[x.t]=(per[x.t]||0)+1)>2?b.push(x):a.push(x);return[...a,...b]},\n    // 잊기 쉬운 것부터, 한 단원에서 둘까지 먼저. 남은 자리가 있으면 곧 잊을 것을 당겨 옴\n    D=[...turn(all.filter(x=>x.at<=d&&free(x))).slice(0,n+8),...(all.filter(x=>x.at<=d).length+ms.length<5?all.filter(x=>x.at>d&&x.m[2]<d&&free(x)).slice(0,8):[])],want=Math.max(5,Math.min(n,ms.length+D.filter(x=>x.at<=d).length));")
R("for(const x of D){const u=pickRev","for(const x of D){if(Q.length>=want)break;const u=pickRev")
R("s.log.map((r,i)=>h('button'+(r.ok?'.r'","s.log.map((r,i)=>r.re?null:h('button'+(r.ok?'.r'")
R("innerHeight>=800&&h('div.sech',null,h('h2',null,'단원 진도')),innerHeight>=800&&","innerHeight>=900&&h('div.sech',null,h('h2',null,'단원 진도')),innerHeight>=900&&")
R("`${s.kind==='var'?'변형 ':''}${s.i+1} / ${nq}`","s.kd==='bz'?`${s.log.filter(x=>x.ok).length}개`:`${s.kind==='var'?'변형 ':''}${s.i+1} / ${nq}`")
R("f=(s.i+(s.graded?1:0))/nq;r=","f=s.kd==='bz'?Math.max(0,(s.end-Date.now())/6e4):(s.i+(s.graded?1:0))/nq;r=")
open(p,'w').write(s)
