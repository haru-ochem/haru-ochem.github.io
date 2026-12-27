// 수업 화면
const chev=()=>h('span',{html:'<svg width="8" height="16" viewBox="0 0 8 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 2 1 8l6 6"/></svg>'});
function Lesson(){const s=S,st=s.stage;if(st==='ob')return[s.pg?bar(h('button.back',{on:leave,'aria-label':'뒤로'},chev(),h('span')),''):h('div.bar.none'),Onb()];
  const nq=s.queue.length,num=t=>h('span.small.ct',null,t);let f=null,r=null;
  if(s.mode==='les'&&['concept','quiz'].includes(st)){const P=s.pages.length,Q=nq||(s.ct<0?0:4),rd=st==='concept'&&s.cT==null;f=rd?(s.pg+1)/(P+Q+.01):s.ask0?(s.i+(s.graded?1:0))/Q:(P+s.i+(s.graded?1:0))/(P+Q);r=s.cT!=null?h('button.link.ct',{on:()=>backToQ()},'문제로'):num(rd?`${s.pg+1} / ${P}`:nq?`확인 ${s.i+1} / ${nq}`:'')}
  else if(st==='concept'){const n=steps(C[cT(s)][s.card]);f=(Math.min(s.step||0,n-1)+1)/n;r=s.cT!=null?h('button.link.ct',{on:()=>backToQ()},'문제로'):num(`${Math.min(s.step||0,n-1)+1} / ${n}`)}
  else if(st==='quiz'&&s.kind==='place'){f=placeBar(s);r=num(s.ph===3?'빈틈 찾기':'시작할 곳 찾기')}
  else if(st==='quiz'&&s.kind==='up'){f=(s.i+(s.graded?1:0))/UT;r=h('span.small.ct.upc',null,STEPS[s.lv][0],stair(6,s.lv))}
  else if(st==='quiz'&&nq){const nq=s.vp?.n||s.queue.length;f=s.kd==='bz'?Math.max(0,(s.end-Date.now())/6e4):(s.i+(s.graded?1:0))/nq;r=h('span.small.ct',null,s.end&&h('b',{id:'clock'},mmss(Math.max(0,Math.ceil((s.end-Date.now())/1000)))),s.kd==='bz'?`${s.log.filter(x=>x.ok).length}개`:`${s.kind==='var'?'변형 ':''}${s.i+1} / ${nq}`)}
  if(st==='words'&&!s.done){f=(s.w+(s.ph?.5:0))/s.P.length;r=num(`${Math.min(s.w+1,s.P.length)} / ${s.P.length}`)}
  if(st==='tq'&&!s.end){f=(s.i+(s.L[s.i]?.p!=null?1:0))/s.L.length;r=num(`${s.i+1} / ${s.L.length}`)}
  const title=st==='talk'?'더 깊이':s.sure?'한 번 더 누르면 점검을 그만둬요':s.title,body=bodyOf();
  return[f!=null&&!s.sure?h('div.bar.pbar',null,s.cT==null&&s.kind!=='var'&&s.mode!=='peek'?h('button.back.bk',{on:leave,'aria-label':'나가기, '+title,html:ICO(XI)}):h('button.back.bk',{on:leave,'aria-label':'뒤로, '+title},chev()),h('div.meter',{role:'progressbar','aria-valuenow':String(Math.round(f*100))},h('i',{css:`width:${(f*100).toFixed(1)}%`})),r):bar(h('button.back',{on:leave,'aria-label':'뒤로, '+title},chev(),h('span.cut',{rich:title})),st==='look'?h('span.small',null,`${s.look+1} / ${s.log.length}`):null),body]}
