import re
p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    if s.count(a)!=n:print('!!',s.count(a),a[:100])
    s=s.replace(a,b)
R("'단어장, 별표, 질문',refGo('list')))))]}","'단어장, 별표, 질문',refGo('list'))))]}")
# Basic
i=s.index("function Basic(){");j=s.index("// 영어 문장을 낱말마다",i);B=s[i:j]
B=B.replace("function Basic(){const s=S,ck=s.course||'s'","function Basic(end){const s=S,ck=s.course")
B=B.replace("a=s.ans[s.at]??={on:[]},last=s.at===n-1","a=s.ans[ck+s.at]??={on:[]},last=!!end,open1=!c_ok(c,a)")
B=re.sub(r"  const end=\(\)=>\{if\(!preDone.*?\n","",B,count=1)
B=re.sub(r"sec\.append\(h\('div\.nav',null,s\.at>0&&.*?\)\)\);return sec\}","sec.append(h('div.nav',null,s.pg>0&&btn('이전',()=>turn(-1),'alt'),btn(last?'끝내기':'다음',()=>last?end():turn(1),open1?'alt':'go')));return sec}",B,count=1)
s=s[:i]+"// 직접 해 보는 쪽은 맞히기 전까지 다음 단추를 옅게 둠\nconst c_ok=(c,a)=>!(c.ask||c.tap)||!!a.ok;\n"+B+s[j:]
# Quiz
R("hint=h('p.small'),put=()=>{if(q.inKo)richC(qt,q.ko);else tapText(qt,q.question);qt.lang=q.inKo?'ko':'en';hint.textContent=q.inKo?'다시 꾹 누르면 영어로 돌아가요':'꾹 누르면 번역, 밑줄 친 용어를 누르면 뜻과 구조'}","tip=!q.kq&&!ex&&s.kind!=='place'&&G.tip<4&&!g,hint=h('p.small.tip'),put=()=>{if(q.inKo||q.kq)richC(qt,q.ko);else tapText(qt,q.question);qt.lang=q.inKo||q.kq?'ko':'en';hint.textContent=tip?q.inKo?'다시 꾹 누르면 영어로':'문장을 꾹 누르면 번역, 밑줄은 눌러서 뜻 보기':'';hint.hidden=!tip}")
R("fit()};hold(qt,flip);qt.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();flip()}};put();","fit()};if(!q.kq){hold(qt,flip);qt.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();flip()}}}put();")
s=re.sub(r"  if\(s\.mode!=='lesson'\|\|inPre\(\)\)box\.append\(h\('p\.small\.where'.*?\n","",s,count=1)
R("box.append(gap(),qt,h('div.vr.rq',null,hint,sayB(q.question)||''));","box.append(qt,hint);")
R(",gap=()=>h('i.gap');",";")
R("box.append(gap());const act=","const act=")
R("cap.textContent=!can?'':lock?'답을 고른 뒤 그림을 누르면 숨은 C와 H가 보여요':q.open?'다시 누르면 원래 그림으로 돌아가요':'그림을 누르면 숨은 C와 H가 보여요'","cap.textContent=!can||lock||G.tip>3?'':'그림을 누르면 숨은 C와 H가 보여요';cap.hidden=!cap.textContent")
R("h('em',{title:'지우기','aria-label':`${i+1}번 보기 지우기`},g&&i===q.answer?'✓':g&&i===g.pick?'✕':String(i+1)),pics?h('span.fop',null,im,o.text?x:''):x);","pics?h('span.fop',null,im,o.text?x:''):x,g?i===q.answer?h('i.mk',{html:ICO('m5 12 5 5 9-10')}):i===g.pick?h('i.mk',{html:ICO('M6 6l12 12M18 6 6 18')}):null:h('i.xb',{role:'button','aria-label':`${i+1}번 보기 지우기`,title:'아닌 것 지우기',html:ICO('M7 7l10 10M17 7 7 17')}));")
R("if(!g)b.firstChild.onclick=e=>{e.stopPropagation();q.out[i]=!q.out[i];b.classList.toggle('cut0',!!q.out[i])};return b","if(!g){const xb=b.lastChild;xb.onclick=e=>{e.stopPropagation();q.out[i]=!q.out[i];b.classList.toggle('cut0',!!q.out[i]);xb.setAttribute('aria-pressed',String(!!q.out[i]))};for(const n of['pointerdown','pointerup'])xb.addEventListener(n,e=>e.stopPropagation())}return b")
R("on:()=>grade(i),hold:","on:()=>{if(q.out[i]&&!g){q.out[i]=false;b.classList.remove('cut0');return}grade(i)},hold:")
R("'모르겠어요, 같이 풀어 주세요'","s.kind==='place'?'모르겠어요':'모르겠어요, 풀이 보기'")
R("const less=s.mode==='lesson'&&!inPre(),look=","const look=")
R("g.ok?less?`정답이에요. 연속 ${s.streak}개`:'정답이에요':","g.ok?s.mv>0?`정답이에요. ${STEPS[s.lv][0]} 단계로 올라가요`:'정답이에요':")
R("+(less?' 연속은 다시 0부터예요':look||q.g==='w'?'':' 내일 다시 나와요')","")
R("btn(less&&!g.ok?'비슷한 문제':s.queue.length&&s.i===s.queue.length-1?(inPre()?'오늘 수업으로':'결과 보기'):'다음 문제',step)","btn((s.kind==='up'?s.i===UT-1:s.i===s.queue.length-1&&!(s.mode==='les'&&!g.ok&&!s.slot?.re))?(s.mode==='les'?'수업 끝내기':'결과 보기'):'다음 문제',step)")
# 물음 보기는 낱말 길이에 맞춰 한 줄이나 세 줄로
R("h('div.opts.o3',null,a.o.map(","h('div.opts'+(a.o.every(x=>x.length<8)?'.o3':'.o1'),null,a.o.map(")
R("a.msg='맞아요. 다음으로 가요.'","a.msg='맞아요.'");R("a.msg='아니에요. 위 설명과 그림을 다시 보고 골라 보세요.'","a.msg='아니에요. 위를 다시 보고 골라 보세요.'")
# 아래 도구줄
i=s.index("  if(s.stage==='concept'){const t=cT(s),c=C[t][s.card],ck=");j=s.index("// 연습장: 문제 위에",i)
s=s[:i]+"""  const more=()=>{const shut=drawer('더 보기',h('div.list',null,[[q&&!q.kq&&canSay()&&'영어로 듣기',()=>say(q.question)],['질문하기',()=>{s.ask=1;askBar();$('#say')?.focus()}],[q&&s.mode!=='exam'&&'문제가 이상해요, 빼 주세요',report]].filter(x=>x[0]).map(([a,f])=>h('button.item.one',{on:()=>{shut();setTimeout(f,calm.matches?0:240)}},h('b',null,a)))))};
  if(s.stage==='concept'){const t=cT(s),c=C[t][s.card],ck=t+'-'+s.card,k=Math.min(s.step||0,steps(c)-1),x=c.st?.[k]||c.s?.[k],why=s.mode==='les'&&s.cT==null&&s.pages[s.pg]?.y,st=G.stars.includes(ck);
    return[canSay()&&it('ear','듣기',()=>say((why?LES[s.ct][s.li].y:x?x.p:c.p).replaceAll('*',''),'ko')),it('star','별표',()=>{const i=G.stars.indexOf(ck);if(i>=0)G.stars.splice(i,1);else G.stars.unshift(ck);save();askBar()},{hot:st}),it('memo','메모',()=>memo(ck,c.h),{hot:!!G.memos[ck]}),it('ref','자료',()=>refSheet(t)),askB,!OWN&&it('steps','더 깊이',()=>open('deep'))].filter(Boolean)}
  if(s.mode==='exam'||s.stage==='essay')return[it('pad','연습장',openInk),it('ref','자료',()=>refSheet(s.qt??s.topic))].slice(0,s.mode==='exam'?1:2);if(!q)return[askB];
  const hintOff=g||(!q.hint&&!q.options)||(q.hinted||0)>1;
  return[q.card!=null&&it('concept','개념',()=>toCard(q.card)),it('ref','자료',()=>refSheet(s.qt)),it('pad','연습장',openInk,{hot:!!(s.ink?.id===idOf(q)&&s.ink.n)}),it('hint','힌트',()=>{q.hinted=(+q.hinted||0)+1;if(!q.hint)q.hinted=2;if(q.hinted===2&&q.options)q.cut=q.options.findIndex((o,i)=>!o.ok&&!q.out?.[i]);render()},{off:hintOff}),it('more','더 보기',more)].filter(Boolean)}
"""+s[j:]
R("const DI={concept:","const DI={ref:'M4 5h16v14H4zM4 10h16M10 5v14',more:'M6 12h.01M12 12h.01M18 12h.01',concept:")
R("G.auto?-24:24","G.auto?-24:24",0) if 0 else None
open(p,'w').write(s)
