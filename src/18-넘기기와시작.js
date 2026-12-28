// ───────── 좌우로 밀어 넘기기: 손가락을 1:1로 따라오고, 놓은 속도로 넘어가거나 돌아옴 ─────────
let still=0;
const PAGED=()=>S&&(['concept','look'].includes(S.stage)||S.stage==='quiz'&&S.mode!=='exam'&&S.kind!=='place'&&S.q&&S.q.card!=null);
// 옆 쪽을 미리 만들어 봄. 상태는 그대로 되돌려 놓음
function ghost(d){const s=S,keep={...s},l0=later,d0=dir;later=[];let el=null;
  if(s.stage==='quiz'){if(d<0){s.back='quiz';s.cT=s.qt;s.card=C[s.qt][s.q.card]?s.q.card:0;s.step=0;s.stage='concept';el=Concept()}}
  else if(s.stage==='concept'&&s.cT!=null&&d>0&&(s.step||0)>=steps(C[s.cT][s.card])-1){s.stage=s.back||'quiz';el=bodyOf()}
  else if(shift(d))el=bodyOf();
  const run=later;later=l0;dir=d0;for(const k in s)if(!(k in keep))delete s[k];Object.assign(s,keep);return el?{el,run:()=>run.forEach(f=>f())}:null}
function commit(d){const s=S;still=1;if(s.stage==='quiz')return toCard(s.q.card??0);if(s.stage==='concept'&&s.cT!=null&&d>0&&(s.step||0)>=steps(C[s.cT][s.card])-1)return backToQ();if(shift(d)){turned(d);dir=0;render()}else still=0}
function pager(mid){let d=null,g=null,gd=0,go=0;const m={x:0,v:0,raf:0},sec=mid.querySelector('.grow'),W=()=>mid.clientWidth||1;if(!sec)return;
  const put=x=>{m.x=x;sec.style.transform=x?`translateX(${x.toFixed(1)}px)`:'';if(g)g.el.style.transform=`translateX(${(x+gd*W()).toFixed(1)}px)`},drop=()=>{g?.el.remove();g=null;gd=0},
    want=k=>{if(gd===k)return;drop();gd=k;g=ghost(k);if(g){g.el.classList.add('peek');g.el.style.top=mid.scrollTop+'px';g.el.style.minHeight=mid.clientHeight+'px';mid.append(g.el);g.run()}},
    back=()=>{go=0;if(calm.matches){put(0);return drop()}springTo(m,0,{},put,()=>{drop();sec.style.transform=''})},
    away=k=>{go=k;const end=()=>{const f=go;go=0;if(f)commit(f)};if(calm.matches)return end();let done=0;springTo(m,-k*W(),{r:.3},x=>{put(x);if(!done&&Math.abs(-k*W()-x)<2&&go){done=1;cancelAnimationFrame(m.raf);end()}},()=>{if(!done)end()})};
  mid.addEventListener('pointerdown',e=>{if(d||e.button>0||e.target.closest('input,textarea,.pad2,.trm,.m3,.pzn,.padx,.tb'))return;const run=m.raf;cancelAnimationFrame(m.raf);m.raf=0;const held=go;go=0;m.v=0;d={id:e.pointerId,x:e.clientX,y:e.clientY,x0:m.x,on:!!(run&&Math.abs(m.x)>2),t:tracker(),held};d.t.add(e.clientX,e.timeStamp);if(d.on)try{mid.setPointerCapture(e.pointerId)}catch{}});
  mid.addEventListener('pointermove',e=>{if(!d||e.pointerId!==d.id)return;const dx=e.clientX-d.x,dy=e.clientY-d.y;d.t.add(e.clientX,e.timeStamp);if(!d.on){if(Math.hypot(dx,dy)<FEEL.slop)return;if(Math.abs(dx)<Math.abs(dy)*1.2){d=null;return}d.on=true;d.x+=Math.sign(dx)*FEEL.slop;try{mid.setPointerCapture(e.pointerId)}catch{}document.querySelectorAll('.press,.pr').forEach(x=>x.classList.remove('press','pr'));closePop()}
    const x=d.x0+e.clientX-d.x;if(Math.abs(x)>1)want(x<0?1:-1);put(g?x:Math.sign(x)*rubber(Math.abs(x),W()));e.preventDefault()});
  const up=(e,cut)=>{if(!d||e.pointerId!==d.id)return;const k=d;d=null;if(!k.on)return;mid.dataset.sw='1';setTimeout(()=>{delete mid.dataset.sw},60);m.v=cut?0:k.t.speed(e.timeStamp);const f=m.x+project(m.v,.995);if(!cut&&g&&Math.sign(f)===-gd&&Math.abs(f)>W()*.4)away(gd);else back()};
  mid.addEventListener('pointerup',e=>up(e));mid.addEventListener('pointercancel',e=>up(e,1));
  mid.addEventListener('click',e=>{if(mid.dataset.sw){e.stopPropagation();e.preventDefault()}},true)}
