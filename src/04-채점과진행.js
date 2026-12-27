// ───────── 공부 흐름 ─────────
const fresh=(mode,o)=>({mode,stage:'quiz',seen:[],i:0,queue:[],res:[],log:[],talk:[],...o});
function review(){dir=1;const q=shuffle(dueNow()).map(m=>({topic:m.topic,miss:m}));if(!q.length)return;S=fresh('review',{title:'틀린 문제',kind:'drill',from2:'home',queue:q});load()}
// 주간 복습: 틀린 것, 이번 주에 배운 개념, 지난 단원, 낱말
const weekly=(n=weekDue()??0)=>gate('w'+week(n)[0],'주간 복습',()=>newWeek(n));
function newWeek(n){dir=1;const w=weekSum(n),ts=w.ts.length?w.ts:[Math.max(0,Math.min(nowCh(),LAST))],old=T.map((_,t)=>t).filter(t=>learned(t)&&!ts.includes(t)),D=week(n),Q=[];
  for(const m of[...G.miss].sort((a,b)=>(ts.includes(b.topic)-ts.includes(a.topic))||a.box-b.box).slice(0,4))Q.push({topic:m.topic,miss:m});
  const own=shuffle(ts.flatMap(t=>LES[t].flatMap((L,i)=>lesDone(t,i)||!w.ts.length&&i===0?(L.q||[]).map(q=>[t,L.c,q]):[]))).slice(0,old.length?5:6);for(const[t,c,q]of own)Q.push({topic:t,q:mix(ownQ(c,q))});if(old.length){const t=pick(old),L=pick(LES[t].filter(L=>L.q));if(L)Q.push({topic:t,q:mix(ownQ(L.c,pick(L.q)))});for(const t of shuffle([...old]).slice(0,Math.max(0,6-Q.length))){const L=pick(LES[t].filter(L=>L.q));Q.push({topic:t,q:mix(ownQ(L.c,pick(L.q)))})}}
  const bag=[...w.words.map(x=>({...GLOSS.find(g=>g.en.toLowerCase()===x.en.toLowerCase()),...x})),...shuffle(GLOSS.filter(g=>ts.includes(g.t)&&open1(g)))].filter((x,i,a)=>a.findIndex(y=>y.en.toLowerCase()===x.en.toLowerCase())===i);for(const x of bag.slice(0,3))Q.push({topic:x.t??ts[0],word:x});
  S=fresh('week',{title:n<0?'지난주 복습':'주간 복습',stage:'recap',page:0,w,mon:D[0],D,queue:Q});render()}
