p='/home/claude/app/app.js';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a);i=s.index(a);j=s.index(b,i+1);s=s[:i]+new+s[j:]
r("mo(app.querySelector('.slide'),[{transform:`translateX(${(lastTab-ti)*100}%)`},{transform:'none'}],240)","mo(app.querySelector('.foot [aria-current] svg'),[{transform:'scale(.86)'},{transform:'none'}],240)")
r("if(!S&&ti!==lastTab)","const ti=TABS.findIndex(x=>x[0]===V.tab);if(!S&&ti!==lastTab)")
# 한 단원 변형에서 돌아올 곳
r("on:()=>{dir=-1;if(V.vt!=null){V.vt=null;V.pg=0}else V.vu=null;render()}","on:()=>{dir=-1;if(V.tab==='unit')V={tab:'unit',t:V.t,sg:1};else if(V.vt!=null){V.vt=null;V.pg=0}else V.vu=null;render()}")
r("if(s.kind==='var'&&s.from){S=s.from;dir=-1;return render()}S=null;V=s.kd==='var'?","if(s.kind==='var'&&s.from){S=s.from;dir=-1;return render()}S=null;V=V.tab==='home'?{tab:'home'}:V.tab==='unit'?{tab:'unit',t:V.t,sg:1}:s.kd==='var'?")
r("SOUND.play('done');s.graded=null;s.stage='result';save();render()}","if(s.kd==='mix')mark('m');if(s.from2)mark('r');SOUND.play('done');s.graded=null;s.stage='result';save();render()}")
# 시작 위치 고르기를 설정에서 열었을 때도 뒤로 갈 수 있음(그대로)
# 수업 시간, 준비 과정 낱말 확인
r("stage:'concept',ans:{},ask0:!!o.quiz});","stage:'concept',ans:{},ask0:!!o.quiz,t00:Date.now()});")
r("async function toChecks(){const s=S,t=s.ct;if(t<0)return lesEnd();","""const preW=s=>[...new Map(s.pages.flatMap(p=>p.b!=null&&COURSE[p.co].L[p.b].w||[]).map(w=>[w[0],w])).values()];
// 준비 과정의 낱말은 읽고 끝내지 않고 바로 세 개를 물어봄
function preChecks(s){const W=preW(s),A=shuffle([...W]).slice(0,3);return A.map((w,i)=>{const oth=f=>shuffle(W.filter(x=>x!==w)).slice(0,3).map(x=>[f(x),`${x[0]}의 뜻은 ${x[1]}${/[가-힣]$/.test(x[1])&&(x[1].charCodeAt(x[1].length-1)-44032)%28?'이에요':'예요'}.`]),q=i%2?ownQ(null,[`"${w[2]||w[1]}"에 맞는 말은 무엇일까요?`,[[w[0],''],...oth(x=>x[0])],`${w[0]}, ${w[1]}. ${w[2]||''}`]):ownQ(null,[`${w[0]}의 뜻은 무엇일까요?`,[[w[1],''],...oth(x=>x[1])],`${w[0]}, ${w[1]}. ${w[2]||''}`]);return{topic:0,q:{...mix(q),g:'w'}}})}
async function toChecks(){const s=S,t=s.ct;if(t<0){if(preW(s).length<4||s.ask0)return lesEnd();s.stage='quiz';s.begun=true;s.queue=preChecks(s);s.n0=s.queue.length;s.i=0;return load()}""")
r("done=()=>s.ct<0?lesEnd():toChecks()","done=()=>toChecks()")
# 이전 단추는 그림 하나로, 첫 쪽에서는 아는 수업을 문제로 건너뜀
r("// 수업의 한 쪽. 개념, 까닭, 준비 과정 가운데 하나","const prevB=()=>h('button.alt.pv0',{'aria-label':'이전 쪽',on:()=>turn(-1)},chev()),skipB=s=>s.ct>=0&&!lesDone(s.ct,s.li)&&btn('이미 알아요',()=>{s.ask0=1;toChecks()},'alt');\n// 수업의 한 쪽. 개념, 까닭, 준비 과정 가운데 하나")
r("h('div.nav',null,s.pg>0&&btn('이전',()=>turn(-1),'alt'),E&&rv<n?","h('div.nav',null,s.pg>0?prevB():skipB(s),E&&rv<n?")
r("btn(last?(s.ct<0?'끝내기':'확인 문제 풀기'):'다음',()=>last?done():turn(1),wait?'alt':'go')","btn(last?'확인 문제 풀기':'다음',()=>last?done():turn(1),wait?'alt':'go')")
r("h('div.nav',null,s.pg>0&&btn('이전',()=>turn(-1),'alt'),btn(end?'확인 문제 풀기':'다음'","h('div.nav',null,s.pg>0&&prevB(),btn(end?'확인 문제 풀기':'다음'")
r("h('div.nav',null,k>0&&btn('이전',()=>turn(-1),'alt'),btn(k<n-1?'다음'","h('div.nav',null,k>0&&prevB(),btn(k<n-1?'다음'")
r("h('div.nav',null,s.pg>0&&btn('이전',()=>turn(-1),'alt'),btn(last?'끝내기':'다음'","h('div.nav',null,s.pg>0&&prevB(),btn(last?(s.ct<0&&preW(s).length>3?'확인 문제 풀기':'끝내기'):'다음'")
# 낱말표는 납작한 목록
r("c.w&&h('div.wgrid'+(c.w.length<7?'.w1':''),null,","c.w&&h('div.wgrid'+(c.w.length>6?'.wg2':''),null,")
# 수업 머리: 나가기는 X
r("h('div.bar.pbar',null,h('button.back.bk',{on:leave,'aria-label':'뒤로, '+title},chev())","h('div.bar.pbar',null,s.cT==null&&s.kind!=='var'&&s.mode!=='peek'?h('button.back.bk',{on:leave,'aria-label':'나가기, '+title,html:ICO(XI)}):h('button.back.bk',{on:leave,'aria-label':'뒤로, '+title},chev())")
# 끝 화면
cut("  const n=nextNode(t),N0=lessons(t).length,L=t<0?null","const CK2=",r'''  const n=nextNode(t),N0=lessons(t).length,L=t<0?null:LES[t][s.li],c=L&&C[t][L.c],W=L?GLOSS.filter(g=>g.t===t&&(g.c===L.c||L.x?.includes(g.c))).slice(0,8):[],PW=t<0?preW(s):[],nx=n<N0?lesName(t,n):t<0?'1단원으로':n===N0?'실력 올리기':n===N0+1?'단원 시험':t<LAST?chName(t+1):'',mn=Math.max(1,Math.round((s.dur??=Date.now()-(s.t00||Date.now()))/6e4)),F=L&&famsAt(t,L.c).length>0;
  const nw=W.length||PW.length,key=c?.p&&!(L.r&&L.r[1]<50)?c.p:'';
  return h('section.pad.grow.card.fin',null,h('div.head.mid1',null,h('i.okb',{html:CK2}),h('h1.h.big',{rich:s.title}),h('p.goalp',null,s.n0>0?s.ok1===s.n0?'확인 문제를 한 번에 모두 맞혔어요':'틀린 문제는 며칠 뒤에 다시 나와요':'수업을 마쳤어요')),
    h('div.tri',null,[s.n0>0&&['맞힌 문제',`${s.ok1} / ${s.n0}`],nw>0&&['새 낱말',nw],['걸린 시간',`${mn}분`],['이 단원',`${lesCount(t)} / ${N0}`]].filter(Boolean).slice(0,3).map(([a,b])=>h('span',null,a,h('b',null,String(b))))),
    key&&h('div.keyl',null,reader(key,true)),
    W.length>0&&h('div.chips',null,W.map(g=>h('button',{lang:'en',rich:g.en,on:e=>popMol(e.currentTarget,g.en,WD[wk(g.en)]?.f||nameOf(g.en)||'',[/[가-힣]/.test(g.ko)&&g.ko,WD[wk(g.en)]?.d||PLAIN[wk(g.en)]].filter(Boolean).join('. ')||g.ko)}))),
    F?h('button.link.alt2',{on:()=>startVar({type:'choice',question:'',card:L.c,step:1,v:famsAt(t,L.c)},t)},'이 개념, 다른 문제로 더 풀기'):L?.x?.length>0&&h('button.link.alt2',{on:()=>peek(t,L.x[0],s)},'다른 말로 한 번 더 보기'),
    h('div.nav',null,btn('그만하기',leave,'alt'),btn(nx?`다음: ${clip(nx.replace(/\*/g,''),18)}`:'끝',()=>nx?toNode(t,n):leave())))}
''')
r("L.m&&stage3(L.m,{les:1}),reader(L.y,1),h('div.nav'","L.m&&stage3(L.m,{les:1}),reader(L.y,1),!L.m&&innerHeight>=700&&(A=>A.length>0&&figs(A.map(([a,b])=>[b,a]),A.length>1?88:112))(molsIn(L.y,3)),h('div.nav'")
r("const r=(k,sub,on)=>{const e=G.exams[k];","const nx=nextEx(),r=(k,sub,on)=>{const e=G.exams[k];")
r("return k&&h('span.score',null,`${G.weeks[k].ok} / ${G.weeks[k].n}`)})())))]}","return k&&h('span.score',null,`${G.weeks[k].ok} / ${G.weeks[k].n}`)})())),h('div.sech',null,h('h2',null,'내 시험')),h('div.list',null,ROW1(IC.cal,'시험 날짜',nx?`${nx[0]} ${dleft(nx[1])?'D-'+dleft(nx[1]):'오늘'}`:'정해 두면 남은 날을 알려요',()=>{dir=1;V={tab:'me',sub:'date',b:'ex'};render()})))]}")
r("V={tab:'me',...(V.sub==='date'?{}:{sub:'set'})};render()}},chev(),t));","V=V.b==='ex'?{tab:'ex',p:'exam'}:V.sub==='date'?{tab:'home'}:{tab:'me',sub:'set'};render()}},chev(),t));")
r("    W.length>0&&h('div.chips',null,W.map(","    PW.length>0&&h('div.chips',null,PW.map(w=>h('button',{lang:'en',rich:w[0],on:e=>popMol(e.currentTarget,w[0],'',[w[1],w[2]].filter(Boolean).join('. '))}))),\n    W.length>0&&h('div.chips',null,W.map(")
# ── 문제 ──
r("function tapText(el,text){","// 문제는 톡 누르면 번역, 화학 낱말은 꾹 누르면 뜻\nfunction tapText(el,text){")
r("e.className='tw u'+(t.length<17?' nb':'');e.onclick=ev=>{ev.stopPropagation();const m=meaning(t,x);","e.className='tw u'+(t.length<17?' nb':'');hold(e,()=>{const m=meaning(t,x);")
r("+(w?.d&&!m.includes(w.d)?`. ${w.d}`:''))}}return e}))}","+(w?.d&&!m.includes(w.d)?`. ${w.d}`:''))})}return e}))}\n// 영어와 우리말을 톡 눌러 오감\nfunction flipQ(el,en,ko,on){let k=false;const put=()=>{k?richC(el,ko):tapText(el,en);el.lang=k?'ko':'en'};put();el.tabIndex=0;el.setAttribute('role','button');el.setAttribute('aria-label','누르면 번역');el.onclick=()=>{k=!k;on?.(k);put();fit()};el.onkeydown=e=>{if(e.key==='Enter')el.click()}}")
r("const q=h('p.exq',{lang:'en'}),n=E.e.length;tapText(q,E.q);return[q,h('p.exk',{richc:E.ko}),","const q=h('p.exq.qt',{lang:'en'}),n=E.e.length;flipQ(q,E.q,E.ko);return[q,")
r("function Quiz(){const s=S,q=s.q,ex=s.mode==='exam',box=h('section.pad.grow.quiz',{'aria-live':'polite'});\n  if(s.err)return box.append(fail(s.err,s.again)),box;if(!q)return box.append(wait(s.wait)),box;const g=s.graded;",
  "function Quiz(){const s=S,q=s.q,ex=s.mode==='exam',sec=h('section.pad.grow.quiz',{'aria-live':'polite'}),box=h('div.stem');\n  if(s.err)return sec.append(fail(s.err,s.again)),sec;if(!q)return sec.append(wait(s.wait)),sec;const g=s.graded;sec.append(box);if(g)sec.classList.add('done');")