// ───────── 그리기와 한 화면 맞춤 ─────────
// 용수철 움직임. 살짝 넘쳤다 돌아오는 값을 계산해서 씀
const calm={get matches(){return calmQ.matches||!!G.calm}};
document.documentElement.style.setProperty('--spring',SPRING);
function mo(el,k,ms=240,delay=0,easing=SPRING){if(!el||!el.animate)return null;if(calm.matches){if(k.length&&(k[0].opacity===0||k.at(-1).opacity===0))el.animate([{opacity:k[0].opacity??1},{opacity:k.at(-1).opacity??1}],120);return null}return el.animate(k,{duration:easing===SPRING?360:Math.min(ms,280),delay,easing,fill:'backwards'})}
// 글자 선택과 끌기를 막음. 입력칸과 그리기 판, 입체 모형은 그대로 씀
for(const n of['dragstart','selectstart','contextmenu'])document.addEventListener(n,e=>{if(!/INPUT|TEXTAREA/.test(e.target.tagName))e.preventDefault()});
let lastTab=0;
const seat=()=>S?.q&&S.stage==='quiz'?{q:S.q,y:$('.quiz .opts')?.getBoundingClientRect().top,t:$('.quiz .qt')?.getBoundingClientRect().top}:null;let sat=null;
// 한 화면이 잘못되어도 앱 전체가 멈추지 않게, 돌아갈 단추를 보여 줌. 기록은 그대로
function oops(){const app=$('#app');app.replaceChildren(bar(h('h2',null,'유기화학')),Object.assign(h('p.note',{role:'status'}),{id:'note'}),h('main.mid',null,h('section.pad.grow.card',null,h('div.head',null,h('h1.h',null,'이 화면을 열지 못했어요'),h('p.read',null,'기록은 그대로 있어요. 첫 화면으로 돌아가거나 앱을 다시 열어 주세요.')),h('div.nav',null,btn('다시 열기',()=>location.reload(),'alt'),btn('첫 화면으로',()=>{S=null;V={tab:'home'};G.cur=null;render()})))));notice()}
// 앱을 켜면 준비되는 동안 지난번 오늘 화면을 그대로 보여 줌(index.html의 snap). 준비되면 진짜로 바꿈
let snapT;const snapSave=()=>{clearTimeout(snapT);if(!OWN||DEV)return;if(S?.stage==='ob')return localStorage.removeItem('ochem-snap');if(S||V.tab!=='home'||store==='wait')return;snapT=setTimeout(()=>{if(S||V.tab!=='home'||document.querySelector('.sheet,.pop,.mol.sk'))return;const a=$('#app').cloneNode(true);a.querySelectorAll('.upd,.err').forEach(e=>e.remove());try{localStorage.setItem('ochem-snap',JSON.stringify({v:window.VER,l:LOOKS[G.look||0],c:a.className,f:G.font||0,h:a.innerHTML}))}catch{localStorage.removeItem('ochem-snap')}},900)};
function render(){if(window.SNAP){window.SNAP=0;still=1;$('#app').inert=false}const was=sat;sat=null;closePop();try{render0();window.BOOTED?.()}catch(e){console.error(e);logErr(e.message,whereAm());oops()}fit();showInk();sat=seat();if(was&&sat&&was.q===sat.q&&S.graded&&!was.g)for(const[k,e]of[['y','.quiz .opts'],['t','.quiz .qt']])if(Math.abs(was[k]-sat[k])>2)mo($(e),[{transform:`translateY(${was[k]-sat[k]}px)`},{transform:'none'}],300);if(sat)sat.g=!!S.graded;snapSave()}
let TRAIL=[],last=null;const PG=p=>PICKT.includes(p)?'pick':TESTT.includes(p)?'test':p,vKey=v=>v.tab==='home'?'home':[v.tab,v.sub,v.tool==='star'?'list':v.tool==='mol'?'model':v.tool,PG(v.p),v.ch,v.k,v.m,v.tool==='pairs'?v.p:'',v.open,v.t,v.toc?'c':'',v.tab==='unit'?v.sg:'',v.vt].join('|');
// 화면이 바뀔 때마다 앞 화면을 쌓음. 앞 화면으로 돌아온 것이면 하나 뺌
function trail(d){if(S)return;const k=vKey(V);if(last&&last.k!==k){if(TRAIL.at(-1)?.k===k)TRAIL.pop();else if(d>=0&&!last.v.ob&&last.v.tab!=='dev')TRAIL.push(last);if(TRAIL.length>20)TRAIL.shift()}let v;try{v=structuredClone(V)}catch{v={...V}}delete v.qErr;delete v.wipe;last={k,v}}
function render0(){trail(dir);setLook();SOUND.set(G.snd!==false);const app=$('#app'),key=S?S.stage+S.mode+(S.stage==='concept'?`${S.mode==='les'&&S.cT==null?'L'+S.ct+'.'+S.li+'.'+S.pg:cT(S)+'.'+S.card+'.'+(S.step||0)}`:S.stage==='ob'?S.pg:S.stage==='ldone'?S.li:S.stage==='look'?S.look:S.stage==='game'||S.stage==='puz'?S.n:'')+(S.stage==='talk'?`${S.kind2}${S.lv??''}${S.busy?'w':''}`:'')+(S.q&&S.stage==='quiz'?idOf(S.q):''):V.tab+(V.t??'')+'.'+(V.sg??'')+(V.open??'')+(V.u??'')+(V.seg??'')+(V.pg??'')+(V.tool??'')+(V.sub??'')+(V.p??'')+(V.r??'')+(V.m??'')+(V.map??'')+(V.o2?'b':'')+(V.toc?'c':'')+(V.k??'')+(V.t2??'')+(V.vu??'')+'.'+(V.vt??''),same=render.key===key||!!still,d0=dir;still=0;render.key=key;dir=0;later=[];
  const kids=(S?Lesson():{home:Today,unit:()=>V.p?SUBP():Unit(),ex:Practice,ref:Ref,me:Me,dev:Dev}[V.tab]()).flat().filter(Boolean),mid=h('main.mid'+(G.font?'.f'+G.font:''));
  app.replaceChildren(kids[0],Object.assign(h('p.note',{role:'status'}),{id:'note'}),mid);mid.append(...kids.slice(1));
  if(S){if(['concept','quiz','essay'].includes(S.stage)&&!(S.mode==='les'&&S.ct<0&&S.cT==null)&&S.kind!=='place'){if(!same&&!S.busy){S.sheet=false;S.ask=0;S.talk=[];S.mcpState=null;S.tErr=null}app.append(h('div.ask'));askBar()}}
  else if(V.tab!=='dev'&&!DEV?.k)app.append(window.NEWV&&!V.ob?h('div.upd',{role:'status'},h('span',null,'새 버전이 나왔어요'),h('button',{on:()=>{save();location.reload()}},'업데이트')):window.UPD&&!V.ob?h('div.upd.ok',{role:'status'},h('span',null,`버전 ${window.VER} 업데이트를 마쳤어요`)):'',h('nav.foot',null,TABS.map(([k,n])=>h('button',{'aria-current':V.tab===k?'page':null,on:()=>go(k),html:`<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${I[k]}"/></svg>${n}`}))));
  for(const f of later)f();stack(mid);cubes(mid);if(DEV&&!DEV.nobar&&V.tab+(S?1:'')!=='dev')app.append(devBar());if(!same)mid.scrollTop=0;notice();if(PAGED())pager(mid);
  // 바뀐 것만 움직임
  if(!same){const sec=mid.querySelector('.card,.grow')||mid.firstElementChild;
    if(S)mo(sec,[{transform:`translateX(${(d0||0)*24}px)`,opacity:0},{transform:'none',opacity:1}],220);
    else for(const e of mid.children)mo(e,[{transform:`translateX(${d0*24}px)`,opacity:0},{transform:'none',opacity:1}],200);
    mid.querySelectorAll('.arr').forEach((e,i)=>{const L=e.getTotalLength(),o=350+Math.floor(i/2)*260,head=i%2;mo(e,head?[{opacity:0},{opacity:1}]:[{strokeDasharray:L,strokeDashoffset:L},{strokeDasharray:L,strokeDashoffset:0}],head?120:420,head?o+340:o,'cubic-bezier(.3,0,.2,1)')});
    
    mid.querySelectorAll('.week i').forEach(e=>mo(e,[{transform:'scaleY(0)'},{transform:'none'}],280));
    const ti=TABS.findIndex(x=>x[0]===V.tab);if(!S&&ti!==lastTab){mo(app.querySelector('.foot [aria-current] svg'),[{transform:'scale(.86)'},{transform:'none'}],240)}
    if(!S)lastTab=ti}
  if(V.flip){V.flip=0;const on=V.flipOn??G.auto;delete V.flipOn;mo(mid.querySelector('.knob'),[{transform:`translateX(${on?-24:24}px)`},{transform:'none'}],200)}
  const gr=S?.stage==='game'&&S.r;if(gr?.pop){const on=mid.querySelectorAll(gr.k==='match'?'.pairg .r':gr.k==='pick'?'.opts .r':'.slot');for(const e of on)if(gr.k!=='match'||e.textContent===gr.pop[1]||e.textContent===gr.pop[0])mo(e,[{opacity:.4},{opacity:1}],200);gr.pop=0}
  if(gr?.bad?.length)mid.querySelectorAll('.pairg .w').forEach(e=>mo(e,[0,-4,4,-2,0].map(x=>({transform:`translateX(${x}px)`})),340,0,'ease-out'));
  if(S?.pop2){S.pop2=0;const w=mid.querySelectorAll('.opts .w');mo(mid.querySelector('.r'),[{opacity:.4},{opacity:1}],200);mo(w[w.length-1],[0,-4,4,-2,0].map(x=>({transform:`translateX(${x}px)`})),340,0,'ease-out')}
  if(S?.pop){S.pop=false;const g=S.graded;if(g){mo(mid.querySelector('.r'),[{opacity:.4},{opacity:1}],200);
      mo(mid.querySelector('.opts .w'),[0,-4,4,-2,0].map(x=>({transform:`translateX(${x}px)`})),380,0,'ease-out');mo(mid.querySelector('.res'),[{transform:'translateY(8px)',opacity:0},{transform:'none',opacity:1}],240)}
    const on=app.querySelectorAll('.bar .seg .d');mo(g?.ok===false?app.querySelector('.bar .seg'):on[on.length-1],g?.ok===false?[0,-4,4,-2,0].map(x=>({transform:`translateX(${x}px)`})):[{transform:'scaleX(0)'},{transform:'none'}],g?.ok===false?320:700,0,g?.ok===false?'ease-out':SPRING)}}