const EX={mid:{title:'중간 모의시험',of:()=>G.plan?.mid||[0,1,2,3,4,5,6,7],n:10,step:2},fin:{title:'기말 모의시험',of:()=>G.plan?.fin||[...Array(Math.min(N,Math.max(16,G.topic))).keys()],n:10,step:2},mon:{title:'누적 시험',of:()=>{const a=T.map((_,t)=>t).filter(learned);return a.length?a:[0]},n:15,step:1},unit:{title:'단원 시험',of:()=>[S?.ct||0],n:8,step:2}};
const exam=k=>gate(k,EX[k].title,()=>newExam(k));
function newExam(k){const x=EX[k],of=x.of(),L=!!G.exL,n=L?25:x.n;let q=[];while(q.length<n)q.push(...shuffle([...of]));q=q.slice(0,n).sort((a,b)=>a-b);dir=1;S=fresh('exam',{kind:k,title:x.title,stage:'ready',long:L,queue:[...q.map(topic=>({topic})),...(L?[{topic:of[0],ess:1},{topic:of.at(-1),ess:1}]:[])],timed:L||!!G.timed});render()}
// 모의시험 문제: 주제마다 하나씩, 응용 단계 이상에서. 둘에 하나는 전공책 수준의 새 문제. 못 받으면 앱 안의 문제로
async function examFill(Q){const seen=new Set();{const E=Q.filter(u=>u.ess),ts=[...new Set(Q.map(u=>u.topic))],mx=Math.max(...ts);if(E.length)try{const h2=Math.ceil(ts.length/2),one=async P=>{const W=P.map(t=>[Math.random()**(1/LES[t].length),t]).sort((a,b)=>b[0]-a[0]);for(const[,t]of W){const o=pick((await getQb(t)).filter(o=>o.t==='essay'&&okN(o,mx)));if(o)return[t,o]}},A=[await one(ts.slice(0,h2)),await one(ts.slice(h2).length?ts.slice(h2):ts)];E.forEach((u,i)=>{const x=A[i];if(x)Object.assign(u,essayQ(...x));else Q.splice(Q.indexOf(u),1)})}catch{for(const u of E)Q.splice(Q.indexOf(u),1)}}try{await Promise.all(Q.map(async(u,i)=>{if(u.q)return;const L=(await getQb(u.topic)).filter(o=>o.t!=='essay'&&okN(o,Math.max(...Q.map(x=>x.topic)))&&o.s>=4&&!G.banned.includes(o.q.slice(0,60)+'|'+(o.t==='choice'&&o.m||o.id))),v=G.qb[u.topic]||{},A=shuffle(L.filter(o=>/-T/.test(o.id)===(i%2===0))),o=[...A,...shuffle(L)].sort((a,b)=>(v[(a.s-1)+a.id]===1)-(v[(b.s-1)+b.id]===1)).find(o=>!seen.has(o.id));if(o){seen.add(o.id);u.q={...mix(toQ(u.topic,o)),step:o.s-1}}}))}catch{}}
const mmss=x=>`${Math.floor(x/60)}:${String(x%60).padStart(2,'0')}`;
function Ready(){const s=S,x=EX[s.kind],of=x.of(),min=s.long?75:Math.round(x.n*2);return h('section.pad.grow.card',null,h('div.head',null,h('h1.h.big',null,x.title),h('p',null,`${s.long?'25문제와 서술형 2문제':x.n+'문제'}, 범위는 ${of.length>1?`${of[0]+1}~${of.at(-1)+1}단원`:`${of[0]+1}단원`}이에요.`)),h('div.segc',{role:'group','aria-label':'시험 길이'},[['짧게',false],['실제 시험처럼',true]].map(([n,z])=>h('button'+(s.long===z?'.on':''),{'aria-pressed':String(!!s.long===z),disabled:!!s.wait,on:()=>{if(s.long===z)return;G.exL=z;save();newExam(s.kind);dir=0;render()}},n))),h('ul.sum',null,h('li',null,'다 풀 때까지 정답을 알려 주지 않아요.'),h('li',null,'응용 단계와 전공책 문제에서 골고루 나와요.'),h('li',null,'그리기, 순위, 짝짓기는 일부만 맞아도 절반 점수예요.'),h('li',null,'끝나면 번호를 눌러 하나씩 되짚어요.')),
    h('button.item.sw',{role:'switch','aria-checked':String(!!s.timed),on:()=>{s.timed=!s.timed;G.timed=s.timed;save();V.flip=1;V.flipOn=s.timed;render()}},h('span',null,h('b',null,'시간 재기'),h('span.small',null,`${min}분이 지나면 저절로 끝나요`)),h('i.knob')),
    h('div.nav',null,btn(s.wait?'문제를 고르는 중':'시험 시작',async()=>{if(s.wait)return;{s.wait=1;render();await examFill(s.queue);s.wait=0;if(S!==s||s.stage!=='ready')return}s.stage='quiz';if(s.timed)s.end=Date.now()+min*6e4;tick();load()},'go',{disabled:!!s.wait})))}
