p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    if s.count(a)!=n:print('!!',s.count(a),a[:100])
    s=s.replace(a,b)
R("""a.no?.includes(x)?'.w':''),{rich:x,on:()=>{if(a.ok)return;""","""a.no?.includes(x)?'.w':''),{on:()=>{if(a.ok)return;""")
i=s.index("a.msg='아니에요. 위를 다시 보고 골라 보세요.'}");j=s.index("render()}})",i)
s=s[:j]+"render()}},h('span',{rich:x}))"+s[j+len("render()}})"):]
R("function Ready(){","function Ready(){");R("return h('section.pad.grow',null,h('div.head',null,h('h1.h.big',null,x.title)","return h('section.pad.grow.card',null,h('div.head',null,h('h1.h.big',null,x.title)")
R("범위는 ${of.length>1?`${of[0]+1}번부터 ${of.at(-1)+1}번까지`:`${of[0]+1}번`}예요.","범위는 ${of.length>1?`${of[0]+1}~${of.at(-1)+1}단원`:`${of[0]+1}단원`}이에요.")
R("if(L)Q.push({topic:t,q:mix(ownQ(L.c,pick(L.q)))})}","if(L)Q.push({topic:t,q:mix(ownQ(L.c,pick(L.q)))});for(const t of shuffle([...old]).slice(0,Math.max(0,6-Q.length))){const L=pick(LES[t].filter(L=>L.q));Q.push({topic:t,q:mix(ownQ(L.c,pick(L.q)))})}}")
R("맞음, 틀림, 주제 끝에서 나요","맞거나 틀릴 때, 수업을 마칠 때 나요")
R("'주제 보기')","'단원 보기')");R("'이 주제 다시 보기'","'이 단원 보기'");R("넣으면 주제마다 맞는","넣으면 단원마다 맞는")
open(p,'w').write(s)