// 나란히 놓은 설명 그림이 너무 작아지면 위아래로 놓음. 자리가 부족하면 그대로 둠
function stack(m){if(innerHeight<700||m.scrollHeight>m.clientHeight)return;for(const r of m.querySelectorAll('.card .row2')){const E=[...r.querySelectorAll('.mol')],V=E.map(e=>e.querySelector('svg[data-wide]'));if(E.length<2||E.length>3||!V.some(v=>v&&v.getBoundingClientRect().width/v.viewBox.baseVal.width<.8))continue;
  r.classList.add('stk');window.figFit=1;for(const z of[1,.8,.64]){for(const e of E)fig(e,e._d[0],Math.round(170*z),{big:true});if(m.scrollHeight<=m.clientHeight)break}window.figFit=0;
  if(m.scrollHeight>m.clientHeight){r.classList.remove('stk');for(const e of E)fig(e,e._d[0],e._d[1],{big:true})}}}
// 작은 화면에서 한 쪽이 다 들어가지 않으면 물음(또는 묶인 쪽)을 다음 쪽으로 넘김. 보기가 아래 단추에 가려지지 않게. xp는 이렇게 늘어난 쪽
function splitPg(){const s=S;if(!s||s.stage!=='concept'||s.mode!=='les'||s.cT!=null||s.ct<0)return false;const p=s.pages[s.pg];if(!p||p.q0)return false;let N=null;
  if(p.g)N=p.g.map((z,i)=>({...z,xp:i>0||p.xp?1:0}));else if(p.c!=null){const c=C[s.ct][p.c],x=(c.st||c.s)?.[p.k];if(x?.ask&&!x.E&&!FILL.test((x.p||'').trim()))N=[{...p,q0:1},{...p,q0:2,xp:1}];else if(x&&!x.E&&!x.ask&&x.p&&(x.t||x.F))N=[{...p,q0:3},{...p,q0:4,xp:1}]}
  if(!N)return false;s.pages.splice(s.pg,1,...N);setPg();render();return true}