function tick(){const s=S;clearInterval(tick.t);if(!s?.end)return;tick.t=setInterval(()=>{if(S!==s||s.stage!=='quiz'){clearInterval(tick.t);return}const x=Math.max(0,Math.ceil((s.end-Date.now())/1000)),e=$('#clock');if(e){e.textContent=mmss(x);e.classList.toggle('late',x<60)}if(!x){clearInterval(tick.t);const left=s.queue.slice(s.i);for(const u of left){const q=u.q||(u===s.slot&&s.q)||null;if(q&&!s.log.some(l=>l.q===q))s.log.push({q,t:u.topic,pick:null,ok:false,pts:0});s.res.push({t:u.topic,ok:false})}s.late=true;s.skipped=s.res.length-s.log.length;s.i=s.queue.length;endExam()}},500)}
function endExam(){const s=S,ok=s.log.reduce((a,x)=>a+x.pts,0);exLog(s,ok);G.exams[s.ek||s.kind]={ok,n:s.queue.length,d:day()};doneTest(s);SOUND.play('done');s.stage='result';s.graded=null;save();render()}
// 틀린 까닭: 먼저 짐작하고, 학생이 고칠 수 있음
const KIND=['개념','세기 실수','영어','실수로 누름'],kindOf=q=>q.type==='number'&&/^(0a|1|2|3|4a|15a)/.test(q.g||'')?1:q.inKo||q.g==='w'?2:0;
function load(last){const s=S;s.graded=null;s.err=null;s.sure=0;
  const slot=s.queue[s.i];s.slot=slot;s.qt=slot?slot.topic:s.topic;
  if(!s.i)missLoad(s.queue.flatMap(u=>u.miss?[u.miss]:[]));
  s.q=slot?.word?mix(wordQ(slot.word)):slot?.miss?missAs(slot):slot?.q?slot.q:choose(s,s.qt,s.mode==='exam'?EX[s.kind].step:1,last||(slot?.card!=null?{card:slot.card}:null));s.q.inKo=false;s.q.optKo={};s.q.hinted=0;delete s.q.cut;delete s.q.pad;delete s.q.mine;delete s.q.say;delete s.q.dk;delete s.q.try1;delete s.q.oth;delete s.q.pp;delete s.q.on;delete s.q.tn;delete s.q.ti;delete s.q.ci;delete s.q.cl;delete s.q.sf;nmPaper(s);if(s.q.nm!=null)delete s.q.w;delete s.q.out;s.t0=Date.now();s.q.open=false;dir=1;holdS(s);if(!s.q.kq&&G.tip<4)G.tip++;render();const vk=s.q.vk;if(vk&&VF[vk]&&!VBL[VF[vk][1]-1])famLoad([vk]).then(()=>{if(S===s&&!s.graded)render()}).catch(()=>{})}
function grade(pick,part){const s=S,q=s.q;if(!q||s.graded)return;
  if(s.t0)pace('q',Date.now()-s.t0);const pts=part??(pick===q.answer?1:0),ok=pts===1,t=s.qt,k=s.slot?.miss;
  const pl=s.kind==='place';s.undo={stats:clone(G.stats),miss:clone(G.miss),wrong:clone(G.wrong),days:clone(G.days),gw:clone(G.gw||{}),sf:clone(G.sf||[0,0]),mm:clone(G.mm),nm:clone(G.nm||{}),nr:clone(G.nr||{})};if(s.kd==='bz'){const d=mark();d.q++;d.ok=(d.ok||0)+(ok?1:0);if(q.vk)vMark(q.vk,q.vi,ok);s.graded={ok,pick,pts};s.log.push({q,t,pick,ok,pts});s.pop=true;s.res.push({t,ok});s.hit=ok?(s.hit||0)+1:0;buzz(ok);SOUND.play(ok?'right':'wrong',s.hit-1);save();render();setTimeout(()=>{if(S===s&&s.stage==='quiz'&&s.graded)step()},ok?450:1500);return}if(q.kt)G.kt[q.kt]=ok||G.kt[q.kt]===1?1:0;if(s.kind==='up')moved(ok);
  if(!q.g||/x/.test(q.g)){const u=G.used[t]??=[],k=tagOf(q);if(!u.includes(k))u.push(k)}
  if(ok&&q.card!=null&&q.g!=='w'&&!pl)G.cv[t+'-'+q.card]=1;
  if(q.vk)vMark(q.vk,q.vi,ok);if(q.qid){const m=G.qb[t]??={},k0=q.step+q.qid;m[k0]=ok||m[k0]===1?1:0}
  const word=q.g==='w',dd=mark();dd.q++;dd.ok=(dd.ok||0)+(ok?1:0);if(q.nm!=null)nmMark(q,ok,s.slot?.re);else if(!word&&!pl&&(q.type==='self'||q.sf)){const x=G.sf??=[0,0];x[0]++;x[1]+=pts;dd.sn=(dd.sn||0)+1;dd.so=(dd.so||0)+(ok?1:0)}else if(!word&&!pl){const st=G.stats[t]??={n:0,ok:0};st.n++;if(ok)st.ok++;const w=(G.gw??={})[t]??=['',''];if(w[0].length<10)w[0]+=ok?1:0;w[1]=(w[1]+(ok?1:0)).slice(-10);dd.ts=[...new Set([...(dd.ts||[]),t])]}
  if(k&&!s.slot.re){dd.mq=(dd.mq||0)+1;dd.mo=(dd.mo||0)+(ok?1:0)}if(q.nm!=null&&s.kd==='nm'&&!s.slot?.re)dd.nw=(dd.nw||0)+1;if(q.nm!=null&&(s.nr?.miss||s.kd==='rev')&&!s.slot?.re){dd.nq=(dd.nq||0)+1;dd.no=(dd.no||0)+(ok?1:0)}
  const i=k?G.miss.indexOf(k):G.miss.findIndex(m=>idOf(m.q)===idOf(q));
  if(word||pl||s.slot?.re||q.nm!=null&&!k);else if(!ok){const m=k&&s.slot.nv?{...k,box:0,due:day(1)}:{topic:t,q:pure(q),box:0,due:day(1)};m.f=(i>=0?G.miss[i].f||0:0)+1;if(i>=0)G.miss.splice(i,1);G.miss.unshift(m);
    G.wrong.unshift({d:day(),t,card:q.card,why:q.options&&q.options[pick]?.why||q.say||q.solution,k:kindOf(q)})}
  else if(k&&i>=0){const m=G.miss[i],on=m.due<=day();if(on||!m.box){m.box++;if(m.box>2)G.miss.splice(i,1);else m.due=day(m.box===1?3:7)}if(on)for(const x of G.miss)if(x!==m&&x.topic===m.topic&&x.q.card!=null&&x.q.card===m.q.card&&x.due<=day()){x.box=Math.min(2,x.box+1);x.due=day(3)}}
  if(!word&&!pl&&s.kind!=='dev'&&q.card!=null&&!s.slot?.re){const r=memUp(t,q.card,ok?q.hinted||q.cut!=null||q.options?.length===2?2:3:pts?2:1);if(r)(s.ml??=[]).push([t,q.card,...r])}
  s.graded={ok,pick,pts};s.log.push({q,t,pick,ok,pts,re:s.slot?.re});s.pop=true;s.res.push({t,ok});s.hit=ok?(s.hit||0)+1:0;if(s.mode!=='exam'&&!pl){buzz(ok);SOUND.play(ok?'right':pts?'half':'wrong',s.hit-1)} // 시험 중에는 정답이 드러나지 않게 조용히
  
  save();if(s.mode==='exam'||pl)return step();render();if(G.go2&&ok&&s.kind!=='dev'){const g1=s.graded;setTimeout(()=>{if(S===s&&s.graded===g1&&s.stage==='quiz'&&!$('.sheet'))step()},2000)}}
