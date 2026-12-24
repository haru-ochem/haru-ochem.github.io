import re
p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    if s.count(a)!=n:print('!!',s.count(a),a[:100])
    s=s.replace(a,b)
BAN="!G.banned.includes(o.q.slice(0,60)+'|'+(o.t==='choice'&&o.m||o.id))"
R("const okQ=(t,o)=>o.t!=='essay'&&"+BAN+"&&!(o.need!=null&&!lesDone(t,o.need));","// 아직 안 배운 말이 든 문제는 배울 때까지 미룸. N은 먼저 배울 뒤 단원, U는 같은 단원에서 먼저 배울 수업\nconst okN=(o,max=-1)=>o.N==null||o.N<=max||learned(o.N),okQ=(t,o,max)=>o.t!=='essay'&&"+BAN+"&&okN(o,max)&&(o.U==null||lesDone(t,o.U)),tpl=q=>q.replace(/[\\d(].*/,'').slice(0,28);")
R("A=(await getQb(t)).filter(o=>okQ(t,o)&&!(o.need>s.li)&&cs.includes(o.c)&&o.s<=4);B=shuffle(A).sort((a,b)=>v(a)-v(b)||a.s-b.s).slice(0,Math.max(2,4-own.length)).sort((a,b)=>a.s-b.s)","A=shuffle((await getQb(t)).filter(o=>o.t!=='essay'&&"+BAN+"&&okN(o)&&!(o.U>s.li&&!lesDone(t,o.U))&&cs.includes(o.c)&&o.s<=4)).sort((a,b)=>v(a)-v(b)||a.s-b.s),n=Math.max(2,4-own.length),D=new Set;for(const o of A)if(B.length<n&&!D.has(tpl(o.q))){D.add(tpl(o.q));B.push(o)}for(const o of A)if(B.length<n&&!B.includes(o))B.push(o);B.sort((a,b)=>a.s-b.s)")
R("L=(await getQb(t)).filter(o=>o.t!=='essay'&&"+BAN+"&&cardSeen(t,o.c))}catch","L=(await getQb(t)).filter(o=>okQ(t,o)&&cardSeen(t,o.c))}catch")
R("L=(await getQb(t)).filter(o=>o.t!=='essay'&&o.s>=2&&o.s<=5&&"+BAN+")}catch","L=(await getQb(t)).filter(o=>o.t!=='essay'&&o.s>=2&&o.s<=5&&okN(o)&&"+BAN+")}catch")
R("L=(await getQb(t)).filter(o=>o.t==='choice'&&o.s>=2&&o.s<=4&&","L=(await getQb(t)).filter(o=>o.t==='choice'&&o.N==null&&o.s>=2&&o.s<=4&&")
R("const P=Q[t-a].filter(o=>o.t!=='essay'&&o.c===c&&","const P=Q[t-a].filter(o=>o.t!=='essay'&&okN(o,U[u][3]-1)&&o.c===c&&")
R("getQb(t).then(L=>L.filter(o=>o.t!=='essay'&&f(o)&&","getQb(t).then(L=>L.filter(o=>o.t!=='essay'&&okN(o)&&f(o)&&")
R("const L=(await getQb(u.topic)).filter(o=>o.t!=='essay'&&o.s>=4&&","const L=(await getQb(u.topic)).filter(o=>o.t!=='essay'&&okN(o,Math.max(...Q.map(x=>x.topic)))&&o.s>=4&&")
R("h('span',{rich:g.ko})))),\n    L?.x","h('span',{rich:koOf(g)})))),\n    L?.x")
R("// 개념 하나만 펼쳐 봄","// 우리말로 옮기면 소리만 남는 말은 뜻풀이를 보여 줌\nconst koOf=g=>/[가-힣]/.test(g.ko)||!(WD[wk(g.en)]?.d||PLAIN[wk(g.en)])?g.ko:(WD[wk(g.en)]?.d||PLAIN[wk(g.en)]).split('. ')[0];\n// 개념 하나만 펼쳐 봄")
R("[g.ko,WD[wk(g.en)]?.d||PLAIN[wk(g.en)]].filter(Boolean).join('. ')","[/[가-힣]/.test(g.ko)&&g.ko,WD[wk(g.en)]?.d||PLAIN[wk(g.en)]].filter(Boolean).join('. ')||g.ko")
R("{rich:`${g.ko}, ${g.t+1}번 주제`}","{rich:koOf(g)}")
R("function tapText(el,text){el.replaceChildren(...pieces(text).map(([t,x])=>{const e=h('span',{rich:t});","function tapText(el,text){const long=/\\S{25}/.test(text);el.replaceChildren(...pieces(text).map(([t,x])=>{const e=h('span',{rich:long?t:t.replace(/-(?=[\\w(]|$)/g,'-\\u2060')});")
open(p,'w').write(s)
p='/home/claude/app/draw.js';s=open(p).read()
R("function rich(el,t){t=String(t);","function rich(el,t){t=String(t).replace(/[^\\s가-힣]+/g,w=>w.length>24||!/[A-Za-z]/.test(w)?w:w.replace(/([\\w)\\]])-(?=[\\w(\\[])/g,'$1-\\u2060'));")
open(p,'w').write(s)