const pgOf=s=>s.pg-s.pages.slice(0,s.pg+1).filter(p=>p.xp).length;
// 한 화면 맞춤: 글자 크기는 늘 같고, 자리가 남으면 그림만 조금 키움. 넘치면 간격과 글자를 한 단계씩 줄임
function fit(){const a=$('#app'),m=a.querySelector('.mid'),s=m?.querySelector('.grow');if(s&&!a.querySelector('.sheet')){const n=s.lastElementChild;s.classList.remove('ovf');if(n?.matches('.nav')&&!s.matches('.sc')&&s.children.length>1)queueMicrotask(()=>{if(s.isConnected&&m.scrollHeight>m.clientHeight+2&&!splitPg())s.classList.add('ovf')})}if(!s||a.querySelector('.sheet')||/INPUT|TEXTAREA/.test(document.activeElement?.tagName)&&document.activeElement.type!=='range')return;
  const c=['t1','t2','t3','t4'],z=v=>s.style.setProperty('--z',v),H=()=>[...m.children].reduce((a,e)=>a+(e.matches('.peek,.inkover')?0:e.offsetHeight),0),ok=()=>H()<=m.clientHeight+1&&s.scrollWidth<=s.clientWidth+1&&!tight1(s);a.classList.remove(...c);z(1);if(G.font||s.matches('.sc'))return;
  const q=s.matches('.quiz')&&S?.q;if(q){s.classList.remove('col','only');if(q.options&&!q.options[0].s&&(!S.graded||q.col)){s.classList.add('col');q.col=ok();if(!q.col)s.classList.remove('col')}}
  if(ok()){if(S&&(q||s.matches('.card'))&&s.querySelector('.fig svg,.qm svg'))for(const v of[1.3,1.2,1.1]){z(v);if(ok()&&(!s.matches('.kb')||s.querySelector('.kbx').getBoundingClientRect().bottom<=innerHeight-300))return}z(1);return}
  for(const x of c){a.classList.add(x);if(ok())return}for(const v of[.9,.8,.7,.6]){z(v);if(ok())return}if(q?.options&&S.graded){z(1);a.classList.remove(...c);s.classList.add('col','only');for(const x of['',...c]){if(x)a.classList.add(x);if(ok())return}}}
