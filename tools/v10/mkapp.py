import re
L=[None]+open('/home/claude/app_v24/app.js').read().split('\n')
N=lambda f:open('/home/claude/v10/new/'+f+'.js').read().rstrip('\n').split('\n')
def find(p,a=1):
    for i in range(a,len(L)):
        if L[i] is not None and L[i].startswith(p):return i
    raise SystemExit('못 찾음 '+p)
out=[];cur=1
def keep(to):
    global cur;out.extend(L[cur:to]);cur=to
def drop(to):
    global cur;cur=to
def put(*fs):
    for f in fs:out.extend(N(f))
toq=L[find('const toQ='):find('const hits=')]
keep(find('const wOpen='));drop(find('const autoPic='))
i=find('// ───────── 단계별 문제');
keep(find('const autoPic='));drop(i) # autoPic도 뺌
les=N('les');k=les.index('//TOQ');out.extend(les[:k]+toq+les[k+1:])
drop(find('const apOpen='));keep(find('const newOnes='));drop(find('// ───────── 부별 전체 복습'))
keep(find('function playNew('));drop(find('function choose('))
keep(find('// ───────── 공부 흐름'));put('flow');drop(find('function exam('))
keep(find('// 틀린 까닭'));keep(find('const inPre='));drop(find('function load('));keep(find('// 끝낸 주제는'));drop(find('// ───────── 질문, 더 깊이'));put('end')
keep(find('// 첫 화면: 지금 할 것'));drop(find('function Week('));put('learn')
out.append('// 이번 주 일곱 날. 오늘은 공부한 시간만큼 테두리가 참(20분이 한 바퀴)');keep(find('function Map_('));drop(find('const toolBar='));put('tabs')
out.append(L[find('const toolBar=')].replace("V={tab:'notes'}","V={tab:'ref'}"));drop(find('// 헷갈리는 짝'))
keep(find('// 입체 모형'));drop(find('// 용어 찾기'));keep(find('function Notes('));drop(find('function NoteList('))
keep(find('function Lesson('));put('head');drop(find('const ICO='))
keep(find('// 앞뒤로 한 쪽'));put('shift');drop(find('function turn('))
keep(find('function Concept('));put('page');drop(find('// 문제에서 개념으로'))
keep(find('// 예제: 영어'));drop(find('// 표, 반응식'))
keep(find('// ───────── 준비 과정'));drop(find('const preDone='))
out.append("// ───────── 준비 과정: 구조식, 이름, 기호와 영어 ─────────\nconst preDone=k=>k==='s'?G.basic:G.pre[k];");drop(find('const tiles='))
keep(find('function Games('));drop(find('// ───────── 이름과 구조식'))
keep(find('function Puzzles('));drop(find('function puzzle('));out.append('//PUZ')
keep(find('// ───────── 주간 복습'));put('res');drop(find('function Talk('))
keep(find('function Done('));drop(find('function Result('));put('result');drop(find('function Essay('))
keep(find('// 넘치면 간격과'));put('fit');drop(find("addEventListener('resize'"))
keep(len(L))
s='\n'.join(out)
def R(a,b,n=1):
    global s
    if s.count(a)!=n:print('!!',s.count(a),a[:90])
    s=s.replace(a,b)