const bodyOf=()=>({concept:Concept,quiz:Quiz,talk:Talk,result:Result,essay:Essay,recap:Recap,look:Look,ready:Ready,game:Game,words:Words,puz:Puzzle,say:Say,tq:TabQ,ldone:LDone,placed:Placed,ob:Onb}[S.stage]());
const ICO=d=>`<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
// 아래에서 올라오는 창 하나로 메모를 씀
function drawer(title,...kids){const app=$('#app');if(S?.sheet){S.sheet=false;S.talk=[];askBar()}$('.sheet')?.remove();let close;const shut=()=>{document.activeElement?.blur?.();close()},sh=h('section.sheet.ex',{'aria-label':title},h('div.grab',null,h('p.mine.cut',null,title),h('button.ico',{'aria-label':'닫기',on:shut,html:ICO('M6 6l12 12M18 6 6 18')})),h('div.ans',null,kids)),b=app.querySelector('.ask,.foot');b?b.before(sh):app.append(sh);close=sheetFeel(sh,()=>{sh.remove();fit()});return shut}
function memo(key,title){const ta=h('textarea',{id:'memo',rows:3,maxLength:400,placeholder:'내 말로 한 줄. 예: 첫 줄은 언제나 σ','aria-label':title+' 메모',value:G.memos[key]||''});const shut=drawer('메모: '+title,ta,h('div.nav',null,btn('저장',()=>{const v=ta.value.trim();if(v)G.memos[key]=v;else delete G.memos[key];save();shut();if(!S||S.stage==='concept')setTimeout(render,calm.matches?0:360)})));ta.focus()}
// 쪽이 하나뿐이고 정리에 새 그림이나 표가 없으면 정리 쪽을 따로 두지 않음
const hasSum=c=>!!c.p&&!!(!c.st||c.st.length>1||c.m||c.r||c.t||c.st[0].t&&(c.st[0].ask||c.st[0].X||c.st[0].f));
const steps=c=>c.st?c.st.length+(hasSum(c)?1:0):c.s?.length||1;
// 개념의 순서. 새로 쓴 강의는 뒤에 붙였지만 읽는 차례는 ORD를 따름
const seqOf=t=>ORD[t]||C[t].map((_,i)=>i),cT=s=>s.cT??s.topic,pagesOf=t=>seqOf(t).reduce((a,i)=>a+steps(C[t][i]),0),pageNo=(t,c,k)=>{const Q=seqOf(t),i=Q.indexOf(c);return Q.slice(0,i).reduce((a,j)=>a+steps(C[t][j]),0)+k+1};
// 앞뒤로 한 쪽. 상태만 바꾸고, 더 갈 곳이 없으면 false
function shift(d){const s=S;if(s.stage==='concept'){if(s.mode==='les'&&s.cT==null){const n=s.pg+d;if(n<0||n>=s.pages.length)return false;s.pg=n;setPg();return true}const n=steps(C[cT(s)][s.card]),k=Math.min(s.step||0,n-1)+d;if(k<0||k>=n)return false;s.step=k;return true}
  if(s.stage==='look'){if(s.look+d<0||s.look+d>=s.log.length)return false;setLook2(s.look+d);return true}return false}
// 넘긴 뒤에 할 일: 배운 곳 기억하기
function turned(d){const s=S;if(s.stage==='concept'&&s.mode==='les'&&s.cT==null&&!lesDone(s.ct,s.li))G.cur={k:lesKey(s.ct,s.li),p:pgOf(s)};if(d>0&&s.t1)pace('s',Date.now()-s.t1);savePos()}
function turn(d){const k=shift(d);if(!k)return false;dir=d;turned(d);render();return true}
const stair=(n,k)=>h('span.stair',{role:'img','aria-label':`${n}계단 중 ${k+1}번째`},Array.from({length:n},(_,i)=>h('i'+(i<=k?'.d':''),{css:`height:${8+Math.round(16*i/Math.max(1,n-1))}px`})));
const figs=(L,big,fn)=>L.length===1&&tapFig(L[0][0])||h('div.fig.row2',null,L.map(([m,t])=>h('figure',null,h('div.mol',{draw:[m,big,fn]}),t&&h('figcaption',{rich:t}))));
// 첫 문장은 크게, 나머지는 한 줄에 한 문장씩. 결론 문장은 띠로 보여 줌
const lines=t=>String(t).split(/(?<=[가-힣)][.?!])\s+/).filter(Boolean);
function lay(t,c='',put=boldC){const L=lines(t),e=h('div.read.lay'+c);L.forEach((x,i)=>{const p=h('p'+(i===0&&L.length>1?'.lead':/^(그래서|따라서|그러니)/.test(x)?'.so':''));put(p,x);e.append(p)});return e}
function reader(text,noLead){const p=lay(text,noLead?'.nl':'');
  for(const b of p.querySelectorAll('b')){const k=b.textContent,ko=(b.nextSibling?.textContent?.match(/^\(([^)]+)\)/)||[])[1];if(!/[A-Za-z]/.test(k))continue;b.tabIndex=0;b.setAttribute('role','button');const f=()=>{say(k);const m=GLOSS.find(g=>wk(g.en)===wk(k)),w=ko||m?.ko||WORD[stem(k)]||'';if(w)addWord(k,m?.ko||w);unlock(k);const d=WD[wk(k)];popMol(b,k,d?.f&&!/^[@!]/.test(d.f)&&!d.f.includes('!')?d.f.replace(/^[~+]/,''):nameOf(k),[w,d?.d||PLAIN[wk(k)]].filter(Boolean).join('. '))};b.onclick=f;b.onkeydown=e=>{if(e.key==='Enter')f()}}
  return[p]}
const rowsOf=r=>h('dl',null,r.map(([a,b])=>h('div',null,h('dt',{rich:a}),h('dd',{rich:b}))));
const prevB=()=>h('button.alt.pv0',{'aria-label':'이전 쪽',on:()=>turn(-1)},chev());
// 읽기 전에 묻고, 다 읽은 뒤 스스로 답해 봄. 질문과 답은 les.js의 w
const keyQ=(s,L)=>s.pg===0&&L?.w&&h('div.kq',null,h('span',null,'읽으며 답을 찾아보세요'),h('p',{rich:L.w[0]}));
function KeyPage(){const s=S,L=LES[s.ct][s.li],on=!!s.kw;return h('section.pad.grow.card.kwp',null,h('div.kwq',null,h('span.small',null,on?'이렇게 말할 수 있으면 돼요':'보지 않고 머릿속으로 답해 보세요'),h('h1.h.big',{rich:L.w[0]}),h('div.kwa'+(on?'.on':''),{role:'status'},on&&h('p.read',{richc:L.w[1]}))),h('div.nav',null,on?btn('처음부터 다시 보기',()=>{forgot(s.ct,L.c);s.kw=0;s.pg=0;s.qa={};s.rv={};s.xp={};dir=-1;setPg();render()},'alt'):prevB(),on?btn('확인 문제 풀기',()=>toChecks()):btn('답 보기',()=>{s.kw=1;SOUND.play('click',0);render()})))}
// 스스로 아직 모르겠다고 한 개념은 내일 복습에 나오게 함
const forgot=(t,c)=>{G.mm[t+'-'+c]=[1,D0(1),dn(),1,dn()]};
// 핵심 질문 떠올리기: 배운 수업의 질문을 잊기 쉬운 것부터 다섯. 답을 본 뒤 스스로 고름
const sayAll=()=>{const n=dn();return T.flatMap((_,t)=>LES[t].map((L,i)=>L.w&&lesDone(t,i)?[t,i,(m=>m?recall(m,n):1)(memOf(t,L.c))+(G.ks[lesKey(t,i)]===n?2:0)]:null)).filter(Boolean)};
const PSay=()=>{const n=sayAll().length;return h('section.pad.grow.card',null,h('div.head.mid1',null,h('h1.h.big',null,'보지 않고 말해 보세요'),h('p.read',null,'수업마다 있던 핵심 질문을 다시 물어요. 머릿속으로 답한 뒤 답을 열어 견줘요.')),h('p',null,n?`지금 답할 수 있는 질문 ${n}개`:'수업을 하나 끝내면 첫 질문이 열려요.'),h('div.nav',null,btn('5개 말해 보기',sayGo,'go',{disabled:!n})))};
function sayGo(){dir=1;const A=shuffle(sayAll()).sort((a,b)=>a[2]-b[2]),per={},L=[];for(const x of A){if(L.length===5)break;if((per[x[0]]=(per[x[0]]||0)+1)>2)continue;L.push(x)}if(!L.length)return;S=fresh('review',{title:'핵심 질문',stage:'say',L:shuffle(L),n:0,on:0,res:[]});render()}
function Say(){const s=S,x=s.L[s.n],end=!x;if(end){const bad=s.L.filter((_,k)=>!s.res[k]);return h('section.pad.grow',null,h('h1.h.big',null,bad.length?`${s.L.length}개 중 ${s.L.length-bad.length}개를 말했어요`:'모두 말했어요'),bad.length>0&&[h('p',null,'이 수업은 내일 복습에 다시 나와요. 지금 다시 봐도 좋아요.'),h('div.list',null,bad.map(([t,i])=>h('button.item',{on:()=>lesson(t,i)},h('span',null,h('b.cut',{rich:lesName(t,i)})),h('span.small.nw',null,`${t+1}단원`))))],h('div.nav',null,btn('끝내기',leave)))}
  const[t,i]=x,L=LES[t][i],go=ok=>{s.res.push(ok);G.ks[lesKey(t,i)]=dn();if(ok)memUp(t,L.c,2);else forgot(t,L.c);mark().q=(mark().q||0)+1;save();SOUND.play(ok?'right':'click',0);s.n++;s.on=0;dir=1;render()};
  return h('section.pad.grow.card.kwp',null,h('div.kwq',null,h('span.small',null,`${s.n+1} / ${s.L.length}, `,h('span',{rich:`${t+1}단원 ${T[t][0]}`})),h('h1.h.big',{rich:L.w[0]}),h('div.kwa'+(s.on?'.on':''),{role:'status'},s.on?h('p.read',{richc:L.w[1]}):null)),h('div.nav',null,s.on?[btn('아직 헷갈려요',()=>go(false),'alt'),btn('말할 수 있어요',()=>go(true))]:btn('답 보기',()=>{s.on=1;SOUND.play('click',0);render()})))}
// 예시 하나 더: 문제은행에서 같은 개념의 문제를 풀이가 있는 예시로 보여 줌. 여기서 본 것은 뒤의 확인 문제에 다시 내지 않음
const asEx=o=>{const T=x=>x[0]==='§'?['',x.slice(1)]:[x,''];return{q:o.q,ko:o.ko,m:o.t==='choice'?o.m:'',e:o.e,i:o.id,...(o.t==='choice'?{a:T(o.o[o.a][0])[0]||o.o[o.a][1]||'위의 초록 그림',o:o.o.map(([x,,why],i)=>{const[a,b]=T(x);return[a,o.os?.[i]||b,+(i===o.a),why]})}:{a:o.a+(o.u?' '+o.u:'')})}};
const exLeft=(s,c,E)=>{const seen=new Set([E.i,...Object.values(s.xE||{}).flat().map(e=>e.i)]);return(s.xL?.[c]||[]).filter(o=>!seen.has(o.id))};
function moreEx(s,t,c,E){if(!(s.xL??={})[c]){s.xL[c]=[];getQb(t).then(Q=>{s.xL[c]=Q.filter(o=>o.c===c&&(o.t==='choice'||o.t==='number')&&o.e?.length>1&&!(o.t==='choice'&&o.o[o.a][0][0]==='§')&&!G.banned.includes(o.q.slice(0,60)+'|'+(o.t==='choice'&&o.m||o.id))&&okN(o)&&!(o.U>s.li&&!lesDone(t,o.U))).sort((a,b)=>a.s-b.s);if(S===s&&s.stage==='concept'&&s.card===c&&s.rv?.[s.pg]>0)render()}).catch(()=>{})}return exLeft(s,c,E).length>0}
function nextEx1(s,t,c,E){const L=exLeft(s,c,E),n=(s.xE?.[s.pg]?.length||0),lv=Math.min(5,2+n),ok=L.filter(o=>o.s<=lv),P=ok.length?ok:L.slice(0,3),used=new Set((s.xE?.[s.pg]||[]).concat(E).map(e=>tpl(e.q))),Z=P.filter(o=>!used.has(tpl(o.q)));const o=pick(Z.length?Z:P);if(!o)return;((s.xE??={})[s.pg]??=[]).push(asEx(o));s.rv[s.pg]=0;delete s.xp?.[s.pg];dir=1;SOUND.play('click',0);render()}
// 수업의 한 쪽. 개념, 까닭, 준비 과정 가운데 하나
function LesPage(){const s=S,p=s.pages[s.pg],last=s.pg===s.pages.length-1,done=()=>toChecks();s.t1=Date.now();
  if(p.b!=null)return Basic(last?done:null);
  if(p.w)return KeyPage();
  const KQ=keyQ(s,LES[s.ct][s.li]);
  if(p.g){const t=s.ct,L=LES[t][s.li],open=p.g.some(z=>{const x=z.c!=null&&(C[t][z.c].st||C[t][z.c].s)?.[z.k];return x?.ask&&!(s.qa??={})[z.c+'.'+z.k]?.ok});
    return h('section.pad.grow.card.duo2',null,KQ,p.g.map(z=>h('div.part2',null,z.y?[h('h1.h.pt',null,'왜 그럴까'),reader(L.y,1),innerHeight>=700&&(A=>A.length>0&&figs(A.map(([a,b])=>[b,a]),88))(molsIn(L.y,3))]:cardBody(t,z.c,z.k))),h('div.nav',null,s.pg>0&&prevB(),btn(last?'확인 문제 풀기':'다음',()=>last?done():turn(1),open?'alt':'go')))}
  if(p.y)return WhyPage(last?done:null);
  const t=s.ct,c=C[t][s.card],x=(c.st||c.s)?.[s.step],E=x?.E&&(s.xE?.[s.pg]?.at(-1)||x.E),rv=(s.rv??={})[s.pg]??0,n=E?E.e.length+1:0,qa=x?.ask?(s.qa??={})[s.card+'.'+s.step]??={}:null,wait=x?.ask&&!qa.ok&&p.q0!==1;
  return h('section.pad.grow.card'+(E?'.exs':''),null,KQ,E?exam1(E,rv,E.o&&{at:(s.xp??={})[s.pg],on:i=>{s.xp[s.pg]=i;s.rv[s.pg]=99;buzz(!!E.o[i][2]);SOUND.play(E.o[i][2]?'right':'wrong');render()}}):p.q0===2?askUI(x.ask,qa):cardBody(t,s.card,s.step,p.q0),h('div.nav',null,s.pg>0&&prevB(),E&&rv<n?btn(rv?'다음 줄 보기':E.o?'모르겠어요, 풀이 보기':'풀이 보기',()=>{s.rv[s.pg]=rv+1;const top=$('.mid').scrollTop;render();$('.mid').scrollTop=top},rv||!E.o?'go':'alt'):E&&moreEx(s,t,s.card,x.E)&&btn('예시 하나 더',()=>nextEx1(s,t,s.card,x.E),'alt'),btn(last?'확인 문제 풀기':'다음',()=>last?done():turn(1),wait?'alt':'go')))}
function WhyPage(end){const s=S,L=LES[s.ct][s.li];return h('section.pad.grow.card.why',null,h('h1.h.pt',null,'왜 그럴까'),L.m&&stage3(L.m,{les:1}),reader(L.y,1),!L.m&&innerHeight>=700&&(A=>A.length>0&&figs(A.map(([a,b])=>[b,a]),A.length>1?88:112))(molsIn(L.y,3)),h('div.nav',null,s.pg>0&&prevB(),btn(end?'확인 문제 풀기':'다음',()=>end?end():turn(1))))}
// 개념 카드 한 쪽의 내용
const FILL=/^(배운 것을 바로 확인해요\.?|방금 본 [^.]*떠올려 보세요\.?)$/;
function cardBody(t,ci,k,q0){const s=S,c=C[t][ci],n=steps(c),x0=c.s?c.s[k]:c.st&&k<c.st.length?c.st[k]:null,x=q0===3?{...x0,t:null,F:null}:q0===4?{h:x0.h,p:'',t:x0.t,F:x0.F}:x0,tall=innerHeight>=740&&!s.pages?.[s.pg]?.g,sum=hasSum(c)&&k===n-1,qa=x?.ask?(s.qa??={})[ci+'.'+k]??={}:null,txt=x?x.p:c.p,noFig=!x?.E&&!x?.A&&!x?.f&&!x?.t&&!x?.X&&!x?.N&&!x?.F&&!x?.ask&&!x?.r,strip=x&&noFig&&innerHeight>=640?molsIn(txt,3):[];
  return[sum&&h('div.head',null,h('h1.h',{rich:c.h})),x?.h&&!/^바로 확인/.test(x.h)&&h('h1.h.pt',{rich:x.h}),x?.E?exam1(x.E):!(q0===4||x?.ask&&FILL.test(txt.trim()))&&reader(txt,!!x?.h),
    x?.A&&h('div.fig',null,mech(x)),x?.N&&tiles(x.N),x?.f&&figs(x.f,x.f.length>2?80:tall?(x.f.length>1?128:190):108),x?.X&&rxn(x.X,tall),x?.F&&flowOf(x.F),x?.t&&table(x.t),
    x?.r&&rowsOf(x.r),x?.ask&&!q0&&askUI(x.ask,qa),strip.length>0&&figs(strip.map(([a,b])=>[b,a]),strip.length>1?88:112),
    c.st&&c.p&&!hasSum(c)&&k===n-1&&h('p.so.one',{richc:c.p}),sum&&c.m&&figs(c.m,tall?(c.m.length>1?112:128):88),sum&&c.r&&rowsOf(c.r),sum&&c.t&&table(c.t)].flat().filter(Boolean)}
// 펼쳐 보기: 문제에서 개념으로 갔을 때, 사전이나 별표에서 열었을 때
function Concept(){const s=S;if(s.mode==='les'&&s.cT==null)return LesPage();const t=cT(s),c=C[t][s.card],n=steps(c),k=Math.min(s.step||0,n-1),back=s.cT!=null,end=()=>back?backToQ():leave();s.t1=Date.now();
  return h('section.pad.grow.card',null,cardBody(t,s.card,k),h('div.nav',null,k>0&&prevB(),btn(k<n-1?'다음':back?'문제로 돌아가기':'닫기',()=>k<n-1?turn(1):end())))}
// 예제: 문제를 먼저 읽고, 풀이를 한 줄씩 열어 봄
const exam1=(E,rv=99,P)=>{const q=h('p.exq.qt',{lang:'en'}),n=E.e.length;flipQ(q,E.q,E.ko);return[q,E.m&&h('div.fig',null,h('div.mol',{mol:[E.m,72]})),P&&!rv&&h('div.opts'+(E.o.some(x=>x[1])?'.fo':E.o.every(x=>x[0].length<8)?'.o3.exo':'.o1'),null,E.o.map((x,i)=>h('button',{'aria-label':x[1]?`${i+1}번 구조`:null,on:()=>P.on(i)},x[1]?h('div.fop',{draw:[x[1],64]}):h('span',{rich:x[0]})))),P&&P.at!=null&&h('p.expk.'+(E.o[P.at][2]?'g':'b'),{role:'status'},h('b',null,E.o[P.at][2]?'맞았어요. ':'아쉬워요. '),E.o[P.at][2]?'':h('span',{richc:E.o[P.at][3]||''})),!(P&&!rv)&&h('ol.flow.fx',null,E.e.map((x,i)=>h('li'+(i<rv?'':'.hid'),{richc:x,'aria-hidden':i<rv?null:'true'}))),!(P&&!rv)&&h('div.exa'+(rv>n?'':'.hid'),{'aria-hidden':rv>n?null:'true'},h('b',null,'답'),h('p',{richc:E.a})),E.k&&innerHeight>=740&&rv>n&&h('p.small',{richc:E.k})]};
// 문제에서 개념으로 갔다가 보던 문제로 돌아옴
function backToQ(){const s=S;dir=1;s.stage=s.back&&s.back!=='concept'?s.back:'quiz';s.back=null;s.cT=null;s.q?render():load()}
// 표, 반응식, 차례 그림
const table=T=>h('div.tb',null,h('table.c'+T[0].length,null,h('tr',null,T[0].map(x=>h('th',{richc:x}))),T.slice(1).map(r=>h('tr',null,r.map(x=>{const m=x.match(/^\[(.+)\]$/);return m?h('td',null,h('div.mol',{draw:[m[1],44]})):h('td',{richc:x})})))));
const rxn=(X,tall)=>{const box=h('div.fig',null,X.map(([a,over,b,under])=>{const side=x=>h('span.rxs',null,x.split(/\+(?![^[]*\])/).map((m,i)=>[i?h('i',null,'+'):'',h('div.mol',{draw:[m,tall?84:64]})]).flat());return h('div.rx',null,side(a),h('span.ra',null,h('b',{richc:over.replace(/ (?=[2-9]\) )/g,'\n')}),h('i'+(over==='공명'?'.both':''),null,over==='공명'&&h('em')),under&&h('small',{rich:under})),side(b))}));later.push(()=>rxFit(box));return box};
// 반응식이 폭을 넘으면 그림을 조금 줄이고, 그래도 넘치면 화살표를 아래로 향하게 세움. 화살표가 줄 끝에 혼자 남지 않게
function rxFit(box){for(const e of box.querySelectorAll('.rx')){e.classList.remove('v');e.style.removeProperty('--rz');if(!e.clientWidth)continue;const z=v=>e.style.setProperty('--rz',v),over=()=>e.scrollWidth>e.clientWidth+1||[...e.querySelectorAll('.ra>b,.ra>small')].some(c=>{const g=document.createRange();g.selectNodeContents(c);const r=g.getBoundingClientRect(),q=c.parentNode.getBoundingClientRect();return r.width>q.width+1})||[...e.children].some(c=>{const r=c.getBoundingClientRect(),q=e.getBoundingClientRect();return r.right>q.right+1||r.left<q.left-1});let ok=false;for(const v of[1.1,1,.92,.84,.76]){z(v);if(!over()){ok=true;break}}if(!ok){e.classList.add('v');for(const v of[1,.9,.8,.7,.6]){z(v);if(!over())break}}}}
const flowOf=F=>h('ol.flow',null,F.map(x=>h('li',{richc:x})));