r("tip?q.inKo?'다시 꾹 누르면 영어로':'문장을 꾹 누르면 번역, 밑줄은 눌러서 뜻 보기':''","tip?q.inKo?'한 번 더 누르면 영어로':'누르면 번역, 낱말은 꾹 눌러 뜻 보기':''")
r("if(!q.kq){hold(qt,flip);qt.onkeydown","if(!q.kq){qt.onclick=flip;qt.onkeydown")
r("if(act){box.classList.add('hand');act(box,q,g)}\n  else if(q.options)box.append(h('div.opts'","if(act){sec.classList.add('hand');act(sec,q,g)}\n  else if(q.options)sec.append(h('div.opts'")
r(":h('i.xb',{role:'button','aria-label':`${i+1}번 보기 지우기`,title:'아닌 것 지우기',html:ICO('M7 7l10 10M17 7 7 17')}));\n    if(!g){",":G.xo?h('i.xb',{role:'button','aria-label':`${i+1}번 보기 지우기`,title:'아닌 것 지우기',html:ICO('M7 7l10 10M17 7 7 17')}):null);\n    if(!g&&G.xo){")
r("    box.append(h('form.num',{","    sec.append(h('form.num',{")
r("  if(!g&&!ex)box.append(h('button.link.dk'","  if(!g&&!ex)sec.append(h('button.link.dk'")
r("s.kind==='place'?'모르겠어요':'모르겠어요, 풀이 보기'","'모르겠어요'")
# 채점 뒤: 까닭과 짧은 풀이를 바로 보여 줌
r("key=(g.pick==null?'시간 안에 풀지 못했어요. ':'')+(w||(q.say&&(q.say+' '))||'')+(w||q.say&&!g.ok?'':sum);",
  "say1=(q.say||'').replace(q.solution,'').trim(),long=(st||[]).join(' ').length,inl=!g.ok&&st&&st.length>1&&st.length<4&&long<150&&!pics0(q)&&innerHeight>=700,key=(g.pick==null?'시간 안에 풀지 못했어요. ':'')+(inl?w||say1:(w||(q.say&&(q.say+' '))||'')+(w||q.say&&!g.ok?'':sum));")