// 낱말이 칸보다 길어 삐져나오는 보기가 있는지
const tight1=s=>[...s.querySelectorAll('.opts button>span:not(.fop),.pairg button>span,.rk button>span')].some(e=>e.scrollWidth>e.clientWidth+1);
addEventListener('resize',()=>{for(const b of document.querySelectorAll('.fig:has(>.rx)'))rxFit(b);fit()});
// 자판이 올라오면 앱의 높이를 보이는 만큼으로 줄이고, 브라우저가 화면을 밀어 올린 만큼 되돌려 놓음
let KB=false;function kbSync(){const a=$('#app'),w=window.visualViewport,e=document.activeElement,s=e?.closest?.('.quiz.kb');if(!w||!a)return;const on=!!s&&(innerHeight-w.height>120||innerHeight<460);
  if(on){KB=true;a.classList.add('kbon');a.style.height=Math.round(w.height)+'px';if(scrollY)scrollTo(0,0);a.style.transform=w.offsetTop>1?`translateY(${Math.round(w.offsetTop)}px)`:'';const m=a.querySelector('.mid');if(m)m.scrollTop=0}
  else if(KB){KB=false;a.classList.remove('kbon');a.style.height=a.style.transform='';if(!s)fit()}}
window.visualViewport?.addEventListener('resize',kbSync);window.visualViewport?.addEventListener('scroll',kbSync);addEventListener('focusin',()=>requestAnimationFrame(kbSync));addEventListener('focusout',()=>setTimeout(kbSync,60));
// 위에 떠 있는 것부터 하나씩 닫음: 낱말 풀이 → 연습장 → 아래 창 → 앞 화면 → 첫 화면. 더 닫을 것이 없으면 false
const goBack=()=>{const sh=$('.sheet .grab .ico'),b=$('.bar .back');if(document.querySelector('.pop')){closePop();return true}const pd=$('.padx .padok');if(pd)pd.click();else if(sh)sh.click();else if(S?.ask)closeAsk();
  else if(S){if(S.stage==='ob'&&!S.pg&&!G.ob&&!DEV)return false;if(S.mode==='les'&&S.stage==='concept'&&shift(-1)){dir=-1;render()}else leave()}
  else if(b&&(V.lr||V.pp))b.click();else if(b&&TRAIL.length){dir=-1;V=TRAIL.at(-1).v;render()}else if(b)b.click();else if(V.tab==='dev'&&!DEV?.real)devOff();else if(V.tab!=='home')go('home');else return false;return true};
