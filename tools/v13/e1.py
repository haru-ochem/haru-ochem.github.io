import re
p='/home/claude/app/app.js';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(a,b,new):  # a로 시작하는 곳부터 b 앞까지 바꿈
    global s
    assert s.count(a)==1,(s.count(a),a);i=s.index(a);j=s.index(b,i+1);s=s[:i]+new+s[j:]
# 아이콘과 탭
cut("const I={home:","const TABS=","const I={home:'M4 7h16v13H4zM4 11h16M8 4v4M16 4v4',unit:'M4 18 9 9l6 6 5-10',ex:'M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3',ref:'M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11',me:'M5 20V11M12 20V5M19 20v-6',gear:'M4 7h9M17 7h3M4 17h3M11 17h9M13 4v6M7 14v6'};\n")
r("const TABS=[['home','학습'],['ex','연습'],['ref','자료'],['me','나']];","const TABS=[['home','오늘'],['unit','단원'],['ex','연습'],['ref','자료']],icoB=(d,l,on)=>h('button.ico',{'aria-label':l,on,html:ICO(d)}),XI='M6 6l12 12M18 6 6 18';")
# 학습 → 오늘과 단원
cut("// ───────── 학습: 단원 하나의 길 ─────────","// 목차: 부 → 단원",r'''// ───────── 오늘: 다음 수업 하나와 오늘 할 일 ─────────
const IC={up:'M4 20h4v-5h5v-5h5V5',test:'M6 21V4h11l-2 4 2 4H6',back:'M4 12a8 8 0 1 0 2.6-5.9M4 4v4.5h4.5',down:'M6 9l6 6 6-6',cal:'M5 5h14v15H5zM5 10h14M9 3v4M15 3v4',ck:'m5 12 5 5 9-10',play:'M8 5l11 7-11 7z',swap:'M4 7h10l-3-3M20 17H10l3 3',words:'M4 5h7v6H4zM13 13h7v6h-7zM13 5h7v6h-7zM4 13h7v6H4z'};
// 단원 t의 i번째 칸이 무엇이고 누르면 무엇을 하는지
function nodeOf(t,i){const n=lessons(t).length;
  if(i<n){const k=lesKey(t,i),cur=G.cur?.k===k?G.cur.p:0,p=pagesFor(t,i).length,m=lesMin(t,i);return{h:lesName(t,i),m:`${m}분`,sub:cur?`${p}쪽 중 ${cur+1}쪽부터 이어 가요`:`${m}분이면 끝나요`,cta:cur?'이어서 배우기':'수업 시작',run:()=>lesson(t,i)}}
  if(t<0)return{h:chName(0),m:'',sub:'준비 과정을 마쳤어요',cta:'1단원 시작',run:()=>lesson(0,0)};
  if(i===n){const lv=Math.min(5,G.lv[t]||0);return{h:'실력 올리기',m:'8문제',sub:`지금 ${lv+1}단계, ${STEPS[lv][0]}`,cta:'문제 풀기',run:()=>climb(t)}}
  if(i===n+1)return{h:'단원 시험',m:'8문제',sub:`${UT}문제 중 ${UP}개를 맞히면 이 단원이 끝나요`,cta:'시험 보기',run:()=>unitTest(t)};
  return t<LAST?{h:T[t+1][0],m:'',sub:`${t+1}단원을 끝냈어요`,cta:`${t+2}단원 시작`,run:()=>{G.at=t+1;lesson(t+1,Math.max(0,LES[t+1].findIndex((_,j)=>!lesDone(t+1,j))))}}:{h:'모든 단원을 마쳤어요',m:'',sub:'시험으로 실력을 확인해 보세요',cta:'기말 모의시험',run:()=>exam('fin')}}
// 지금 칸 다음에 이어지는 칸들
function ahead(t,i,k){const A=[];for(let a=t,b=i+1;A.length<k&&a<=LAST;){const n=lessons(a).length;if(b>=(a<0?n:n+2)){a++;b=0;continue}if(b<n?!lesDone(a,b):!isDone(a))A.push([a,b]);b++}return A}
function Today(){const ready=store!=='wait',x=nextEx(),t=nowCh(),i=nextNode(t),n=lessons(t).length,D=G.days[day()]||{},H=innerHeight;
  const top=bar(h('h1.ttl',null,'오늘'),h('div.acts',null,x&&h('button.dday',{on:()=>{dir=1;V={tab:'me',sub:'date'};render()}},`${x[0]} ${dleft(x[1])?`D-${dleft(x[1])}`:'오늘'}`),icoB(I.me,'공부 기록',()=>{dir=1;V={tab:'me'};render()})));
  if(!ready)return[top,h('section.pad.grow',null,h('p.wait',null,'기록을 불러오는 중'))];
  const nd=nodeOf(t,i),pc=t<0?lesCount(t)/n:(lesCount(t)+(i>n?1:0)+(isDone(t)?1:0))/(n+2),any=someDone(),wk=weekDue(),ms=due().length,wn=any?inPlay('all').filter(y=>box('all',y)<3).length:0,
    J=[wk!=null&&[wk<0?'지난주 복습':'이번 주 복습','10문제',0,()=>weekly()],(ms||D.r)&&['틀린 문제 다시 풀기',ms?`${ms}개`:'',!ms,ms?()=>review():null],any&&['섞어 풀기','10문제',!!D.m,()=>mixUp()],wn>=4&&['낱말 외우기',`${wn}개 남음`,(D.g||0)>=8,()=>play('all')]].filter(Boolean),
    free=H-400-(J.length?44+J.length*52:0),A=ahead(t,i,Math.max(0,Math.min(5,Math.floor((free-44)/52))));
  return[top,h('section.pad.grow',null,h('button.wk',{'aria-label':`이번 주 공부 기록, 오늘 ${Math.floor((D.s||0)/60)}분`,on:()=>{dir=1;V={tab:'me'};render()}},WeekRow()),
    h('section.herob',null,h('div.hr',null,h('div',null,h('p',{rich:chName(t)}),h('h1',{rich:nd.h}),h('p',null,nd.sub)),h('div.mol',{mol:[t<0?'CCO':PIC[t],80]})),h('div.meter',{role:'progressbar','aria-label':'이 단원 진도','aria-valuenow':String(Math.round(pc*100))},h('i',{css:`width:${Math.round(pc*100)}%`})),btn(nd.cta,nd.run,'white')),
    V.qErr&&h('p.small',{role:'alert'},V.qErr),
    J.length>0&&[h('div.sech',null,h('h2',null,'오늘 할 일')),h('div',null,J.map(([a,b,d,f])=>h('button.todo'+(d?'.d':''),{on:f,disabled:!f},h('i.ck',{html:ICO(IC.ck)}),h('span',null,a),h('span.small.nw',null,d?'끝':b))))],
    A.length>1&&[h('div.sech',null,h('h2',null,'이어지는 수업')),h('div.list',null,A.map(([a,b])=>{const y=nodeOf(a,b);return h('button.item',{on:y.run},h('span',null,h('b.cut',{rich:y.h})),h('span.small.nw',null,y.m))}))])]}
// 요일 일곱 칸. 오늘은 공부한 시간만큼 테두리가 참(20분이 한 바퀴)
const WeekRow=()=>{const t=day(),R=2*Math.PI*11;return week(0).map((d,k)=>{const g=G.days[d],on=!!g&&(g.q>0||g.g>0||g.s>=60),now=d===t,p=Math.min(1,(g?.s||0)/GOAL20),full=now?p>=1:on;return h('span'+(now?'.t':''),null,'월화수목금토일'[k],h('i',{html:`<svg viewBox="0 0 26 26" aria-hidden="true">${full?'<circle cx="13" cy="13" r="12.5" fill="var(--main)"/><path d="m8 13.500 3.400 3.300L18 10" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>':`<circle cx="13" cy="13" r="11" fill="none" stroke="var(--line)" stroke-width="3"/>${now&&p?`<circle cx="13" cy="13" r="11" fill="none" stroke="var(--main)" stroke-width="3" stroke-linecap="round" stroke-dasharray="${(R*p).toFixed(1)} ${R.toFixed(1)}" transform="rotate(-90 13 13)"/>`:''}`}</svg>`}))})};
// ───────── 단원: 수업, 문제, 정리를 한곳에 ─────────
function Unit(){if(V.toc)return Toc();const ready=store!=='wait',t=V.t??nowCh(),n=lessons(t).length,sg=t<0?0:V.sg??(allLes(t)?1:0);
  const top=bar(h('button.chp',{on:()=>{dir=1;V={tab:'unit',toc:1,u:null};render()},'aria-label':'단원 고르기, 지금 '+chName(t)},h('span.cut',{rich:chName(t)}),h('i',{html:ICO(IC.down)})),ready&&h('span.small.nw',null,t>=0&&isDone(t)?'끝낸 단원':`${lesCount(t)} / ${n}`));
  if(!ready)return[top,h('section.pad.grow',null,h('p.wait',null,'기록을 불러오는 중'))];
  return[top,t>=0&&h('div.tabs4',{role:'tablist'},['수업','문제','정리'].map((x,k)=>h('button',{role:'tab','aria-selected':String(k===sg),on:()=>{dir=Math.sign(k-sg);V={tab:'unit',t:V.t,sg:k};render()}},x))),[UnitLes,UnitQ,UnitSum][sg](t)]}
// 수업 목록. 왼쪽은 탄소 사슬처럼 꺾이는 선
function UnitLes(t){const L=lessons(t),n=L.length,nx=nextNode(t),goal=t<0?'문제를 읽는 데 필요한 말과 그림을 먼저 배워요':GOAL[t],rh=Math.max(44,Math.min(58,Math.floor((innerHeight-(t<0?186:230))/n))),X=i=>i%2?32:16,m=rh/2;
  const rows=L.map((_,i)=>{const d=lesDone(t,i),c=i===nx,x=X(i),e=(X(0)+X(1))/2,on=(j)=>j>=0&&lesDone(t,j)?'var(--main)':'var(--line)';
    return h('button.ls'+(d?'.d':'')+(c?'.c':''),{css:`height:${rh}px`,'aria-label':`${i+1}. ${lesName(t,i).replace(/\*/g,'')}${d?', 끝남':c?', 지금 할 수업':''}`,on:()=>lesson(t,i)},h('i.nx',{html:`<svg width="48" height="${rh}" viewBox="0 0 48 ${rh}" fill="none" stroke-width="2.500" stroke-linecap="round" aria-hidden="true">${i?`<path d="M${e} 0L${x} ${m}" stroke="${on(i-1)}"/>`:''}${i<n-1?`<path d="M${x} ${m}L${e} ${rh}" stroke="${on(i)}"/>`:''}${d?`<circle cx="${x}" cy="${m}" r="9" fill="var(--main)"/><path d="m${x-4} ${m+.3} 2.800 2.700 5.200-5.600" stroke="#fff" stroke-width="2"/>`:c?`<circle cx="${x}" cy="${m}" r="8" fill="var(--bg)" stroke="var(--main)" stroke-width="3"/>`:`<circle cx="${x}" cy="${m}" r="6" fill="var(--bg)" stroke="var(--bd)" stroke-width="2"/>`}</svg>`}),h('span',{rich:lesName(t,i)}),c?h('i.plb',{html:ICO(IC.play)}):!d&&h('span.small',null,`${lesMin(t,i)}분`))});
  if(nx<n)later.push(()=>{const m=$('.mid');if(m&&m.scrollHeight>m.clientHeight+8)m.scrollTop=Math.max(0,rows[nx].offsetTop-m.clientHeight/2)});
  return h('section.pad.grow.sc',null,h('p.goalp',{rich:goal}),h('div.chain',null,rows))}
function UnitQ(t){const any=LES[t].some((_,j)=>lesDone(t,j)),lv=Math.min(5,G.lv[t]||0),F=famsAt(t),fo=F.some(k=>famOpen(k,t)),u=G.exams['u'+t];
  return h('section.pad.grow',null,V.qErr&&h('p.small',{role:'alert'},V.qErr),!any&&h('p.goalp',null,'수업을 하나 끝내면 문제가 열려요'),
    h('div.list',null,STEPS.map(([a],k)=>{const n=QBN[t][k];return h('button.item',{disabled:!n||!any,on:()=>climb(t,k),'aria-label':`${k+1}단계 ${a}, ${n}문제 중 ${hits(t,k)}개 맞힘`},h('i.num'+(k<lv?'.d':k===lv?'.c':''),null,String(k+1)),h('span',null,h('b',null,a)),h('span.small.nw',null,`${hits(t,k)} / ${n}`))})),
    h('div.sech',null,h('h2',null,'더 풀기')),h('div.list',null,ROW1(IC.swap,'변형 훈련',`${vDone(F)} / ${F.length}`,fo?()=>{dir=1;V={tab:'unit',t:V.t,p:'var',vu:U.findIndex(u=>t>=u[2]&&t<u[3]),vt:t};render()}:null),ROW1(IC.test,'단원 시험',u?`지난번 ${u.ok} / ${u.n}`:`${UT}문제 중 ${UP}개면 통과`,()=>unitTest(t))),
    h('div.nav',null,btn(hits(t)?`${lv+1}단계 이어서 풀기`:'실력 올리기',()=>climb(t),'go',{disabled:!any})))}
function UnitSum(t){const k='t'+t,D=deckOf(k);return h('section.pad.grow',null,h('ul.sum',null,K[t].map(x=>h('li',{richc:x}))),h('div.sech',null,h('h2',null,'함께 보기')),h('div.list',null,TABLES.some(x=>x.t.includes(t))&&ROW1('M4 5h16v14H4zM4 10h16M10 5v14','이 단원의 표',`${TABLES.filter(x=>x.t.includes(t)).length}개`,()=>refSheet(t)),D.all>0&&ROW1(IC.words,'낱말 게임',D.L.length<3?'배우면 열려요':`${known(k)} / ${D.all}`,D.L.length<3||inPlay(k).length<2?null:()=>play(k)),h('p.small.pv',null,`교재는 McMurry ${CH[t]}장이에요`)))}
''')
s=s.replace("V=V.ob?(S=fresh('ob',{stage:'ob',pg:1}),{tab:'home'}):{tab:'home'};render()}","V=V.ob?(S=fresh('ob',{stage:'ob',pg:1}),{tab:'home'}):{tab:'unit'};render()}")
s=s.replace("V={tab:'home',toc:1,u:null,ob:1}","V={tab:'unit',toc:1,u:null,ob:1}")
s=s.replace("S=null;V={tab:'home'};G.at=t;if(i<n)return lesson(t,i);","S=null;V={tab:V.tab==='unit'?'unit':'home'};G.at=t;if(i<n)return lesson(t,i);")
r("function openCh(t){dir=1;S=null;V={tab:'home'};G.at=t;save();render()}","function openCh(t){dir=1;S=null;V={tab:'unit'};G.at=t;save();render()}")
r("  if(s.mode==='les')V={tab:'home'};out()}","  if(s.mode==='les'&&!['home','unit'].includes(V.tab))V={tab:'home'};out()}")
# 연습
cut("function Practice(){","// 섞어 풀기: 틀린 것 셋까지",r'''const ROW1=(ic,t,r,on)=>h('button.item',{on,disabled:!on},h('i.ric',{html:ICO(ic)}),h('span',null,h('b',{rich:t})),r&&h('span.small.nw',null,r));
const SUBP=()=>({miss:PMiss,kind:PKind,hand:PHand,part:PPart,exam:PExam,not:PNot,mem:PMem,var:PVar}[V.p]());
function Practice(){if(V.p)return SUBP();const any=someDone(),n=G.miss.length,d=due().length,bk=any&&[...Array(N).keys()].some(learned),W=any?T.map((_,t)=>t).filter(t=>LES[t].some((_,i)=>lesDone(t,i))).sort((a,b)=>(acc(a)??70)-(acc(b)??70)).slice(0,2):[],G0=(t,...r)=>[h('h2.sec',null,t),h('div.list',null,r)];
  return[bar(h('h1.ttl',null,'연습')),h('section.pad.grow',null,h('button.mixb',{on:any?()=>mixUp():null,disabled:!any},h('span',null,h('b',null,'섞어 풀기'),h('span',any?{rich:W.map(t=>T[t][0]).join(', ')+' 위주로 10문제'}:null,any?null:'수업을 하나 끝내면 열려요')),h('i',{html:ICO(IC.play)})),V.qErr&&h('p.small',{role:'alert'},V.qErr),
    ...G0('익히기',ROW1(IC.back,'틀린 문제',n?d?`오늘 ${d}개`:`${n}개 기다리는 중`:'아직 없어요',n?exGo('miss'):null),ROW1(IC.swap,'변형 훈련',`${vDone(Object.keys(VF))} / ${Object.keys(VF).length} 유형`,exGo('var')),ROW1(IC.words,'외우기','낱말, 시약, 이름',exGo('mem'))),
    ...G0('골라 풀기',ROW1('M4 6h9M4 12h9M4 18h9M17 5v14M14 16l3 3 3-3','유형별','생성물, 조건, 순서',exGo('kind')),ROW1('M4 20l4-1L19 8l-3-3L5 16z','손으로 풀기','그리기, 화살표, 입체',exGo('hand')),ROW1(XI,'안 되는 까닭','틀린 합성 찾기',exGo('not')),ROW1('M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11','전공책 문제',!bk?'단원 하나를 끝내면':G.bk===day()?'오늘 풀었어요':'하루 한 문제',bk?()=>bookQ(G.bk===day()):null)),
    ...G0('시험 준비',ROW1('M4 18 10 12l4 4 6-8M15 8h5v5','부별 총정리','모든 개념 한 번씩',exGo('part')),ROW1('M6 3h12v18H6zM9 8h6M9 12h6M9 16h3','모의시험','중간, 기말, 누적',exGo('exam'))))]}
''')
# 자료: 하나로 찾기
cut("function Ref(){","// 입체 모형: 묶음 → 모형",r'''let SRCH=null;const norm0=x=>String(x).toLowerCase().replace(/[\s*_]/g,''),srch=()=>SRCH??=[...GLOSS.map(g=>['용어',g.en,koOf(g),()=>peek(g.t,g.c),g.ko]),...T.map((x,t)=>['단원',x[0],GOAL[t],()=>openCh(t)]),...LES.flatMap((L,t)=>L.map((_,i)=>['수업',lesName(t,i),chName(t),()=>lesson(t,i)])),...TABLES.map((x,k)=>['표',x.n,x.d,()=>{dir=1;V={tab:'ref',tool:'tab',k,seg:x.g,f:V.f};render()}]),...SC3.map((x,m)=>['입체',x[3],G3[x[0]],()=>{dir=1;V={tab:'ref',tool:'model',m};render()}]),...MAPS.flatMap((M,map)=>M.R.map((R,r)=>['반응',`${M.N[R[0]][0]} → ${M.N[R[1]][0]}`,R[2],()=>{dir=1;V={tab:'ref',tool:'road',map,r};render()}]))].map(x=>[x[0],x[1],x[2],x[3],norm0(x[1]),norm0(x[2])+norm0(x[4]||'')]);
function Ref(){const f={model:Model,road:Road,tab:Tabl,pairs:Pairs,list:NoteList,star:Stars}[V.tool];if(f)return f();const out=h('div'),hub=()=>{const box=h('div.m3.mini'),e=h('div.grp',null,h('div.mref',null,box,h('button.mrefb',{on:refGo('model')},h('b',null,'입체 모형'),h('span.small',null,`돌려 보는 분자 ${SC3.length}개`))),
      h('div.list',null,ROW1('M4 5h16v14H4zM4 10h16M10 5v14','표 모음','pKa, 시약, IR, NMR',refGo('tab')),ROW1('M4 5h5v5H4zM15 14h5v5h-5zM9 7.500h5a3 3 0 0 1 3 3V14','반응 지도','무엇이 무엇으로',refGo('road')),ROW1('M4 7h6M4 12h6M4 17h6M14 7h6M14 12h6M14 17h6','헷갈리는 짝',`${PAIRS.length}쌍`,refGo('pairs')),ROW1('M5 4h14v16H5zM8 9h8M8 13h5','한 장 요약','지금 단원',()=>{dir=1;V={tab:'unit',t:Math.max(0,nowCh()),sg:2};render()}),ROW1('m12 4 2.5 5.2 5.7.7-4.2 3.9 1.1 5.7L12 16.700l-5.100 2.800L8 13.800 3.800 9.900l5.700-.700z','내 노트','단어장, 별표, 질문',refGo('list'))));
      return[e,()=>view3(box,['c6','sn2','osp3','benz','ibu'][new Date().getDate()%5],{h:innerHeight<700?100:140})]};
  const show=live=>{const q=norm0(V.f||'');if(!q){const[e,go]=hub();out.replaceChildren(e);if(live)go();else later.push(go);return}
    const L=srch().map(x=>[x,x[4].startsWith(q)?0:x[4].includes(q)?1:x[5].includes(q)?2:9]).filter(x=>x[1]<9).sort((a,b)=>a[1]-b[1]||a[0][1].length-b[0][1].length).slice(0,30);
    out.replaceChildren(L.length?h('div.list',null,L.map(([x])=>h('button.item',{on:x[3]},h('span',null,h('b.cut',{rich:x[1]}),h('span.small.cut',{rich:x[2]})),h('span.kindt',null,x[0])))):h('p.pv',null,'찾는 말이 없어요. 영어나 한국어로 짧게 적어 보세요.'))};
  const inp=h('input',{id:'find',type:'search',autocomplete:'off',placeholder:'용어, 반응, 표, 수업 찾기','aria-label':'자료 찾기',value:V.f||'',oninput:e=>{V.f=e.target.value;show(1)}});show();
  return[bar(h('h1.ttl',null,'자료')),h('section.pad.grow.sc',null,h('div.fnd',null,h('i',{html:ICO('M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM16 16l5 5')}),inp),out)]}
''')
cut("function Sums(){","// ───────── 나 ─────────","")
cut("// 용어 찾기\nfunction Find(){","// 별표와 메모","")
r("bar(h('button.back',{on:()=>{dir=-1;V={tab:'ref',tool:'tab',seg:x.g};render()}}","bar(h('button.back',{on:()=>{dir=-1;V=V.f?{tab:'ref',f:V.f}:{tab:'ref',tool:'tab',seg:x.g};render()}}")
# 기록
cut("// ───────── 나 ─────────","const toolBar=",r'''// ───────── 공부 기록 ─────────
function Me(){if(V.sub)return V.sub==='set'?Setup():Book();const ok=Object.values(G.stats).reduce((a,s)=>[a[0]+s.ok,a[1]+s.n],[0,0]),ls=Object.keys(G.les).length,pr=u=>{let x=0;for(let t=U[u][2];t<U[u][3];t++)x+=isDone(t)?1:lesCount(t)/LES[t].length;return Math.round(x/(U[u][3]-U[u][2])*100)},
    wk=T.map((_,t)=>t).filter(t=>(G.stats[t]?.n||0)>=5&&acc(t)<80).sort((a,b)=>acc(a)-acc(b)).slice(0,innerHeight<700?2:3);
  return[bar(h('button.back',{on:()=>{dir=-1;V={tab:'home'};render()}},chev(),h('span',null,'공부 기록')),h('div.acts',null,icoB(I.gear,'설정',()=>{dir=1;V={tab:'me',sub:'set'};render()}))),h('section.pad.grow',null,h('div.wkc',null,Week()),h('div.sumr',null,[['끝낸 수업',ls],['푼 문제',ok[1]],['정답률',ok[1]?Math.round(ok[0]/ok[1]*100)+'%':'–']].map(([a,b])=>h('span',null,a,h('b',null,b.toLocaleString())))),
    wk.length>0&&[h('div.sech',null,h('h2',null,'조금 약한 단원')),h('div.list',null,wk.map(t=>h('button.item',{on:()=>{dir=1;V={tab:'unit',t,sg:1};render()}},h('span',null,h('b',{rich:T[t][0]})),h('span.small.nw',null,`정답률 ${acc(t)}%`))))],
    innerHeight>=700&&h('div.sech',null,h('h2',null,'단원 진도')),innerHeight>=700&&h('div.pbars',null,U.map((u,i)=>h('button',{on:()=>{dir=1;V={tab:'unit',toc:1,u:i};render()}},h('span',null,uName(u)),meter(pr(i))))))]}
''')
# 설정: 고르는 것은 한 줄에
r("h('h2',null,'화면 밝기'),h('div.opts.o3',{role:'group'},['휴대폰 따라','밝게','어둡게'].map((n,i)=>h('button'+((G.look||0)===i?'.sel':''),","h('div.setr',null,h('b',null,'화면 밝기'),h('div.segc',{role:'group'},['자동','밝게','어둡게'].map((n,i)=>h('button'+((G.look||0)===i?'.on':''),")
r("on:()=>{G.look=i;save();render()}},n))),h('h2',null,'글자 크기'),h('div.opts.o3',{role:'group'},['보통','크게','아주 크게'].map((n,i)=>h('button'+(G.font===i?'.sel':''),","on:()=>{G.look=i;save();render()}},n)))),h('div.setr',null,h('b',null,'글자 크기'),h('div.segc',{role:'group'},['보통','크게','더 크게'].map((n,i)=>h('button'+((G.font||0)===i?'.on':''),")
r("on:()=>{G.font=i;save();render()}},n))),(G.font>0||innerHeight>=660)&&h('p.small',null,G.font?'글자가 커진 만큼 화면을 내려야 할 수 있어요.':'보통이면 모든 화면이 한눈에 들어와요.'),!DEV&&","on:()=>{G.font=i;save();render()}},n)))),!DEV&&")
r("h('section.pad.grow',null,h('div.list',null,\n    !OWN&&","h('section.pad.grow',null,h('div.list.one2',null,\n    !OWN&&")
r("line('시험 날짜',x?","line('시작 위치 다시 정하기','단원을 직접 고르거나 문제로 찾기',()=>{dir=1;S=fresh('ob',{stage:'ob',pg:1});render()}),line('시험 날짜',x?")
# 틀에 붙이기
r("{home:Learn,ex:Practice,ref:Ref,me:Me,dev:Dev}[V.tab]()","{home:Today,unit:()=>V.p?SUBP():Unit(),ex:Practice,ref:Ref,me:Me,dev:Dev}[V.tab]()")
r("V.tab+(V.t??'')+(V.open??'')","V.tab+(V.t??'')+'.'+(V.sg??'')+(V.open??'')")
r("'aria-current':V.tab===k?'page':null","'aria-current':(V.tab==='me'?'home':V.tab)===k?'page':null")
r(",h('i.slide',{css:`left:${ti*25}%`})","")
r("const ti=TABS.findIndex(x=>x[0]===V.tab);\n  ","")
open(p,'w').write(s)
