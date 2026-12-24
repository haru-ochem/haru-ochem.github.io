p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("s.stage='ldone';s.pop=true;SOUND.play('done');save();render()}\nfunction toNode","sparkle(s);s.stage='ldone';s.pop=true;SOUND.play('done');save();render()}\nfunction toNode")
# 오늘
R("`D-${dleft(x[1])}`:'오늘'}`),icoB(I.me,'공부 기록'","`D-${dleft(x[1])}`:'오늘'}`),sk>0&&h('button.strk'+(D.q||D.l?'.on':''),{'aria-label':`${sk}일째 이어 가는 중${D.q||D.l?'':', 오늘은 아직'}`,on:()=>{dir=1;V={tab:'me'};render()}},h('i',{html:ICO(FLAME)}),String(sk)),icoB(I.me,'공부 기록'")
R("D=G.days[day()]||{},H=innerHeight;","D=G.days[day()]||{},H=innerHeight,sk=ready?streakDays():0;")
R("ms=due().length,wn=any?","rc=any?revCnt():0,wn=any?")
R("(ms||D.r)&&['틀린 문제 다시 풀기',ms?`${ms}개`:'',!ms,ms?()=>review():null],any&&['섞어 풀기','10문제',!!D.m,()=>mixUp()],","(rc>0||D.v)&&['오늘의 복습',`${rc}문제`,!!D.v,rc?()=>daily():null],")
R("['낱말 외우기',`${wn}개 남음`,(D.g||0)>=8,()=>play('all')]].filter(Boolean),","['낱말 외우기',`${wn}개 남음`,(D.g||0)>=8,()=>play('all')]].filter(Boolean),LL=!nextLes(),dn1=J.filter(x=>x[2]).length+(D.l?1:0),tn=J.length+(LL&&!D.l?0:1),gift=any&&(dn1>=tn||D.mc!=null),\n   ")
R("(J.length?44+J.length*52:0),A=ahead","(any?96+J.length*52:0),A=ahead")
R("J.length>0&&[h('div.sech',null,h('h2',null,'오늘 할 일')),h('div',null,J.map(([a,b,d,f])=>h('button.todo'+(d?'.d':''),{on:f,disabled:!f},h('i.ck',{html:ICO(IC.ck)}),h('span',null,a),h('span.small.nw',null,d?'끝':b))))],",
"any&&[h('div.sech',null,h('h2',null,'오늘 할 일')),h('div',null,[!(LL&&!D.l)&&['수업 하나',nd.les?`${nd.m}`:'',!!D.l,nd.run],...J].filter(Boolean).map(([a,b,d,f])=>h('button.todo'+(d?'.d':''),{on:f,disabled:!f},h('i.ck',{html:ICO(IC.ck)}),h('span',null,a),h('span.small.nw',null,d?'끝':b))),h('button.todo.gift'+(gift?'.on':''),{on:gift?cardGet:null,disabled:!gift},h('i.ck',{html:ICO(gift?DI.cube:'M7 11V8a5 5 0 0 1 10 0v3M5 11h14v9H5z')}),h('span',null,'오늘의 분자'),h('span.small.nw',null,D.mc!=null?CARDS[D.mc][1]:gift?'열어 보기':`${dn1} / ${tn}`)))],")
R("return{h:lesName(t,i),m:`${m}분`,","return{les:1,h:lesName(t,i),m:`${m}분`,")
R("// 지금 칸 다음에 이어지는 칸들","// 아직 안 들은 수업이 남아 있는지\nconst nextLes=()=>[-1,...T.keys()].some(t=>!allLes(t)&&!(t<0&&G.topic>0));\n// 지금 칸 다음에 이어지는 칸들")
# 연습
R("ROW1(IC.words,'외우기','낱말, 시약, 이름',exGo('mem'))),","ROW1(IC.words,'외우기','낱말, 시약, 이름',exGo('mem')),ROW1('M12 7v5l3 2M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z','1분 도전',G.bz?`최고 ${G.bz[0]}개`:'60초 안에 몇 개나',any?blitz:null)),")
R("ROW1(XI,'안 되는 까닭','틀린 합성 찾기',exGo('not')),","")
# 결과
R("const s=S,t=s.ct,ok=s.log.reduce((a,x)=>a+x.pts,0),n=s.mode==='exam'?s.queue.length:s.res.length,","const s=S,t=s.ct,L1=s.log.filter(x=>!x.re),ok=L1.reduce((a,x)=>a+x.pts,0),bz=s.kd==='bz',rev=s.kd==='rev',ml=rev?(s.ml||[]).filter(x=>x[3]>x[2]).sort((a,b)=>b[3]-a[3]).slice(0,innerHeight<700?3:4):[],n=s.mode==='exam'?s.queue.length:L1.length,")
R("s.part!=null?['계속하기',()=>partReview(s.part)]:","bz?['한 번 더',blitz]:rev?null:s.part!=null?['계속하기',()=>partReview(s.part)]:")
R("const title=up?","const title=bz?`${ok}개 맞혔어요`:up?")
R(",sub=s.late?",",sub=bz?ok>s.best?s.best?`지금까지 가장 많이 맞혔어요. 전에는 ${s.best}개였어요`:'첫 기록이에요':`최고 기록은 ${s.best}개예요`:s.late?")
R("h('h1.h.big',null,title),h('p.read',null,sub)),\n    up&&","h('h1.h.big',null,title),h('p.read',null,sub),skLine(s)),\n    ml.length>0&&h('div.mls',null,h('h2',null,'기억이 버티는 날이 늘었어요'),ml.map(([t,c,a,b])=>h('div',null,h('span.cut',{rich:lesName(t,Math.max(0,LES[t].findIndex(l=>l.c===c)))}),h('b',null,`${a}일`,h('i',{html:ICO('M5 12h14M13 6l6 6-6 6')}),`${b}일`)))),\n    up&&")
R("!s.vp&&!up&&!unit&&bad.length>0&&h('div.list'","!s.vp&&!up&&!unit&&!bz&&!rev&&bad.length>0&&h('div.list'")
R(":s.kd==='not'?{tab:'ex',p:'not'}:s.from2==='miss'",":bz?{tab:'ex'}:s.kd==='not'?{tab:'ex',p:'not'}:s.from2==='miss'")
R("'틀린 문제는 내일부터 다시 나와요':'수업을 마쳤어요')),","'틀린 문제는 내일부터 다시 나와요':'수업을 마쳤어요'),skLine(s)),")
# 기록
R("innerHeight>=700&&h('div.sech',null,h('h2',null,'단원 진도')),innerHeight>=700&&h('div.pbars',null,U.map((u,i)=>h('button',{on:()=>{dir=1;V={tab:'unit',toc:1,u:i};render()}},h('span',null,uName(u)),meter(pr(i))))))]}","memMap(),innerHeight>=800&&h('div.sech',null,h('h2',null,'단원 진도')),innerHeight>=800&&h('div.pbars',null,U.map((u,i)=>h('button',{on:()=>{dir=1;V={tab:'unit',toc:1,u:i};render()}},h('span',null,uName(u)),meter(pr(i))))))]}\n// 지금 떠올릴 수 있는 개념 수와 앞으로 이레 동안 다시 볼 개념 수\nfunction memMap(){const A=memAll();if(!A.length)return null;const n=dn(),ok=Math.round(A.reduce((a,x)=>a+x.r,0)),B=[...Array(7)].map((_,i)=>A.filter(x=>i?x.at===n+i:x.at<=n).length),mx=Math.max(4,...B);\n  return[h('div.sech',null,h('h2',null,'기억'),h('span.small',null,`지금 떠올릴 수 있는 개념 ${ok} / ${A.length}`)),h('div.mbar',{role:'img','aria-label':'앞으로 이레 동안 다시 볼 개념 수: '+B.join(', ')},B.map((x,i)=>h('span'+(i?'':'.t'),null,h('b',null,x?String(x):''),h('i',{css:`height:${Math.round(x/mx*48)}px`}),h('small',null,i?'일월화수목금토'[(new Date().getDay()+i)%7]:'오늘'))))]}")
R("['정답률',ok[1]?Math.round(ok[0]/ok[1]*100)+'%':'–']]","['이어 온 날',streakDays()]]")
R("h('div.wkc',null,Week()),h('div.sumr'","h('div.wkc',null,Week()),h('div.sumr'")
# 물음별에 안 되는 까닭
open(p,'w').write(s)