const NOU=/^(|IHD|units?|ratio|structures?|groups?|원자 수|×)$/;
const numEnd=n=>/[2459]$/.test(String(n))?'예요':'이에요';
// 틀린 문제: 다음 날은 같은 문제, 그다음부터는 같은 유형의 다른 문제. 외운 답이 아니라 원리를 확인하려고
const missF=m=>m.box>0?m.q.vk?[m.q.vk]:(m.q.v||[]).slice(0,2):[],missLoad=L=>famLoad([...new Set(L.flatMap(missF))]).catch(()=>{});
function missAs(u){const m=u.miss,F=missF(m).filter(k=>VBL[VF[k][1]-1]);u.nv=0;if(F.length){const x=varPick(m.q,m.topic,F.sort((a,b)=>likeF(m.q,b)-likeF(m.q,a)).slice(0,1),1)[0];if(x){u.nv=1;return x.q}}return mix(clone(m.q))}
const pure=q=>{const p=clone(q);for(const k of['inKo','optKo','hinted','open','cut','pad','mine','w','out','say','dk','col','try1','oth','pp','on','mine','tn','ti','ci','cl','sf'])delete p[k];return p};
const bump=()=>{while(G.topic<N&&G.done[G.topic])G.topic++};
const buzz=ok=>{if(G.vib===false)return;try{navigator.vibrate?.(ok?10:[12,40,12])}catch{}};
function step(){const s=S,g=s.graded;
  if(s.kind==='place')return placeNext(!!g?.ok);
  if(s.mode==='les'&&g&&!g.ok&&s.slot&&!s.slot.re&&!s.ask0){const x=varNow(s.q,s.qt);s.queue.push(x?{...x,re:1}:{topic:s.slot.topic,re:1,q:mix(pure(s.q))})}
  if((s.kd==='rev'||s.kd==='nm'&&!s.nr?.one)&&g&&!g.ok&&s.slot&&!s.slot.re){const x=s.kd==='nm'?null:varNow(s.q,s.qt);s.queue.splice(Math.min(s.i+4,s.queue.length),0,x?{...x,re:1}:{topic:s.slot.topic,re:1,q:mix(pure(s.q))})}
  if(s.vp&&s.i<s.vp.n-1)s.queue.push(nextV(s,g));
  if(s.kind==='up'&&s.i<UT-1)s.queue.push((g&&!g.ok&&varNow(s.q,s.qt))||nextUp(s));
  if(++s.i<s.queue.length)return load();
  if(s.mode==='les')return lesEnd();
  const ok=s.log.reduce((a,x)=>a+x.pts,0);if(s.mode==='week'){mark('w');G.weeks[s.mon]={ok,n:s.res.length,d:day()}}else if(s.mode==='exam')exLog(s,ok),G.exams[s.ek||s.kind]={ok,n:s.queue.length,d:day()};
  if(s.kind==='unit'&&ok>=UP){s.pass=1;G.done[s.ct]=day();bump()}
  doneTest(s);if(s.kd==='mix')mark('m');if(s.kd==='pre')preSkipEnd(s);if(s.kd==='ch')chEnd(s);if(s.kd==='rev')mark('v');sparkle(s);if(s.from2)mark('r');SOUND.play('done');s.graded=null;s.stage='result';save();render()}
