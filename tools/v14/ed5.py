p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
R("P=[...ts].sort((a,b)=>w(a)-w(b)).slice(0,6);let Q=[];\n  try{const A=await Promise.all(P.map(t=>getQb(t)));","P=[...ts].sort((a,b)=>w(a)-w(b)).slice(0,6),vw=shuffle(Object.keys(VF).filter(k=>famOpen(k)&&(vWeak(k)||vMiss(k).size))).slice(0,2);let Q=[];\n  try{const A=await Promise.all(P.map(t=>getQb(t)));if(vw.length)await famLoad(vw);for(const k of vw){const sn=vSeen(k),fr=[...Array(VF[k][3]).keys()].filter(i=>!sn.has(String(i))),i=fr.length?pick(fr):+[...vMiss(k)][0]||0;Q.push(toV(k,i,vTop(k,null)))}")
R("// 섞어 풀기: 틀린 것 셋까지, 나머지는","// 섞어 풀기: 틀린 것 셋까지, 약한 유형의 새 변형 둘까지, 나머지는")
R("    innerHeight>=700&&h('div.sech',null,h('h2',null,'단원 진도'))","    vk.length>0&&[h('div.sech',null,h('h2',null,'약한 유형')),h('div.list',null,vk.map(k=>h('button.item',{on:()=>vGo({...VF0,u:null,F:[k]},VF[k][0])},h('span',null,h('b.cut',{rich:VF[k][0]})),h('span.small.nw',null,`${G.vr[k][0]}문제 중 ${G.vr[k][1]}개`))))],\n    innerHeight>=700&&h('div.sech',null,h('h2',null,'단원 진도'))")
R("slice(0,innerHeight<700?2:3);\n  return[bar(h('button.back',{on:()=>{dir=-1;V={tab:'home'};render()}},chev(),h('span',null,'공부 기록'))","slice(0,innerHeight<700?2:3),vk=Object.keys(VF).filter(vWeak).sort((a,b)=>G.vr[a][1]/G.vr[a][0]-G.vr[b][1]/G.vr[b][0]).slice(0,innerHeight<700?1:2);\n  return[bar(h('button.back',{on:()=>{dir=-1;V={tab:'home'};render()}},chev(),h('span',null,'공부 기록'))")
open(p,'w').write(s)