addEventListener('keydown',e=>{if(e.key==='Escape')goBack()});document.fonts?.ready.then(fit);addEventListener('focusout',()=>setTimeout(fit,60));
// 구조식 좌표는 둘로 나눠 첫 화면을 띄운 뒤에 받음
const xyLoad=(n,f='xy.js')=>{const e=document.createElement('script');e.src=f;e.onload=()=>{chemMemo.clear();if(f==='xy.js')(window.requestIdleCallback||setTimeout)(()=>xyLoad(1,'xy2.js'),window.requestIdleCallback?{timeout:3000}:30);if(f==='xy2.js')return;if(!document.querySelector('.sheet')&&!(S&&S.stage==='quiz'&&document.activeElement?.tagName==='INPUT'))render()};e.onerror=()=>{e.remove();if(n<4)setTimeout(()=>xyLoad(n+1,f),2000*n)};document.head.append(e)};
if(window.SNAP)setTimeout(()=>{if(window.SNAP)render()},1500);else render();requestAnimationFrame(()=>setTimeout(()=>xyLoad(1),30));connect();use('tts').then(t=>{voice=t});use('downloads').then(d=>{saver=d;if(d&&!S&&V.tab==='me')render()});
// 폰의 뒤로 가기: 열린 창 → 앞 화면 → 첫 화면 → 한 번 더 누르면 꺼짐
// 브라우저는 손을 대지 않고 쌓은 자리를 건너뛰어 앱을 닫아 버림. 그래서 화면을 누를 때 여러 칸을 미리 쌓아 두고, 뒤로 갈 때마다 한 칸씩 씀
{const DEEP=12,at=()=>{try{return history.state?.g||0}catch{return 0}},fill=()=>{try{for(let g=at()+1;g<=DEEP;g++)history.pushState({g},'')}catch{}};let was=at(),quit=0;
  for(const e of['pointerup','click'])addEventListener(e,()=>{fill();was=at();quit=0},true);
  addEventListener('popstate',()=>{const g=at(),back=g<was;was=g;if(!back||quit)return;if(goBack())return;
    const n=$('#note');n.textContent='한 번 더 누르면 앱이 꺼져요.';n.hidden=false;fit();setTimeout(notice,2500);if(g>0){quit=1;history.go(-g)}})}
window.ONNEW=()=>{window.NEWV=1;if(IDLE()&&!/INPUT|TEXTAREA/.test(document.activeElement?.tagName))render()};
// 저절로 바뀐 뒤 처음 열면 한 번 알려 줌
if(OWN&&window.VER)try{const k='ochem-ver',o=+localStorage.getItem(k);localStorage.setItem(k,window.VER);if(o&&o<window.VER){window.UPD=1;setTimeout(()=>{window.UPD=0;$('.upd.ok')?.remove();fit()},6000)}}catch{}
window.FIRST=()=>S?.stage==='ob'&&!G.ob;
window.IDLE=()=>(!S||S.stage==='ob'&&!G.ob)&&!DEV&&!document.querySelector('.sheet');
}
