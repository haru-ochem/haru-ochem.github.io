p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("vr:{},rev:0}","vr:{},mm:{},mc:[],bz:null,rev:0}")
# 1. 이어 온 날: 쉬는 날을 둘까지 모아 둠
i=s.index("const streakDays=()=>{");j=s.index("\n",i)
s=s[:i]+"""// 이어 온 날. 7일을 채울 때마다 쉬는 날이 하나 생기고 둘까지 모임
const streak=()=>{let n=0,free=2,since=0,i=G.days[day()]?.q?0:-1;for(;i>-400;i--){if(G.days[day(i)]?.q){n++;if(++since>=7&&free<2){free++;since=0}continue}let g=1;while(g<free&&!G.days[day(i-g)]?.q)g++;if(g<=free&&G.days[day(i-g)]?.q){free-=g;since=0;i-=g-1}else break}return{n,free}},streakDays=()=>streak().n;"""+s[j:]
# 2. 기억 모형
mem=r"""
// ───────── 기억 모형: 망각곡선(FSRS)으로 개념마다 다시 볼 날을 정함 ─────────
// [S 기억이 버티는 날, D 어려운 정도, 마지막으로 본 날, 본 횟수, 틀린 날]. S일이 지나면 떠올릴 확률이 90%로 내려옴
const FW=[.40255,1.18385,3.173,15.69105,7.1949,.5345,1.4604,.0046,1.54575,.1192,1.01925,1.9395,.11,.29605,2.2698,.2315],FF=19/81,dn=(d=day())=>Math.round(new Date(d+'T12:00Z')/864e5),
  inD=x=>Math.min(10,Math.max(1,x)),D0=g=>inD(FW[4]-Math.exp(FW[5]*(g-1))+1),recall=(m,n=dn())=>(1+FF*Math.max(0,n-m[2])/m[0])**-.5,
  // 시험이 있으면 남은 날의 20%보다 뜸하게 보지 않음
  capD=()=>{const x=nextEx(),d=x?dleft(x[1]):0;return d>0?Math.max(1,Math.round(d*.2)):365},gapOf=(m,cap=capD())=>Math.max(1,Math.min(Math.round(m[0]),cap)),
  seenC=t=>{const L=LES[t],o={};L.forEach((l,i)=>{if(!lesDone(t,i))return;const d=G.les[lesKey(t,i)]||G.done[t];if(d&&(!o[l.c]||d>o[l.c]))o[l.c]=d});return o},
  memOf=(t,c)=>{const m=G.mm[t+'-'+c];if(m)return m;const d=seenC(t)[c];return d?[FW[2],D0(3),dn(d),0]:null};
// g 1 틀림, 2 겨우 맞음, 3 맞음. 하루에 한 번만 늘어나고, 그날 틀리면 줄어듦
function memUp(t,c,g){const n=dn(),m=memOf(t,c);if(!m)return null;const was=gapOf(m,365),fail=(S,D,r)=>Math.min(S,Math.max(.4,D**-FW[12]*((S+1)**FW[13]-1)*Math.exp(FW[14]*(1-r))*FW[11]));let[S,D,d,k,w]=m;const r=recall(m,n);
  if(!k&&d===n){S=FW[g-1];D=D0(g)}else if(d===n){if(g>1||w===n)return null;S=fail(S,D,1)}
  else{S=g===1?fail(S,D,r):S*(1+(11-D)*S**-FW[9]*(Math.exp(FW[10]*(1-r))-1)*(g===2?FW[15]:1)*Math.exp(FW[8]));D=inD(FW[7]*D0(4)+(1-FW[7])*(D-FW[6]*(g-3)*(10-D)/9))}
  const o=G.mm[t+'-'+c]=[+Math.min(365,S).toFixed(2),+D.toFixed(2),n,k+1,g===1?n:w||0];return[was,gapOf(o,365)]}
// 배운 개념을 잊기 쉬운 것부터
const memAll=()=>{const n=dn(),cap=capD(),L=[];for(let t=0;t<N;t++){const o=seenC(t);for(const c in o){const m=G.mm[t+'-'+c]||[FW[2],D0(3),dn(o[c]),0];L.push({t,c:+c,m,r:recall(m,n),at:m[2]+gapOf(m,cap)})}}return L.sort((a,b)=>a.r-b.r)},
  memDue=()=>{const n=dn();return memAll().filter(x=>x.at<=n)},
  // 며칠 쉬고 오면 다섯 문제로 가볍게
  revN=()=>[1,2,3].some(i=>G.days[day(-i)]?.q)||G.days[day()]?.q?10:5,revCnt=()=>{const k=new Set(due().map(m=>m.topic+'-'+m.q.card)),n=k.size+memDue().filter(x=>!k.has(x.t+'-'+x.c)).length;return n?Math.min(revN(),Math.max(5,n)):0};
"""
R("\n// ───────── 영어 발음 ─────────",mem+"\n// ───────── 영어 발음 ─────────")
# 3. 채점할 때 기억을 고침
R("days:clone(G.days)};if(q.kt)","days:clone(G.days),mm:clone(G.mm)};if(s.kd==='bz'){const d=mark();d.q++;d.ok=(d.ok||0)+(ok?1:0);if(q.vk)vMark(q.vk,q.vi,ok);s.graded={ok,pick,pts};s.log.push({q,t,pick,ok,pts});s.pop=true;s.res.push({t,ok});s.hit=ok?(s.hit||0)+1:0;buzz(ok);SOUND.play(ok?'right':'wrong',s.hit-1);save();render();setTimeout(()=>{if(S===s&&s.stage==='quiz'&&s.graded)step()},ok?450:1500);return}if(q.kt)")
R("  s.graded={ok,pick,pts};s.log.push({q,t,pick,ok,pts});s.pop=true;s.res.push({t,ok});s.hit=ok?(s.hit||0)+1:0;if(s.mode!=='exam'","  if(!word&&!pl&&s.kind!=='dev'&&q.card!=null&&!s.slot?.re){const r=memUp(t,q.card,ok?q.hinted||q.cut!=null||q.options?.length===2?2:3:pts?2:1);if(r)(s.ml??=[]).push([t,q.card,...r])}\n  s.graded={ok,pick,pts};s.log.push({q,t,pick,ok,pts,re:s.slot?.re});s.pop=true;s.res.push({t,ok});s.hit=ok?(s.hit||0)+1:0;if(s.mode!=='exam'")
R("G.days=s.undo.days;s.res.pop()","G.days=s.undo.days;G.mm=s.undo.mm;s.res.pop()")
# 4. 복습에서 틀리면 몇 문제 뒤에 다른 모습으로 한 번 더(맞힐 때까지 한 번)
R("  if(s.vp&&s.i<s.vp.n-1)","  if(s.kd==='rev'&&g&&!g.ok&&s.slot&&!s.slot.re){const x=varNow(s.q,s.qt);s.queue.splice(Math.min(s.i+4,s.queue.length),0,x?{...x,re:1}:{topic:s.slot.topic,re:1,q:mix(pure(s.q))})}\n  if(s.vp&&s.i<s.vp.n-1)")
R("if(s.kd==='mix')mark('m');","if(s.kd==='mix')mark('m');if(s.kd==='rev')mark('v');sparkle(s);")
# 5. 오늘의 복습, 1분 도전, 분자 도감
new=r"""
// ───────── 오늘의 복습: 잊을 때가 된 개념을 새 문제로, 단원과 방식을 섞어서 ─────────
async function daily(){dir=1;const v=V,n=revN(),ms=due().slice(0,4),used=new Set(ms.map(m=>m.topic+'-'+m.q.card)),all=memAll(),d=dn();let D=all.filter(x=>x.at<=d&&!used.has(x.t+'-'+x.c)).slice(0,n-ms.length);
  if(D.length+ms.length<5)D=D.concat(all.filter(x=>x.at>d&&x.m[2]<d&&!used.has(x.t+'-'+x.c)).slice(0,5-D.length-ms.length));const Q=ms.map(m=>({topic:m.topic,miss:m,r:0,ty:m.q.type}));
  try{const F=x=>famsAt(x.t,x.c).filter(k=>famOpen(k)),B={};await Promise.all([...new Set(D.map(x=>x.t))].map(async t=>{B[t]=await getQb(t)}));await famLoad(D.flatMap(F)).catch(()=>{});
    for(const x of D){const u=pickRev(x,B[x.t],F(x),Q);if(u)Q.push({...u,r:x.r})}}catch{v.qErr=NOQ;if(V===v&&!S)render();return}
  if(!Q.length)return;// 첫 문제는 자신 있게, 그다음은 단원과 방식이 이어지지 않게
  const O=[];let L=[...Q].sort((a,b)=>b.r-a.r);O.push(L.shift());while(L.length){const p=O.at(-1),w=u=>(u.topic===p.topic?4:0)+((u.ty||u.q?.type)===(p.ty||p.q?.type)?2:0)+Math.random();L.sort((a,b)=>w(a)-w(b));O.push(L.shift())}
  S=fresh('review',{title:'오늘의 복습',kind:'drill',kd:'rev',from2:'home',queue:O});load()}
// 떠올리기 어려울 때는 한 단계 쉽게, 단단할 때는 한 단계 어렵게(열에 여덟아홉을 맞히는 정도)
function pickRev(x,L,F,Q){const{t,c,m,r}=x,s=Math.min(5,Math.max(1,(G.lv[t]||1)+1+(r<.8||m[0]<4?-1:m[0]>20?1:0))),done=G.qb[t]||{},ty=Q.slice(-2).map(u=>u.ty||u.q?.type),
    B=L.filter(o=>o.c===c&&okQ(t,o)&&!Q.some(u=>u.q?.qid===o.id)).map(o=>({w:Math.abs(o.s-s)*3+(done[(o.s-1)+o.id]===1?6:0)+(ty.includes(o.t)?2:0)+Math.random()*3,f:()=>({topic:t,q:{...mix(toQ(t,o)),step:o.s-1}})})),
    W=F.filter(k=>VBL[VF[k][1]-1]?.[k]).flatMap(k=>{const sn=vSeen(k),V0=VBL[VF[k][1]-1][k];return shuffle([...V0.keys()].filter(i=>!sn.has(String(i)))).slice(0,6).map(i=>({w:Math.abs(V0[i].s-s)*3+(m[3]%2?0:4)+(ty.includes(V0[i].t)?2:0)+Math.random()*3,f:()=>toV(k,i,t)}))});
  return[...B,...W].sort((a,b)=>a.w-b.w)[0]?.f()||null}
// 1분 도전: 배운 곳의 짧은 고르기 문제를 60초 동안
async function blitz(){dir=1;const v=V,K=shuffle(Object.keys(VF).filter(k=>famOpen(k))).slice(0,14),Q=[];try{await famLoad(K)}catch{v.qErr=NOQ;if(V===v&&!S)render();return}
  for(const k of K){const L=VBL[VF[k][1]-1][k];Q.push(...shuffle([...L.keys()].filter(i=>L[i].t==='choice'&&L[i].s<=3&&L[i].q.length<90)).slice(0,5).map(i=>[k,i]))}if(!Q.length)return;
  const O=[];let p='';for(const L=shuffle(Q);L.length&&O.length<40;){let i=L.findIndex(x=>x[0]!==p);if(i<0)i=0;const[k,j]=L.splice(i,1)[0];p=k;O.push(toV(k,j,vTop(k,null)))}
  const s=S=fresh('review',{title:'1분 도전',kind:'drill',kd:'bz',queue:O,end:Date.now()+6e4});load();const w=setInterval(()=>{if(S!==s||s.stage!=='quiz')return clearInterval(w);const x=Math.max(0,Math.ceil((s.end-Date.now())/1000)),e=$('#clock');if(e){e.textContent=mmss(x);e.classList.toggle('late',x<11)}if(!x){clearInterval(w);bzEnd(s)}},250)}
function bzEnd(s){const n=s.log.filter(x=>x.ok).length;s.best=G.bz?.[0]||0;if(n>s.best)G.bz=[n,day()];s.graded=null;s.stage='result';SOUND.play('done');sparkle(s);save();render()}
// 하루의 첫 공부를 마치면 이어 온 날을 한 번 보여 줌
const FLAME='M12 3c.6 3.400 4.800 5.200 4.800 10a4.800 4.800 0 0 1-9.600 0c0-1.700.700-2.900 1.600-3.900.300 1.500 1 2.200 1.700 2.400C10.200 8.500 10.500 5.300 12 3z',MILE=[3,7,14,30,50,100,200,365];
function sparkle(s){const d=mark();if(d.z||!d.q&&!d.l)return;d.z=1;if(!d.q)d.q=0;const n=streakDays();if(n>0)s.sk=n}
const skLine=s=>s.sk>0&&h('p.skl'+(MILE.includes(s.sk)?'.big':''),null,h('i',{html:ICO(FLAME)}),MILE.includes(s.sk)?`${s.sk}일을 채웠어요`:s.sk===1?'오늘부터 다시 하루씩':`${s.sk}일째 이어 가고 있어요`);
// 오늘 할 일을 모두 마치면 분자 하나
function cardOpen(i,isNew){const[c,n,k]=CARDS[i],m=h('div.mol');drawer(isNew?'새로 만난 분자':'분자 도감',h('div.mcard',null,m,h('b',{lang:'en'},n),h('p',{rich:k}),h('div.nav',null,s3Able(c).length>0&&btn('입체로 보기',()=>open3([[c,n]],0),'alt'),btn(isNew?'도감 보기':'닫기',()=>{$('.sheet')?.remove();if(isNew){dir=1;S=null;V={tab:'ref',tool:'mol'};render()}else fit()}))));fig(m,c+'!',innerHeight<700?110:150);fit()}
function cardGet(){const d=mark();if(d.mc==null){const i=CARDS.findIndex((_,i)=>!G.mc.includes(i));if(i<0)return cardOpen(G.mc.at(-1));d.mc=i;G.mc.push(i);SOUND.play('done');save();render();return cardOpen(i,1)}cardOpen(d.mc,1)}
function Cards(){const per=innerHeight<700?6:innerHeight<800?8:10,mx=Math.max(0,Math.ceil(CARDS.length/per)-1),pg=Math.min(V.pg||0,mx),n=G.mc.length,L=[...G.mc].reverse().concat(CARDS.map((_,i)=>i).filter(i=>!G.mc.includes(i))).slice(pg*per,pg*per+per);
  return[toolBar('분자 도감',h('span.small',null,`${n} / ${CARDS.length}`)),h('section.pad.grow',null,h('div.mgrid',null,L.map(i=>G.mc.includes(i)?h('button',{on:()=>cardOpen(i),'aria-label':CARDS[i][1]},h('div.mol',{draw:['~'+CARDS[i][0],44]}),h('span.small.cut',{lang:'en'},CARDS[i][1])):h('div.lk',null,h('i',{html:ICO('M7 11V8a5 5 0 0 1 10 0v3M5 11h14v9H5z')})))),n<1&&h('p.small',null,'오늘 할 일을 모두 마치면 하루에 하나씩 모여요.'),h('div.nav.same',null,btn('이전',()=>{dir=-1;V.pg=pg-1;render()},'alt',{disabled:pg<1}),btn('다음',()=>{dir=1;V.pg=pg+1;render()},'alt',{disabled:pg>=mx})))]}
"""
R("function PMiss(){",new.strip('\n')+"\nfunction PMiss(){")
R("list:NoteList,star:Stars}","list:NoteList,star:Stars,mol:Cards}")
open(p,'w').write(s)
