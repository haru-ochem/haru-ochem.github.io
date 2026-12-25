# 버전 32 → 33: 그리기를 종이에 하고 스스로 맞춰 보기 (문제마다, 이름과 구조는 한 묶음을 한꺼번에)
A='/home/claude/app_v32_backup/';B='/home/claude/app/'
s=open(A+'app.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("delete s.q.try1;delete s.q.oth;","delete s.q.try1;delete s.q.oth;delete s.q.pp;nmPaper(s);")
r("'try1','oth'])delete p[k]","'try1','oth','pp'])delete p[k]")
# 이름과 구조: 종이로 할 때는 그림 고르기 문제도 그리게 함
r("  if(!x[5]&&!x[6])return{topic:t,q:{...o,type:'draw',","  if(!x[5]&&!x[6]||G.paper)return{topic:t,q:{...o,...(x[5]||x[6]?{po:1}:{}),type:'draw',")
r("const nmOne=(k,i,b)=>","""// 종이와 폰을 바꾸면 그림 고르기 문제는 그리기로, 그리기는 그림 고르기로 다시 만듦
function nmPaper(s){const q=s.q;if(q?.nm==null||!(G.paper?q.type==='choice'&&/^Which structure is/.test(q.question):q.po))return;const p=nmPos().get(q.name);if(!p)return;const u=nmQ(p[0],p[1],1);u.q.inKo=q.inKo;s.q=u.q;if(s.slot)s.slot.q=u.q}
const nmOne=(k,i,b)=>""")
r("function drawUI(box,q,g){","""// 종이에 그리기: 폰에서는 물음과 정답만 보여 주고, 맞았는지는 스스로 정함. 시험과 1분 도전, 실력 점검에서는 쓰지 않음
const paperOk=s=>s&&s.mode!=='exam'&&s.kd!=='bz'&&s.kind!=='place',onPaper=(q,s=S)=>G.paper&&q.type==='draw'&&!!q.target&&paperOk(s);
const paperTip=t=>{const n=e=>(t.replace(/\\[?(Cl|Br)/g,m=>'').match(e)||[]).length,c=n(/[Cc]/g);return`탄소 ${c}개가 같은 차례로 이어지고 치환기의 자리도 같으면 맞아요. 돌려 그리거나 꺾인 방향이 달라도 괜찮아요.${/[\\/\\\\]/.test(t)?' C=C 양쪽의 방향은 같아야 해요.':''}${/@/.test(t)?' 쐐기와 점선도 같아야 해요.':''}`};
function paperUI(box,q){const nm=q.nm!=null,al=(q.alt||[]).slice(0,2);
  if(q.start&&!q.pp)box.append(h('div.fig',null,h('figure',null,h('div.mol',{draw:['~'+q.start+'!',96]}),h('figcaption',null,'출발 물질'))));
  if(!q.pp){box.append(h('p.small.pph',null,'종이에 그린 뒤 정답과 맞춰 보세요.'),tools(btn('정답 보기',()=>{q.pp=1;render()},'go')));return}
  box.append(h('div.fig.ppa'+(al.length||q.start?'.two':''),null,q.start&&h('figure',null,h('div.mol',{draw:['~'+q.start+'!',80]}),h('figcaption',null,'출발 물질')),h('figure',null,h('div.mol',{draw:[nm?nmFig([q.target,0,0,0,q.nf,0,0,q.nc],1):'~'+q.target+'!',al.length||q.start?80:120]}),h('figcaption',null,'정답')),al.map(a=>h('figure',null,h('div.mol',{draw:['~'+a+'!',80]}),h('figcaption',null,'이것도 정답')))),
    h('p.small.pph',null,paperTip(q.target)+(al.length?' 조건에 맞으면 다른 그림도 맞아요.':'')),tools(btn('다르게 그렸어요',()=>grade(null,0),'alt eq'),btn('똑같이 그렸어요',()=>grade(null,1),'go eq')))}
function drawUI(box,q,g){if(!g&&onPaper(q)){const rg=rgtOf(q);if(rg)box.append(rg);return paperUI(box,q)}""")
r("  if(!g&&!ex)sec.append(h('button.link.dk',{on:()=>{q.dk=1;grade(-1)}},'모르겠어요'));",
"""  // 그리기 문제에는 종이와 폰을 바꾸는 단추를 함께 둠. 정답을 본 뒤에는 둘 다 감춤
  if(!g&&!ex&&!q.pp){const pq=paperOk(s)&&(q.type==='draw'&&q.target||q.nm!=null&&/^Which structure is/.test(q.question));sec.append(h('div.dkr',null,h('button.link.dk',{on:()=>{q.dk=1;grade(-1)}},'모르겠어요'),pq&&h('button.link.dk',{on:()=>{G.paper=!G.paper;nmPaper(s);dir=0;save();render()}},G.paper?'폰에서 풀기':'종이에 그리기')))}""")
# 시간 초과 문구는 스스로 매긴 것에는 쓰지 않음
r("key=(g.pick==null?'시간 안에","key=(g.pick==null&&q.type!=='draw'?'시간 안에")
r("sw('보기 지우기','보기 옆","sw('종이에 그리기','그리기 문제를 종이에 풀고 정답과 스스로 맞춰 봐요',G.paper,v=>{G.paper=v}),sw('보기 지우기','보기 옆")
# 한 묶음을 종이 한 장에
r("function NmStage(k){const D=NMD[k],","""// 종이 한 장에 한 묶음: 이름 목록 → 정답과 맞춰 보며 표시 → 기록
const ppGo=(k,j,L)=>{const[a,z]=NMS[k][j],I=Array.from({length:z-a},(_,n)=>a+n),u=I.filter(i=>!nmBit(NMI(k)[i][1],1));dir=1;S=null;V={tab:'ex',p:'nm',k,seg:2,pp:{j,L:L||(u.length?u:shuffle(I)),m:{},st:0}};render()};
function PaperSet(k){const P=V.pp,D=NMD[k],n=P.L.length,ok=P.L.filter(i=>P.m[i]===1).length,done=P.L.filter(i=>P.m[i]!=null).length,X=i=>D[7][i],top=(t)=>subBar('ex',t,h('span.small',null,P.st===1?`${done} / ${n}`:`${n}개`),{p:'nm',k,seg:2}),no=P.L.filter(i=>P.m[i]===0),nx=P.j<NMS[k].length-1;
  if(P.st===2)return[top(D[1]),h('section.pad.grow.sc.nms',null,h('h1.h.big',null,`${n}개 중 ${ok}개`),h('p',null,no.length?`틀린 ${no.length}개를 모아 두었어요. 내일 다시 볼 차례예요`:'모두 맞혔어요'),no.length>0&&h('div.list',null,no.map(i=>h('button.item.nmi',{on:()=>nmSheet(k,i)},h('span',null,h('b.en',{lang:'en'},X(i)[1])),GOI()))),
    h('div.stkb',null,h('div.nav',null,btn(no.length?'틀린 것 다시 그리기':'순서 섞어 다시',()=>ppGo(k,P.j,no.length?shuffle(no):shuffle(P.L)),'alt eq'),btn(nx?`${P.j+2}묶음으로`:'목록으로',()=>nx?ppGo(k,P.j+1):(dir=-1,V={tab:'ex',p:'nm',k,seg:2},render()),'go eq'))))];
  if(!P.st)return[top('종이에 그리기'),h('section.pad.grow.sc.nms',null,h('p.goalp',null,'번호를 적고 차례로 그려요. 다 그리면 정답과 맞춰 보세요.'),h('ol.pps',null,P.L.map((i,c)=>h('li',null,h('i.num',null,String(c+1)),h('b',{lang:'en'},X(i)[1])))),h('div.stkb',null,h('div.nav',null,btn('정답과 맞춰 보기',()=>{P.st=1;dir=1;render()},'go'))))];
  const go=btn(done<n?`${n-done}개 더 표시해 주세요`:'기록하기',()=>{const d=mark();for(const i of P.L){nmMark({type:'draw',name:X(i)[1]},P.m[i]===1);d.q++;d.ok=(d.ok||0)+P.m[i]}save();P.st=2;dir=1;render()},'go',{disabled:done<n});
  return[top('정답과 맞춰 보기'),h('section.pad.grow.sc.nms',null,h('p.goalp',null,'탄소가 이어진 차례와 치환기의 자리가 같으면 맞아요. 돌려 그려도 괜찮아요.'+(X(0)[6]?' C=C 양쪽의 방향은 같아야 해요.':'')),h('div.ppl',null,P.L.map((i,c)=>{const set=v=>()=>{P.m[i]=v;dir=0;const m=$('.mid'),y=m?.scrollTop;render();const w=$('.mid');if(w)w.scrollTop=y};return h('div.ppr',null,h('div.vrow',null,h('i.num',null,String(c+1)),h('b.en',{lang:'en'},X(i)[1])),h('div.mol',{draw:[nmFig(X(i),1),104]}),h('div.segc',{role:'group','aria-label':X(i)[1]},[[0,'틀렸어요'],[1,'맞았어요']].map(([v,t])=>h('button'+(P.m[i]===v?(v?'.on.y':'.on.x'):''),{'aria-pressed':String(P.m[i]===v),on:set(v)},t))))})),h('div.stkb',null,h('div.nav',null,go)))]}
function NmStage(k){if(V.pp)return PaperSet(k);const D=NMD[k],""")
r("    h('div.stkb',null,h('div.nav',null,btn(doneAll?'전체에서 10개 섞어 풀기':`${at+1}묶음 ${nmSet(k,g,at)?'이어서 풀기':'풀기'}`,()=>doneAll?nmGo(","    h('div.stkb',null,h('div.nav',null,g===1&&btn('종이에 그리기',()=>ppGo(k,to),'alt eq'),btn(doneAll&&op<0?'전체에서 10개 섞어 풀기':`${to+1}묶음 ${nmFull(k,g,to)?'다시 풀기':nmSet(k,g,to)?'이어서 풀기':'풀기'}`,()=>doneAll&&op<0?nmGo(")
r("{one:1,k,b:g}):nmRun(k,g,at),'go'))))]}","{one:1,k,b:g}):nmRun(k,g,to),'go'))))]}")
# 묶음은 접어 두고, 펼치면 틀린 것부터. 단추는 펼친 묶음을 따라감
r("at=g?nmAt(k,g):0,op=V.st??at;","at=g?nmAt(k,g):0,op=V.st??-1,to=op>=0?op:at;")
i=s.index("  if(V.st==null&&at>0)later.push(()=>{const m=$('.mid'),b=m?.querySelector('.tcp[aria-expanded=true]')");j=s.index("\n",i)+1;s=s[:i]+s[j:]
r("Array.from({length:m},(_,i)=>cell(a+i))","Array.from({length:m},(_,i)=>a+i).sort((x,y)=>!!G.nr?.[L[y][1]+'|'+g]-!!G.nr?.[L[x][1]+'|'+g]||x-y).map(cell)")
r("op=V.u??gi,out=","op=V.u??-1,out=")
# 이름 쓰기를 마치면 다음 묶음의 이름 쓰기로. 그리기는 직접 고를 때만
r("const nmNext=()=>{for(let r=0;r<40;r++)for(let k=0;k<NMD.length;k++)if(r<NMS[k].length)for(const b of[2,1])if","const nmNext=()=>{for(const b of[2,1])for(let r=0;r<40;r++)for(let k=0;k<NMD.length;k++)if(r<NMS[k].length)if")
r("단계마다 첫 묶음의 이름 쓰기와 그리기를 마치면 다음 단계로","단계마다 첫 묶음의 이름 쓰기를 마치면 다음 단계로. 이름 쓰기를 모두 마친 뒤에 그리기")
r("if(b===2&&!nmFull(k,1,j))return[NMI(k)[0][6]?'그림 고르기로':'그리기로',()=>nmRun(k,1,j)];if(j<NMS[k].length-1)return[`${j+2}묶음으로`,()=>nmRun(k,2,j+1)]","if(j<NMS[k].length-1)return[`${j+2}묶음으로`,()=>nmRun(k,b,j+1)]")

# ── 먼저 배우기: 처음 나오는 규칙과 이름 조각을 문제 앞에서 보여 줌 ──
r("nm:{},nr:{},rev:0}","nm:{},nr:{},nf:{},rev:0}")
r("G.nr={...mine.nr,...G.nr};","G.nr={...mine.nr,...G.nr};G.nf={...mine.nf,...G.nf};")
r("function nmGo(title,L,nr){if(!L.length)return;dir=1;S=","""// 먼저 배우기. G.nf[r단계 | 조각의 열쇠 | w이름]=1이면 이미 봄. 쪽: ['r',단계], ['c',조각들], ['w',통째로 외우는 분자들]
const nmCards=x=>x[9]?x[9].split(' ').filter(c=>c!=='w'):[],nmWhole=x=>/(^| )w$/.test(x[9]||''),nmChunk=(A,n)=>Array.from({length:Math.ceil(A.length/n)},(_,i)=>A.slice(i*n,i*n+n));
function nmNew(L){const F=G.nf??={},R=new Set,C=new Set,W=new Set,sm=innerHeight<700;for(const[k,i]of L){const x=NMI(k)[i];if(!F['r'+k]&&!nmDone(k,1)&&!nmDone(k,2))R.add(k);if(nmBit(x[1],3))continue;for(const c of nmCards(x))if(!F[c])C.add(c);if(nmWhole(x)&&!F['w'+x[1]])W.add(k+'|'+i)}
  return[...[...R].sort((a,b)=>a-b).map(k=>['r',k]),...nmChunk([...C],sm?3:4).map(c=>['c',c]),...nmChunk([...W],sm?4:6).map(w=>['w',w])]}
const nmTeach=(P,go)=>{S=null;dir=1;V={...(V.p==='nm'?V:{tab:'ex',p:'nm'}),lr:{P,g:0,go}};render()};
const cardRow=c=>{const[n,m,al,t]=NMC[c];return h('div.ncd',null,h('div.mol',{draw:['~'+m+'!',60]}),h('div',null,h('b.en',{lang:'en'},n),al&&h('span.small',{lang:'en'},al),h('p',null,boldS(t))))},boldS=t=>t.split('*').map((y,i)=>y&&h(i%2?'b':'span',{rich:y}));
const ruleOl=k=>h('ol.nmr',null,NMD[k][5].map((x,i)=>h('li',null,h('i.num',null,String(i+1)),h('span',null,boldS(x)))));
function NmLearn(){const r=V.lr,n=r.P.length,[t,d]=r.P[r.g],seen=()=>{const F=G.nf??={};for(const k of t==='r'?['r'+d]:t==='c'?d:d.map(w=>{const[k,i]=w.split('|');return'w'+NMI(+k)[+i][1]}))F[k]=1;save()},
    go=()=>{seen();if(r.g<n-1){V={...V,lr:{...r,g:r.g+1}};dir=1;return render()}const{lr,...v}=V;V=v;r.go[0]==='pp'?ppGo(...r.go.slice(1)):nmStart(...r.go.slice(1))};
  return[bar(h('button.back',{on:()=>{const{lr,...v}=V;V=r.g?{...v,lr:{...r,g:r.g-1}}:v;dir=-1;render()}},chev(),h('span',null,'먼저 배우기')),h('span.small',null,`${r.g+1} / ${n}`)),h('section.pad.grow.sc.nms.lrn',null,
    t==='r'?[h('h2.h',{rich:`${d+1}단계 ${NMD[d][1]}`}),ruleOl(d),h('div.nmx',null,nmFull1(NMI(d)[NMD[d][6][0]],88))]:t==='c'?[h('h2.h',null,'문제에 나오는 이름 조각'),h('div',null,d.map(cardRow))]:[h('h2.h',null,'통째로 외우는 이름'),h('div.mgrid.nwg',null,d.map(w=>{const[k,i]=w.split('|').map(Number),x=NMI(k)[i];return h('div',null,h('div.mol',{draw:['~'+x[0]+'!',72]}),h('b.en',{lang:'en'},x[1]))}))],
    h('div.stkb',null,h('div.nav',null,btn(r.g<n-1?'다음':'문제 풀기',go,'go'))))]}
function nmGo(title,L,nr){if(!L.length)return;const P=nr.mix?[]:nmNew(L);if(P.length)return nmTeach(P,['go',title,L,nr]);nmStart(title,L,nr)}
function nmStart(title,L,nr){dir=1;S=""")
r("function PNm(){if(V.k!=null)","function PNm(){if(V.lr)return NmLearn();if(V.k!=null)")
r("u=I.filter(i=>!nmBit(NMI(k)[i][1],1));dir=1;S=null;V={tab:'ex',p:'nm',k,seg:2,pp:{j,L:L||(u.length?u:shuffle(I)),m:{},st:0}};render()};",
  "u=I.filter(i=>!nmBit(NMI(k)[i][1],1)),Q=L||(u.length?u:shuffle(I)),N=nmNew(Q.map(i=>[k,i]));if(N.length)return nmTeach(N,['pp',k,j,Q]);dir=1;S=null;V={tab:'ex',p:'nm',k,seg:2,pp:{j,L:Q,m:{},st:0}};render()};")
# 규칙 쪽: 이 단계에서 새로 나오는 조각도 볼 수 있게. 시작 단추는 바로 문제로
a=s.index("  if(!g)return[bar1,tabs,h('section.pad.grow.sc.nms',null,h('ol.nmr'");b=s.index("\n",a)
s=s[:a]+"""  if(!g){const C=nmFirst(k),o=V.cd;(G.nf??={})['r'+k]=1;return[bar1,tabs,h('section.pad.grow.sc.nms',null,ruleOl(k),C.length>0&&h('div.list.tcl.cdl',null,h('button.item.tcp',{'aria-expanded':String(!!o),on:()=>{dir=0;V.cd=!o;render()}},h('span',null,h('b',null,'이 단계의 이름 조각')),h('span.small.nw',null,`${C.length}개`),h('i.go1.dn',{html:ICO('m6 9 6 6 6-6')})),o&&h('div.tcs',null,C.map(cardRow))),h('h2.sec',null,'이렇게 읽어요'),D[6].map(i=>h('div.nmx',null,nmFull1(L[i],112))),h('div.stkb',null,h('div.nav',null,btn('이름 쓰기 시작',()=>nmRun(k,2,nmAt(k,2)),'go'))))]}"""+s[b:]
r("function NmStage(k){if(V.pp)","let NFC=null;const nmFirst=k=>{if(!NFC){NFC=NMD.map(()=>[]);const z=new Set;NMD.forEach((D,k)=>D[7].forEach(x=>nmCards(x).forEach(c=>{if(!z.has(c)){z.add(c);NFC[k].push(c)}})))}return NFC[k]};\nfunction NmStage(k){if(V.pp)")

r("else if(b&&TRAIL.length){dir=-1;V=TRAIL","else if(b&&(V.lr||V.pp))b.click();else if(b&&TRAIL.length){dir=-1;V=TRAIL")
# ── 틀린 것이 쌓였을 때 오늘 볼 것 고르기 ──
r("const due=()=>G.miss.filter(m=>m.due<=day());","""const due=()=>G.miss.filter(m=>m.due<=day());
// 틀린 것이 쌓이면 하루 몫만 고름. 몫은 목표 시간과 푸는 빠르기로 정하고, 요즘 절반도 못 맞히면 줄이고, 사흘 치 넘게 밀리면 절반을 더함
// 고르는 차례: 비슷한 것(같은 key)끼리는 대표 하나, 아직 기억이 남은 것부터 일곱, 가장 오래 밀린 것 셋의 비율. 남은 자리는 나머지로 채움
const missCap=(sec,share,q,o,due=0)=>{const R=[1,2,3].map(i=>G.days[day(-i)]).filter(d=>d?.[q]),n=R.reduce((a,d)=>a+d[q],0),k=R.reduce((a,d)=>a+(d[o]||0),0);const c=Math.min(15,Math.max(5,Math.round((G.goal||20)*60*share/sec*(n>=8&&k/n<.5?.7:1))));return due>c*3?Math.min(20,Math.round(c*1.5)):c},missLeft=(cap,q)=>Math.max(0,cap-(G.days[day()]?.[q]||0));
const missKeep=(iv,dueD,n=dn())=>(1+FF*Math.max(0,iv+n-dn(dueD))/iv)**-.5;
function missPick(L,n){const D=L.filter(x=>x.due<=day());if(D.length<=n||n<1)return D.slice(0,Math.max(0,n));const by=new Map;for(const x of D){const g=by.get(x.key)||[];g.push(x);by.set(x.key,g)}
  const reps=[],rest=[];for(const g of by.values()){g.sort((a,b)=>b.r-a.r);g[0].v=g[0].r+Math.min(4,g.length-1)*.03+(g[0].now?.05:0)-(g[0].f>2?.08:0);reps.push(g[0]);rest.push(...g.slice(1))}
  const A=[...reps].sort((a,b)=>b.v-a.v),old=Math.min(Math.round(n*.3),Math.max(0,A.length-Math.ceil(n*.7))),out=A.slice(0,n-old),z=new Set(out);out.push(...A.filter(x=>!z.has(x)).sort((a,b)=>a.r-b.r).slice(0,old));return[...out,...rest.sort((a,b)=>b.r-a.r)].slice(0,n)}
const missQ=()=>G.miss.map((m,i)=>({m,due:m.due,key:m.topic+'-'+(m.q.card??idOf(m.q)),r:missKeep([1,3,7][m.box]||7,m.due),f:m.f||0,now:m.topic===G.topic})),capQ=()=>missCap(Math.min(90,Math.max(20,G.pace?.q||45)),.3,'mq','mo',due().length),
  dueNow=n=>missPick(missQ(),Math.min(n??99,missLeft(capQ(),'mq'))).map(x=>x.m);""")
r("const m=k&&s.slot.nv?{...k,box:0,due:day(1)}:{topic:t,q:pure(q),box:0,due:day(1)};","const m=k&&s.slot.nv?{...k,box:0,due:day(1)}:{topic:t,q:pure(q),box:0,due:day(1)};m.f=(i>=0?G.miss[i].f||0:0)+1;")
# 맞히면 같은 개념의 밀린 것도 한 걸음 나아감(마지막 한 번은 직접 맞혀야 빠짐). 날짜 전에 미리 맞힌 것은 첫 번만 셈
r("const m=G.miss[i];m.box++;if(m.box>2)G.miss.splice(i,1);else m.due=day(m.box===1?3:7)}","const m=G.miss[i],on=m.due<=day();if(on||!m.box){m.box++;if(m.box>2)G.miss.splice(i,1);else m.due=day(m.box===1?3:7)}if(on)for(const x of G.miss)if(x!==m&&x.topic===m.topic&&x.q.card!=null&&x.q.card===m.q.card&&x.due<=day()){x.box=Math.min(2,x.box+1);x.due=day(3)}}")
r("  const i=k?G.miss.indexOf(k):","  if(k&&!s.slot.re){dd.mq=(dd.mq||0)+1;dd.mo=(dd.mo||0)+(ok?1:0)}if(q.nm!=null&&s.nr?.miss&&!s.slot?.re){dd.nq=(dd.nq||0)+1;dd.no=(dd.no||0)+(ok?1:0)}\n  const i=k?G.miss.indexOf(k):")
r("const q=due().slice(0,10).map(m=>({topic:m.topic,miss:m}));if(!q.length)return;S=fresh(","const q=shuffle(dueNow()).map(m=>({topic:m.topic,miss:m}));if(!q.length)return;S=fresh(")
r("ms=due().concat(G.miss.filter(m=>m.due>day())).slice(0,3)","ms=(due().length?missPick(missQ(),3).map(x=>x.m):shuffle([...G.miss])).slice(0,3)")
r("ms=due().slice(0,4),used","ms=missPick(missQ(),4).map(x=>x.m),used")
r("n=G.miss.length,d=due().length,W=any?","n=G.miss.length,d=dueNow().length,W=any?")
r("n?'1일, 3일, 7일 뒤에 다시 풀어요'","n?'쌓이면 하루 몫만 골라 줘요'")
# 옛 기록에서 틀린 문제에 섞여 있던 이름과 구조는 제자리로
r("function tidy(){","function tidy(){for(const m of[...G.miss])if(m.q?.nm!=null&&m.q.name){const w=m.q.name+'|'+(m.q.type==='name'?2:1);G.miss.splice(G.miss.indexOf(m),1);(G.nr??={})[w]??=[m.box?1:0,m.due]}")
a=s.index("function PMiss(){");b=s.index("const rowB=",a)
s=s[:a]+"""const missRun=L=>{dir=1;S=fresh('review',{title:'틀린 문제',kind:'drill',from2:'miss',queue:L.map(m=>({topic:m.topic,miss:m}))});load()};
function PMiss(){const per=innerHeight<700?5:7,P=dueNow(),on=new Set(P),A=[...P,...G.miss.filter(m=>!on.has(m)).sort((a,b)=>a.due<b.due?-1:1)],mx=Math.max(0,Math.ceil(A.length/per)-1),pg=Math.min(V.pg||0,mx),d=due().length,done=d>0&&!P.length;return[subBar('ex','틀린 문제',h('span.small',null,`${A.length}개`)),h('section.pad.grow',null,!A.length?h('p.pv',null,'다시 볼 문제가 없어요. 틀린 문제는 1일, 3일, 7일 뒤에 다시 나와요.'):[
    h('p.missp',null,done?`오늘 몫은 다 풀었어요. 남은 ${d}개는 내일부터 나눠서 나와요.`:d>P.length?`다시 볼 ${d}개에서 오늘은 ${P.length}개만 골랐어요. 곧 잊을 것부터 봐요.`:d?`오늘 다시 볼 문제가 ${d}개예요.`:'오늘 볼 문제는 없어요. 미리 풀어도 돼요.'),
    h('div.list',null,A.slice(pg*per,pg*per+per).map(m=>h('button.item',{on:()=>missRun([m])},h('span',null,h('b.cut',{rich:m.q.ko}),h('span.small',{rich:T[m.topic][0]+((m.f||0)>2?`, ${m.f}번 틀림`:'')})),h('span.small.nw'+(on.has(m)?'.tdy':''),null,on.has(m)?'오늘':m.due<=day()?'다음에':m.due.slice(5).replace('-','/')))))],
  A.length>0&&h('div.nav',null,mx>0&&btn('다음 쪽',()=>{V.pg=pg<mx?pg+1:0;render()},'alt'),btn(P.length?`오늘 ${P.length}개 풀기`:done?'5개 더 풀기':'미리 풀기',()=>missRun(shuffle(P.length?[...P]:done?missPick(missQ(),5).map(x=>x.m):[...G.miss].slice(0,10))),'go')))]}
"""+s[b:]

# ── 이름과 구조의 틀린 것과 덩어리 전체에서 섞어 풀기 ──
r("if(!ok)R[w]=[0,day(1)];else if(R[w]){if(R[w][0]>0)delete R[w];else R[w]=[1,day(3)]}}","""if(!ok){R[w]=[0,day(1),(R[w]?.[2]||0)+1];return}const v=R[w];if(!v)return;const on=v[1]<=day();if(v[0]>0){if(on)delete R[w]}else R[w]=[1,day(3),v[2]||0];
  // 같은 까닭으로 밀린 비슷한 것도 한 걸음 나아감. 마지막 한 번은 직접 맞혀야 빠짐
  if(on){const p=nmPos().get(q.name),K=p&&nmKey(p[0],p[1],b);for(const o of nmWrong())if(o.key===K&&o.due<=day()&&o.w!==w)R[o.w]=[1,day(3),o.f]}}
// 비슷한 것의 기준: 같은 단계에서 이름의 조각 구성이 같음
const nmKey=(k,i,b)=>{const x=NMI(k)[i];return[k,b,nmCards(x)[0]||x[3].length,(x[1].match(/di|tri|tetra/)||[''])[0]].join('|')};""")
r("return p&&{k:p[0],i:p[1],b:+n.slice(i+1),n:v[0],due:v[1]}}","return p&&{w:n,k:p[0],i:p[1],b:+n.slice(i+1),n:v[0],due:v[1],f:v[2]||0,key:nmKey(p[0],p[1],+n.slice(i+1)),r:missKeep(v[0]?3:1,v[1])}}")
r("nmMiss=()=>{const W=nmWrong(),d=W.filter(w=>w.due<=day());nmGo('틀린 이름과 구조',(d.length?d:W).slice(0,10).map(w=>[w.k,w.i,w.b]),{miss:1})},",
"""nmGrp=u=>NMG[u][1].map(key=>NMD.findIndex(x=>x[0]===key)),capN=()=>missCap(25,.25,'nq','no',nmWrong().filter(w=>w.due<=day()).length),nmDue=()=>missPick(nmWrong(),missLeft(capN(),'nq')),
  // u가 있으면 그 덩어리에서만. 오늘 볼 것이 먼저, 모자라면 날짜가 안 된 것까지. 차례는 섞음
  nmMiss=u=>{const K=u!=null&&nmGrp(u),W=nmWrong().filter(w=>!K||K.includes(w.k)),d=K?missPick(W,10):nmDue(),z=new Set(d.map(w=>w.w)),L=K||!d.length?[...d,...shuffle(W.filter(w=>!z.has(w.w)))].slice(0,10):d;nmGo('틀린 이름과 구조',shuffle(L).map(w=>[w.k,w.i,w.b]),{miss:1,u})},
  // 덩어리 전체에서 열 개. 안 푼 것이 더 자주 나오고, 처음 보는 단계는 한 번에 둘까지
  nmGmix=(u,b)=>{const nw=k=>!G.nf?.['r'+k]&&!nmDone(k,1)&&!nmDone(k,2),K=nmGrp(u),N=K.filter(nw).slice(0,2),L=K.filter(k=>!nw(k)||N.includes(k)).flatMap(k=>NMI(k).map((x,i)=>[Math.random()**(1/(G.nr?.[x[1]+'|'+b]?2:nmBit(x[1],b)?1:3)),[k,i,b]]));nmGo(NMG[u][0],L.sort((x,y)=>y[0]-x[0]).slice(0,10).map(x=>x[1]),{gm:1,u,b})},""")
r("if(r.miss){const n=nmWrong().filter(w=>w.due<=day()).length;return n?[`남은 ${n}개 풀기`,nmMiss]:null}","if(r.gm)return['10문제 더 풀기',()=>nmGmix(r.u,r.b)];if(r.miss){if(r.u!=null){const K=nmGrp(r.u);return nmWrong().some(w=>K.includes(w.k)&&w.due<=day())?['틀린 것 더 풀기',()=>nmMiss(r.u)]:null}const n=nmDue().length;return n?[`남은 ${n}개 풀기`,()=>nmMiss()]:null}")
r("W=nmWrong(),d=W.filter(w=>w.due<=day()).length,gi=","W=nmWrong(),d=nmDue().length,gi=")
r("u===op&&h('div.tcs',null,K.map(k=>{const D=NMD[k],p=","u===op&&h('div.tcs',null,h('div.nmgx',null,h('span.small',null,'이 안에서 섞어 10문제'),h('div.nav',null,btn('이름 쓰기',()=>nmGmix(u,2),'alt eq'),btn('그리기',()=>nmGmix(u,1),'alt eq'),(w=>w>0&&btn(`틀린 것 ${w}`,()=>nmMiss(u),'alt eq'))(W.filter(w=>K.includes(w.k)).length))),K.map(k=>{const D=NMD[k],p=")
# 찾기는 위의 돋보기로. 목록이 바로 보이게
r("return[subBar('ex','이름과 구조',h('span.small',null,`${n.toLocaleString()} / ${nmSum.toLocaleString()}`)),","return[subBar('ex','이름과 구조',h('div.acts',null,h('span.small',null,`${n.toLocaleString()} / ${nmSum.toLocaleString()}`),icoB(V.sr?XI:SRI,V.sr?'찾기 닫기':'분자 찾기',()=>{V.sr=!V.sr;V.f='';dir=0;render();$('#nmq')?.focus()}))),")
r("h('section.pad.grow.sc.nmh',null,\n    h('div.mixc.nmc'","h('section.pad.grow.sc.nmh',null,V.sr?inp:[\n    h('div.mixc.nmc'")
r("ROW1(IC.swap,'맞힌 것 섞어 풀기','10문제',nmMix)),inp,out)]}","ROW1(IC.swap,'맞힌 것 섞어 풀기','10문제',nmMix))],out)]}")
r("const nmView=(k,seg,st)","const SRI='M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.300 15.300 20 20',nmView=(k,seg,st)")
a=s.index("function NmMissP(){const W=nmWrong(),d=");b=s.index("// 종이 한 장에 한 묶음",a);o=s[a:b]
o=o.replace("d=W.filter(w=>w.due<=day()).length;","P=nmDue(),d=P.length,on=new Set(P.map(w=>w.w)),dl=W.filter(w=>w.due<=day()).length;W.sort((a,b)=>on.has(b.w)-on.has(a.w));")
o=o.replace("h('p.goalp',null,'맞히면 3일 뒤에 한 번 더 나오고, 또 맞히면 여기에서 빠져요.')","h('p.missp',null,!d&&dl?`오늘 몫은 다 풀었어요. 남은 ${dl}개는 내일부터 나눠서 나와요.`:dl>d?`다시 볼 ${dl}개에서 오늘은 ${d}개만 골랐어요. 곧 잊을 것부터 봐요.`:'맞히면 3일 뒤에 한 번 더 나오고, 또 맞히면 여기에서 빠져요.')")
o=o.replace("h('span.small.nw',null,w.due<=day()?'오늘':w.due","h('span.small.nw'+(on.has(w.w)?'.tdy':''),null,on.has(w.w)?'오늘':w.due<=day()?'다음에':w.due")
o=o.replace("btn(d?`오늘 볼 ${Math.min(10,d)}개 풀기`:`${Math.min(10,W.length)}개 미리 풀기`,nmMiss)","btn(d?`오늘 ${d}개 풀기`:dl?`${Math.min(10,W.length)}개 더 풀기`:`${Math.min(10,W.length)}개 미리 풀기`,()=>nmMiss(),'go')")
assert o.count('tdy')==1 and 'dl?' in o;s=s[:a]+o+s[b:]
open(B+'app.js','w').write(s)
t=open(A+'index.html').read()
a='.nmm{height:36px';assert t.count(a)==1
t=t.replace(a,""".dkr{display:flex;justify-content:center;gap:8px;flex:none}.kb>.dkr{margin-top:auto}.kbon .dkr{display:none}.pph{text-align:left}.ppa figure{margin:0;display:grid;justify-items:center;gap:4px;min-width:0}.ppa.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px;align-items:end}.ppa .mol{width:100%}.pps{list-style:none;margin:0;padding:0;display:grid}.pps li{display:flex;align-items:center;gap:16px;min-height:44px;border-top:1px solid var(--line)}.pps li:first-child{border-top:0}.pps b{overflow-wrap:anywhere;font-weight:600}.ppl{display:grid}.ppr{display:grid;gap:8px;padding:16px 0;border-top:1px solid var(--line)}.ppr:first-child{border-top:0;padding-top:0}.ppr .vrow{justify-content:flex-start;gap:16px}.ppr b.en{overflow-wrap:anywhere}.ppr .segc button{min-height:48px}.ppr .segc .y{color:var(--ok)}.ppr .segc .x{color:var(--no)}"""+""".ncd{display:grid;grid-template-columns:104px minmax(0,1fr);gap:16px;align-items:center;padding:12px 0;border-top:1px solid var(--line)}.ncd:first-child{border-top:0}.ncd .mol{min-height:60px;display:grid;place-items:center}.ncd b.en{font-size:var(--f1);overflow-wrap:anywhere;margin-right:8px}.ncd p{margin:4px 0 0;line-height:1.5}.ncd p b{color:var(--link)}.lrn .h{margin:0;color:var(--ink)}.acts>.small{align-self:center;white-space:nowrap}.nwg>div{display:grid;gap:4px;justify-items:center;align-content:end;padding:8px 0;min-width:0;text-align:center}.nwg b{overflow-wrap:anywhere}.nmgx{display:grid;gap:8px;padding:8px 0 16px}.nmgx .nav{padding:0!important}.nmgx .nav button{padding-inline:8px}.cdl{flex:none}.tdy{color:var(--link)!important;font-weight:700}.missp{line-height:1.5;margin:0;padding:8px 0}"""+a)
open(B+'index.html','w').write(t)