# 상태
R("ai:false,rev:0}","ai:false,les:{},lv:{},kt:{},at:null,ob:null,tip:0,skipPre:0,rev:0}")
R("for(const k of['pre','preAt','skips','mem','used'])","for(const k of['pre','preAt','skips','mem','used','les','lv','kt'])")
R("if(d)G=d;tidy();","if(d)G=d;tidy();mig10();if(!G.ob&&!S&&!mine.rev)S=fresh('ob',{stage:'ob',pg:0});")
R("if(!S)render();else notice();getSupply();","if(!S||S.stage==='ob')render();else notice();getSupply();")
R("G=d;if(!/INPUT","G=d;mig10();if(!/INPUT")
s=s.replace("async function connect(){",'\n'.join(N('mig'))+"\nasync function connect(){",1)
R("open1=g=>!!G.un[wk(g.en)]||isDone(g.t)","open1=g=>!!G.un[wk(g.en)]||cardSeen(g.t,g.c)")
R(",learned=t=>t<G.topic||!!G.done[t],kTopics",",kTopics")
s=re.sub(r"const stepsLeft=.*\n","",s,1)
# 채점
R("delete s.q.out;s.t0=Date.now();s.q.open=false;dir=1;render()}","delete s.q.out;s.t0=Date.now();s.q.open=false;dir=1;if(!s.q.kq&&G.tip<4)G.tip++;render()}")
R("const slot=inPre()||s.mode!=='lesson'?s.queue[s.i]:null;","const slot=s.queue[s.i];")
R("s.mode==='exam'?EX[s.kind].step:slot?1:Math.min(2,s.streak)","s.mode==='exam'?EX[s.kind].step:1")
R("s.undo={stats:clone(G.stats),miss:clone(G.miss),wrong:clone(G.wrong),streak:s.streak,won:[...s.won],days:clone(G.days)};","const pl=s.kind==='place';s.undo={stats:clone(G.stats),miss:clone(G.miss),wrong:clone(G.wrong),days:clone(G.days)};if(q.kt)G.kt[q.kt]=ok||G.kt[q.kt]===1?1:0;if(s.kind==='up')moved(ok);")
R("if(ok&&q.card!=null&&q.g!=='w')","if(ok&&q.card!=null&&q.g!=='w'&&!pl)")
R("if(!word){const st=","if(!word&&!pl){const st=")
s=re.sub(r"if\(word\);else if\(!ok\)\{const pure=clone\(q\);.*?const m=\{topic:t,q:pure,","if(word||pl||s.slot?.re);else if(!ok){const m={topic:t,q:pure(q),",s,1)
R("if(s.mode!=='exam'){buzz(ok);if(!(ok&&s.mode==='lesson'&&!inPre()&&s.streak===2))SOUND.play","if(s.mode!=='exam'&&!pl){buzz(ok);SOUND.play")
s=re.sub(r"  if\(s\.mode==='lesson'&&!inPre\(\)\)\{s\.streak=ok.*?finish\(\);return\}\}\n","",s,1,re.S)
R("save();if(s.mode==='exam')return step();render()","save();if(s.mode==='exam'||pl)return step();render()")
R("function endExam(){const s=S,ok=s.log.reduce((a,x)=>a+x.pts,0);G.exams[s.kind]","function endExam(){const s=S,ok=s.log.reduce((a,x)=>a+x.pts,0);G.exams[s.ek||s.kind]")
s=s.replace("s.kind==='diag'?1.5:2","2").replace("const slots=","const slots=")
R("s.kind!=='diag'&&h('li',null,'응용","h('li',null,'응용")
R("if(s.kind!=='diag'){s.wait=1;","{s.wait=1;")
R("timed:k!=='diag'&&!!G.timed","timed:!!G.timed")
R("(s.mode==='exam'&&s.kind!=='diag'?","(s.mode==='exam'?")
# 탭
s=re.sub(r"const I=\{home:.*\n","const I={home:'M4 19 9 9l6 6 5-10M4 19h.01M9 9h.01M15 15h.01M20 5h.01',ex:'M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3',ref:'M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11',me:'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c1-5 4.500-6 8-6s7 1 8 6'};\n",s,1)
s=re.sub(r"const TABS=.*\n","const TABS=[['home','학습'],['ex','연습'],['ref','자료'],['me','나']];\n",s,1)
R("{home:Home,map:Map_,exam:Exam,notes:Notes,book:Book}[V.tab]()","{home:Learn,ex:Practice,ref:Ref,me:Me}[V.tab]()")
R("i.slide',{css:`left:${ti*20}%`}","i.slide',{css:`left:${ti*25}%`}")
R("+(V.map??'')+(V.o2?'b':'')","+(V.map??'')+(V.o2?'b':'')+(V.toc?'c':'')+(V.k??'')+(V.t2??'')")
R("V.p??'')","V.p??'')")
R("S.stage==='concept'?`${cT(S)}.${S.card}.${S.step||0}`:S.stage==='basic'?(S.course||'')+S.at:S.stage==='recap'?S.page:","S.stage==='concept'?`${S.mode==='les'&&S.cT==null?'L'+S.ct+'.'+S.li+'.'+S.pg:cT(S)+'.'+S.card+'.'+(S.step||0)}`:S.stage==='ob'?S.pg:S.stage==='ldone'?S.li:")
R("S.stage==='game'||S.stage==='puz'?S.n:S.stage==='words'?'w'+S.at:''","S.stage==='game'||S.stage==='puz'?S.n:''")
R("if(S){if(['concept','quiz','pre','essay'].includes(S.stage)&&S.mode!=='basic')","if(S){if(['concept','quiz','essay'].includes(S.stage)&&!(S.mode==='les'&&S.ct<0&&S.cT==null)&&S.kind!=='place')")
s=s.replace("['quiz','pre'].includes(S.stage)","S.stage==='quiz'").replace("['quiz','pre'].includes(s.stage)","s.stage==='quiz'")
R("(['concept','words','basic','recap','look'].includes(S.stage)||S.stage==='quiz'&&S.mode!=='exam'&&S.q&&S.q.card!=null)","(['concept','look'].includes(S.stage)||S.stage==='quiz'&&S.mode!=='exam'&&S.kind!=='place'&&S.q&&S.q.card!=null)")
# 여기저기
s=s.replace("lesson(g.t,1);S.stage='concept';S.peekOnly=true;S.begun=false;S.queue=[];S.card=g.c;S.step=0;render()","peek(g.t,g.c)")
s=s.replace("lesson(t,1);S.stage='concept';S.peekOnly=true;S.begun=false;S.queue=[];S.card=Math.min(c,C[t].length-1);S.step=0;render()","peek(t,c)")
R("V={tab:'map',t:x.t};dir=1;render()","openCh(x.t)")
R("{dir=1;V={tab:'map',t:R[5]};render()}","openCh(R[5])");R("'이 주제 보기'","'이 단원 보기'")
R("{V={tab:'map',t:n.t};render()}","openCh(n.t)");R("{V={tab:'map',t:x.t};render()}","openCh(x.t)")
s=s.replace("tab:'notes'","tab:'ref'").replace("V={tab:'book'}","V={tab:'me',sub:'set'}").replace("V={tab:'book',sub:k}","V={tab:'me',sub:k}").replace("V.tab==='book'","V.tab==='me'")
R("bar(h('h2',null,'설정'),h('span.small',null,OWN?'기록은 이 폰에 저장돼요':`오늘 Claude를 ${calls}번 불렀어요`))","subBar('me','설정',OWN?null:h('span.small',null,`오늘 Claude를 ${calls}번 불렀어요`))")
R("function Book(){if(!V.sub)return Setup();const","function Book(){const")
R("const back=t=>bar(h('button.back',{on:()=>{dir=-1;V={tab:'me',sub:'set'}","const back=t=>bar(h('button.back',{on:()=>{dir=-1;V={tab:'me',...(V.sub==='date'?{}:{sub:'set'})}")
# 게임 잠금
R("if(['carbon','ends','branch','build'].includes(k))return G.pre.n||G.preAt.n||isDone(9)?'':'준비 과정 \"이름 푸는 법\"을 배우면 열려요';if(k==='sym')return G.pre.r||G.preAt.r||isDone(3)?'':'준비 과정 \"기호 읽는 법\"을 배우면 열려요';const a=PLAYAT[k];return a==null||isDone(a)||G.topic===a?'':`${a+1}번 주제를 배우면 열려요`}","const pre=c=>PRE0.some((p,i)=>p[0]===c&&lesDone(-1,i));if(['carbon','ends','branch','build'].includes(k))return pre('n')||learned(9)?'':'준비 과정에서 이름을 배우면 열려요';if(k==='sym')return pre('r')||learned(3)?'':'준비 과정에서 기호를 배우면 열려요';const a=PLAYAT[k];return a==null||learned(a)||LES[a].some((_,i)=>lesDone(a,i))?'':`${a+1}단원을 배우면 열려요`}")
R("${t+1}번 주제 낱말","${t+1}단원 낱말")
i=open('/home/claude/app_v24/app.js').read()
row=re.search(r"row=(k=>\{const D=deckOf\(k\),L=D\.L\.length,lock=deckLock.*?\})\)?;\n",i,re.S)
g=re.search(r"function Games\(\)\{const g=V\.seg\|\|0,row=(.*?);\n",i,re.S)[1]
R("function buildRound(","const deckRow="+g+";\nfunction buildRound(")
R("const pzOpen=l=>l.t<0?!!(G.pre.n||G.preAt.n||G.topic>0):isDone(l.t)||G.topic===l.t;","const pzOpen=l=>l.t<0?PRE0.some((p,i)=>p[0]==='n'&&lesDone(-1,i))||learned(0):learned(l.t)||LES[l.t].some((_,i)=>lesDone(l.t,i));")
pz=re.search(r"function Puzzles\(\)\{.*?(h\('div\.list',null,PZ\.map.*?\}\)\))\)\]\}",i,re.S)[1]
R("//PUZ","const puzList=()=>"+pz.replace('준비 과정 "이름 푸는 법"을 배우면 열려요','준비 과정에서 이름을 배우면 열려요').replace('번 주제를 배우면','단원을 배우면')+";")
# 손으로 풀기: 배운 단원에서만
s=re.sub(r"^function drill\(type\).*\n  dir=1;S=.*\n","",s,1,re.M)
R("function PNot(","function drill(k){const L=shuffle(handOf(k)).map(x=>({topic:x.topic,q:clone(x.q)})),old=L.filter(x=>isUsed(x.topic,x.q)),q=[...L.filter(x=>!old.includes(x)),...old].slice(0,5);if(!q.length)return;dir=1;S=fresh('review',{kind:'drill',act:k,title:HAND.find(x=>x[0]===k)[1],queue:q.sort((a,b)=>a.topic-b.topic)});load()}\nfunction PNot(")
open('/home/claude/app/app.js','w').write(s)
print(len(s)//1024,'KB')