function report(){const s=S;if(!s.q)return;if(s.graded){G.stats=s.undo.stats;G.miss=s.undo.miss;G.wrong=s.undo.wrong;G.days=s.undo.days;G.gw=s.undo.gw;G.sf=s.undo.sf;G.mm=s.undo.mm;G.nm=s.undo.nm;G.nr=s.undo.nr;s.res.pop();s.log.pop()}
  const bad=idOf(s.q);G.miss=G.miss.filter(m=>idOf(m.q)!==bad);G.reports++;G.banned.unshift(bad);for(const t in POOL)POOL[t]=POOL[t].filter(q=>idOf(q)!==bad);save();s.graded=null;
  if(s.kind==='up'||s.vp){s.queue[s.i]=s.vp?nextV(s):nextUp(s);return load()}s.queue.splice(s.i,1);if(s.n0)s.n0--;if(s.i<s.queue.length)return load();s.i--;step()}
const flash=t=>{const n=$('#note');if(!n)return;n.textContent=t;n.hidden=false;fit();setTimeout(()=>{if(n.isConnected&&n.textContent===t)notice()},2600)};
function leave(){const s=S;dir=-1;const out=()=>{S=s.kind==='var'?s.from||null:null;if(!S&&s.kind==='dev')V={tab:'dev'};render()};
  if(s.stage==='tq'){save();S=null;return render()}
  if(s.stage==='game'||s.stage==='puz'){save();V.gm=s.stage==='game'&&s.tot?`방금 ${s.pool.length}개 중 ${s.out.length}개를 맞혔어요.`:'';S=s.from||null;return render()}
  if(s.stage==='ob'){if(s.pg===2){s.pg=1;return render()}if(s.pg===1&&!G.ob&&OWN_IN())s.intro=1;if(s.pg===3){S=fresh('ob',{stage:'ob',pg:1});return render()}if(G.ob)return out();s.pg=0;return render()}
  if(s.kind==='place'&&s.stage==='look'){s.stage='placed';return render()}if(s.kind==='place'){if(s.stage==='quiz'&&s.log.length&&!s.sure){s.sure=1;return render()}S=fresh('ob',{stage:'ob',pg:s.stage==='placed'?1:2});return render()}
  if(s.stage==='concept'&&s.cT!=null)return backToQ();if(s.mode==='peek'){S=s.from;return render()}
  if(s.stage==='look'){s.stage='result';return render()}if(s.stage==='talk'&&s.back){s.stage=s.back;s.back=null;return render()}
  if(s.stage==='quiz'&&holdS(s)){out();return flash('여기까지 저장했어요. 다음에 이어서 풀 수 있어요.')}
  if(s.mode==='les'&&['concept','quiz'].includes(s.stage)&&!lesDone(s.ct,s.li)&&!s.ask0){G.cur={k:lesKey(s.ct,s.li),p:s.stage==='quiz'?s.pages.filter(p=>!p.xp).length-1:pgOf(s)};save()}
  if(s.mode==='les'&&!['home','unit'].includes(V.tab))V={tab:'home'};out()}