r("    box.append(h('div.res.'+(g.ok?'good':q.dk?'soft2':'bad'),null,h('p.verdict',null,","    const more1=(q.options||[]).some((o,i)=>!o.ok&&o.why&&i!==g.pick)||!inl&&(st?.length>1||q.type==='draw');\n    sec.append(h('div.res.'+(g.ok?'good':q.dk?'soft2':'bad'),null,h('div.vrow',null,h('p.verdict',null,")
r(":q.dk?'정답을 보여 줄게요':g.pts?'절반 맞았어요':'아쉬워요'),\n      h('p',{richc:key}),",":q.dk?'정답을 보여 줄게요':g.pts?'절반 맞았어요':'아쉬워요'),more1&&h('button.link',{on:()=>solve(q,s.qt,inl)},inl?'다른 보기는?':'자세한 풀이')),\n      key&&h('p',{richc:key}),inl&&h('ol.sol',null,st.map(x=>h('li',{richc:x}))),")
r("look?[h('div.nav.same',null,btn('풀이',()=>solve(q,s.qt),'alt'),va&&btn('변형 문제',()=>startVar(q,s.qt),'alt')),h('div.nav.same',null,btn('이전',()=>turn(-1),'alt',{disabled:s.look===0}),btn(","look?[h('div.nav',null,h('button.alt.pv0',{'aria-label':'이전 문제',disabled:s.look===0,on:()=>turn(-1)},chev()),va&&btn('변형 문제',()=>startVar(q,s.qt),'alt'),btn(")
r("      s.kind==='dev'?h('div.nav',null,btn('풀이',()=>solve(q,s.qt),'alt')):\n      h('div.nav',null,btn('풀이',()=>solve(q,s.qt),'alt'),va&&btn('변형 4개',","      s.kind==='dev'?null:\n      h('div.nav',null,va&&btn('변형 4개',")
r("  return box}\n// 풀이 그림에서 빼는 용매","  return sec}\nconst pics0=q=>!!q.options?.every(o=>o.s);\n// 풀이 그림에서 빼는 용매")
r("save();if(s.mode==='exam'||pl)return step();render();if(q.dk&&s.kind!=='dev')solve(q,t)}","save();if(s.mode==='exam'||pl)return step();render()}")
r("function solve(q,t){const fig0=q.type==='draw'?","function solve(q,t,alt){const fig0=q.type==='draw'?")
r("const more=h('div.whyl',{hidden:true},","const more=h('div.whyl',{hidden:!alt},")
r("tg=bad.length>0&&h('button.link.whyb'","tg=!alt&&bad.length>0&&h('button.link.whyb'")
r("drawer('풀이',fig0,h('ol.sol',null,st.map(x=>h('li',{richc:x}))),tg,more)","drawer(alt?'다른 보기는 왜 아닐까요':'풀이',fig0,!alt&&h('ol.sol',null,st.map(x=>h('li',{richc:x}))),tg,more)")
# 게임의 단추 차례도 다른 화면과 같게: 그만하기는 왼쪽, 다음은 오른쪽
r("nav=(t,on,off)=>h('div.nav.same',null,btn(t,on,'go',{disabled:!!off}),quit);","nav=(t,on,off)=>h('div.nav',null,quit,btn(t,on,'go',{disabled:!!off}));")
r("h('div.nav.same',null,btn('한 번 더',()=>play(s.deck,s)),quit)","h('div.nav',null,quit,btn('한 번 더',()=>play(s.deck,s)))")
r("h('div.nav.same',null,btn('한 번 더',()=>puzzle(s.lv,s)),quit)","h('div.nav',null,quit,btn('한 번 더',()=>puzzle(s.lv,s)))")
r("h('div.nav.same',null,btn('다음',()=>{dir=1;pzNext()},'go',{disabled:!all}),quit)","h('div.nav',null,quit,btn('다음',()=>{dir=1;pzNext()},'go',{disabled:!all}))")
r("h('div.nav.same',null,btn('수업 보기',()=>lesson(t,s.li)),btn('그만하기',leave,'alt'))","h('div.nav',null,btn('그만하기',leave,'alt'),btn('수업 보기',()=>lesson(t,s.li)))")
# 에세이 문제도 같은 손짓
r("tabIndex:0,role:'button',hold:el=>{s.ko=!s.ko;if(s.ko)rich(el,e.ko);else tapText(el,e.q,el.nextSibling);el.lang=s.ko?'ko':'en';fit()}});if(s.ko){rich(qt,e.ko);qt.lang='ko'}const eh=h('p.small',null,'밑줄 친 용어를 누르면 뜻, 꾹 누르면 번역');if(!s.ko)tapText(qt,e.q,eh);box.append(qt,eh)}","});flipQ(qt,e.q,e.ko);box.append(qt)}")
# ── 아래 도구 줄: 다섯 개까지 ──
cut("  const more=()=>{const shut=drawer('더 보기'","// 연습장: 문제 위에",r'''  const more=()=>{const xs=!g&&q?.options&&s.mode!=='exam',shut=drawer('더 보기',h('div.list',null,[[q&&'개념의 표 보기',()=>refSheet(s.qt)],[q&&!q.kq&&canSay()&&'영어로 듣기',()=>say(q.question)],[xs&&(G.xo?'보기 지우기 끄기':'보기 지우기 켜기'),()=>{G.xo=!G.xo;save();render()}],['질문하기',ask1],[q&&s.mode!=='exam'&&'문제가 이상해요, 빼 주세요',report]].filter(x=>x[0]).map(ITEM)))};
  const ITEM=([a,f])=>h('button.item.one',{on:()=>{$('.sheet .grab .ico')?.click();setTimeout(f,calm.matches?0:240)}},h('b',null,a)),ask1=()=>{s.ask=1;askBar();$('#say')?.focus()};
  if(s.stage==='concept'){const t=cT(s),c=C[t][s.card],ck=t+'-'+s.card,k=Math.min(s.step||0,steps(c)-1),x=c.st?.[k]||c.s?.[k],why=s.mode==='les'&&s.cT==null&&s.pages[s.pg]?.y,st=G.stars.includes(ck),so=pageSolids(),
      m2=()=>drawer('더 보기',h('div.list',null,[[canSay()&&(OWN||!s.pages)&&'소리로 듣기',()=>say((why?LES[s.ct][s.li].y:x?x.p:c.p).replaceAll('*',''),'ko')],[G.memos[ck]?'메모 고치기':'메모 쓰기',()=>memo(ck,c.h)],[!OWN&&'더 깊이 알아보기',()=>open('deep')]].filter(y=>y[0]).map(ITEM)));
    return[so.length>0&&it('cube','입체',()=>open3(so),{l:'입체로 보기'}),it('ref','표',()=>refSheet(t)),it('star','별표',()=>{const i=G.stars.indexOf(ck);if(i>=0)G.stars.splice(i,1);else G.stars.unshift(ck);save();askBar()},{hot:st}),askB,it('more','더 보기',m2,{hot:!!G.memos[ck]})].filter(Boolean)}
  if(s.mode==='exam'||s.stage==='essay')return[it('pad','연습장',openInk),it('ref','표',()=>refSheet(s.qt??s.topic))].slice(0,s.mode==='exam'?1:2);if(!q)return[askB];
  const hintOff=(!q.hint&&!q.options)||(q.hinted||0)>1,so=solids(q,g).length>0&&it('cube','입체',()=>open3(solids(q,s.graded)),{l:'입체로 보기'}),con=q.card!=null&&it('concept','개념',()=>toCard(q.card)),mo1=it('more','더 보기',more);
  if(g)return[con,so,askB,mo1].filter(Boolean);
  return[it('hint','힌트',()=>{q.hinted=(+q.hinted||0)+1;if(!q.hint)q.hinted=2;if(q.hinted===2&&q.options)q.cut=q.options.findIndex((o,i)=>!o.ok&&!q.out?.[i]);render()},{off:hintOff}),so,it('pad','연습장',openInk,{hot:!!(s.ink?.id===idOf(q)&&s.ink.n)}),con,mo1].filter(Boolean)}
''')
# ── 한 화면 맞춤: 글자는 키우지 않음. 남는 자리에는 그림만 키움 ──
cut("// 한 화면 맞춤:","// 낱말이 칸보다 길어",r'''// 한 화면 맞춤: 글자 크기는 늘 같고, 자리가 남으면 그림만 조금 키움. 넘치면 간격과 글자를 한 단계씩 줄임
function fit(){const a=$('#app'),m=a.querySelector('.mid'),s=m?.querySelector('.grow');if(!s||a.querySelector('.sheet')||/INPUT|TEXTAREA/.test(document.activeElement?.tagName)&&document.activeElement.type!=='range')return;
  const c=['t1','t2','t3','t4'],z=v=>s.style.setProperty('--z',v),H=()=>[...m.children].reduce((a,e)=>a+(e.matches('.peek,.inkover')?0:e.offsetHeight),0),ok=()=>H()<=m.clientHeight+1&&s.scrollWidth<=s.clientWidth+1&&!tight1(s);a.classList.remove(...c);z(1);if(G.font||s.matches('.sc'))return;
  const q=s.matches('.quiz')&&S?.q;if(q){s.classList.remove('col','only');if(q.options&&!q.options[0].s&&(!S.graded||q.col)){s.classList.add('col');q.col=ok();if(!q.col)s.classList.remove('col')}}
  if(ok()){if(S&&(q||s.matches('.card'))&&s.querySelector('.fig svg,.qm svg'))for(const v of[1.3,1.2,1.1]){z(v);if(ok())return}z(1);return}
  for(const x of c){a.classList.add(x);if(ok())return}for(const v of[.9,.8,.7,.6]){z(v);if(ok())return}if(q?.options&&S.graded){z(1);a.classList.remove(...c);s.classList.add('col','only');for(const x of['',...c]){if(x)a.classList.add(x);if(ok())return}}}
''')
# 처음 소개: 그림은 위, 글은 짧게
r("'원자 하나부터 전공책 문제까지, 하루 20분씩 이어 가요.'","'원자 하나부터 전공책 문제까지'")
# 개발자 모드 화면 목록
r("['배우기',()=>{V={tab:'home',t:0}}],['단원 고르기',()=>{V={tab:'home',toc:1,u:null}}],...U.map((u,i)=>[u[0],()=>{V={tab:'home',toc:1,u:i}}]),","['오늘',()=>{V={tab:'home'}}],['준비 과정',()=>{V={tab:'unit',t:-1}}],['단원 고르기',()=>{V={tab:'unit',toc:1,u:null}}],...U.map((u,i)=>[u[0],()=>{V={tab:'unit',toc:1,u:i}}]),")
r("...T.map((x,t)=>[`${t+1}단원 길`,()=>{V={tab:'home',t}}]),","...T.flatMap((x,t)=>['수업','문제','정리'].map((n,sg)=>[`${t+1}단원 ${n}`,()=>{V={tab:'unit',t,sg}}])),")
r("['용어 사전',()=>{V={tab:'ref',tool:'find'}}],['한 장 요약',()=>{V={tab:'ref',tool:'sum'}}],","['찾기',()=>{V={tab:'ref',f:'SN2'}}],")
r("['나',()=>{V={tab:'me'}}]","['공부 기록',()=>{V={tab:'me'}}]")
open(p,'w').write(s)
f='/home/claude/app/feel.js';t=open(f).read();a="closest?.('button,.tw,.qt,.read b,.hit,[role=button]')";assert t.count(a)==1;t=t.replace(a,"closest?.('button,.qt,.read b,.hit,[role=button]')");open(f,'w').write(t)
