'use strict';
{
// ───────── 작은 도구 ─────────
const $=s=>document.querySelector(s), clone=o=>JSON.parse(JSON.stringify(o)), str=(v,n)=>typeof v==='string'&&v.trim().length>0&&v.trim().length<=n;
const day=(n=0)=>{const d=new Date();d.setDate(d.getDate()+n);return`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const clip=(s,n)=>{s=String(s||'').trim();if(s.length<=n)return s;const c=s.slice(0,n),i=Math.max(c.lastIndexOf('. '),c.lastIndexOf('요.'),c.lastIndexOf('다.'));return i>n/3?c.slice(0,i+2).trim():c.trim()+'…'};
const shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const N=T.length,LAST=N-1,OWN=!!window.OWN; // OWN: 사이트에서 설치한 앱. Claude 없이 폰 안에서만 움직임
let later=[],dir=0; // 화면에 붙은 뒤에 그려야 하는 그림
function h(tag,p,...kids){const[t,...c]=tag.split('.'),e=document.createElement(t||'div');if(c.length)e.className=c.join(' ');
  for(const k in p||{}){const v=p[k];if(v==null||v===false)continue;
    if(k==='on')e.onclick=v;else if(k==='rich')rich(e,v);else if(k==='richc')richC(e,v);else if(k==='bold')bold(e,v);else if(k==='html')e.innerHTML=v;else if(k==='mol'){e._s=v[0];later.push(()=>mol(e,...v))}else if(k==='draw'){e._d=v;later.push(()=>fig(e,v[0],v[1],{big:true}))}else if(k==='turn1')later.push(()=>fig(e,v[0],v[1],{turn:v[2]}));else if(k==='hold')hold(e,v);else if(k==='css')e.style.cssText=v;else if(k in e&&k!=='list')e[k]=v;else e.setAttribute(k,v===true?'':v)}
  for(const k of kids.flat(3))if(k!=null&&k!==false)e.append(k);return e}
const btn=(t,on,c='go',p)=>h('button.'+c,{on,...p},h('span',{rich:t}));
function hold(el,fn){let t,x,y,held=false;const stop=()=>{clearTimeout(t);el.classList.remove('press')};
  el.addEventListener('pointerdown',e=>{held=false;el.classList.add('press');x=e.clientX;y=e.clientY;stop();el.classList.add('press');t=setTimeout(()=>{held=true;el.classList.remove('press');fn(el)},450)});
  el.addEventListener('pointermove',e=>{if(Math.hypot(e.clientX-x,e.clientY-y)>FEEL.slop)stop()});
  for(const n of['pointerup','pointercancel','pointerleave'])el.addEventListener(n,stop);
  el.addEventListener('contextmenu',e=>e.preventDefault());
  el.addEventListener('click',e=>{if(held){held=false;e.stopImmediatePropagation();e.preventDefault()}},true)}

// ───────── 기억하기(저장) ─────────
const BLANK={topic:0,stats:{},done:{},words:[],notes:[],wrong:[],miss:[],exams:{},vf:null,days:{},plan:null,book:null,cur:null,reports:0,recent:[],banned:[],essays:[],packs:{},basic:null,brief:false,weeks:{},basicAt:0,pre:{},preAt:{},skips:{},mem:{},used:{},qb:{},qe:{},un:{},kn:{},cv:{},auto:true,look:0,snd:true,bk:'',news:'',stars:[],memos:{},font:0,exs:[],checks:{},pace:{s:11,q:45},ai:false,les:{},lv:{},kt:{},at:null,ob:null,tip:0,skipPre:0,vr:{},mm:{},gap:[],back:null,ks:{},mc:[],bz:null,tx:{},hold:{},last:{},nm:{},nr:{},nf:{},gw:{},sf:[0,0],exh:{},dw:{},rev:0};
let DEV=null; // 개발자 모드일 때만 값이 있음
// 기록을 손본 뒤에는 진짜 기록 그대로 보여 줌(DEV.real), 그 밖에는 모두 열어 둠
const DEVALL=()=>!!DEV&&(!DEV.real||!!DEV.k);
let G=clone(BLANK),store='wait',ref=null,bookRef=null,side=null,dirty=false,pumping=false,S=null,V={tab:'home'};
const use=n=>window.claude?.use?window.claude.use(n).catch(()=>null):Promise.resolve(null);
function save(){if(DEV)return;G.rev=Date.now();
  const cut=(k,n)=>{if(G[k].length>n)G[k].length=n};cut('words',300);cut('notes',60);cut('wrong',60);cut('miss',100);cut('recent',120);cut('banned',100);
  for(const d of Object.keys(G.days).sort().slice(0,-400))delete G.days[d];for(const d of Object.keys(G.weeks).sort().slice(0,-60))delete G.weeks[d];
  if(store!=='on')stash();dirty=true;pump()}
const LK='ochem-unsynced';function stash(){try{localStorage.setItem(LK,JSON.stringify(G))}catch(e){logErr('기록 임시 저장 '+e?.name,'')}}
function unstash(){try{const x=JSON.parse(localStorage.getItem(LK)||'null');return x&&x.rev?x:null}catch{return null}}
async function pump(){if(pumping||!ref||!['on','fail'].includes(store))return;pumping=true;
  while(dirty){dirty=false;const body=clone(G);let ok=false;
    for(let i=0;i<2&&!ok;i++)try{await ref.set(body);ok=true}catch{await new Promise(r=>setTimeout(r,1500))}
    const was=store;store=ok?'on':'fail';if(ok)try{localStorage.removeItem(LK)}catch{}else stash();if(was!==store)notice();if(!ok)break}
  pumping=false}
// 버전 9까지의 기록을 수업 단위로 옮김. 배운 것은 하나도 지우지 않음
// 대표 이름이 IUPAC 2013(3판) 방식으로 바뀐 분자의 기록을 새 이름으로 옮김. 옛 이름의 표시가 있을 때만
function nmRen(){if(typeof NMREN==='undefined')return;for(const o in NMREN){const n=NMREN[o];if(G.nm?.[o]!=null){G.nm[n]=(G.nm[n]||0)|G.nm[o];delete G.nm[o]}if(G.nf?.['w'+o]!=null){G.nf['w'+n]??=G.nf['w'+o];delete G.nf['w'+o]}for(const b of[1,2])if(G.nr?.[o+'|'+b]){G.nr[n+'|'+b]??=G.nr[o+'|'+b];delete G.nr[o+'|'+b]}}}
function mig10(){nmRen();if(G.v===10)return;G.v=10;const c=G.cur;G.cur=null;if(c&&c.topic!=null){const t=c.topic,Q=seqOf(t),p=Q.indexOf(c.card);LES[t].forEach((L,i)=>{if(c.quiz||Q.indexOf(L.c)<p)G.les[lesKey(t,i)]='0'})}
  for(const k of['s','n','r','w']){const at=k==='s'?G.basicAt:G.preAt[k];if(at&&!preDone(k))PRE0.forEach(([x,,z],i)=>{if(x===k&&z<at)G.les[lesKey(-1,i)]='0'})}
  if(G.topic>0||['s','n','r','w'].every(k=>preDone(k)||G.skips[k]))G.skipPre=1;
  for(const t in G.qb){const k=STEPS.findIndex((_,k)=>hits(+t,k)<Math.min(8,QBN[t][k]));G.lv[t]=k<0?5:k}
  if(G.topic>0||Object.keys(G.stats).length||Object.keys(G.les).length||G.basic||Object.keys(G.pre).length){G.ob??=day();save()}}
// 두 기록을 합침. G가 바탕이고 mine을 더함. mx면 같은 공부를 두 번 세지 않음
function joinRec(mine,mx){G.topic=Math.max(G.topic,mine.topic);for(const k of['words','notes','wrong','miss']){const z=new Set;G[k]=[...mine[k],...G[k]].filter(x=>{const i=JSON.stringify(x.en||x.q?.question||x.q||x.why);return z.has(i)?false:z.add(i)})}Object.assign(G.memos,mine.memos);G.stars=[...new Set([...mine.stars,...G.stars])];Object.assign(G.weeks,mine.weeks);Object.assign(G.exams,mine.exams);G.basic??=mine.basic;for(const k of['pre','preAt','skips','mem','used','les','lv','kt','vr','mm','ks','tx','hold','last'])G[k]={...mine[k],...G[k]};for(const k in mine.nm||{})(G.nm??={})[k]=(G.nm[k]||0)|mine.nm[k];G.nr={...mine.nr,...G.nr};G.nf={...mine.nf,...G.nf};
        for(const k in mine.stats){const a=G.stats[k]??={n:0,ok:0};if(mx){a.n=Math.max(a.n,mine.stats[k].n);a.ok=Math.max(a.ok,mine.stats[k].ok)}else{a.n+=mine.stats[k].n;a.ok+=mine.stats[k].ok}}G.done={...mine.done,...G.done};G.gap=[...new Set([...(mine.gap||[]),...(G.gap||[])])];G.back??=mine.back;if(!G.ob)G.ob=mine.ob;for(const k in mine.days)if((mine.days[k].q||0)>=(G.days[k]?.q||0))G.days[k]=mine.days[k]}
// 앱 아이콘을 길게 눌러 고른 바로가기
function quickGo(){const k=new URLSearchParams(location.search).get('go');if(!k||S||!G.ob)return;history.replaceState(history.state,'',location.pathname);if(k==='next'){const t=nowCh();nodeOf(t,nextNode(t)).run()}else if(k==='rev'){if(someDone()&&revCnt())daily()}else if(k==='word'){if(someDone())play('all')}else if(k==='dev')devOn()}
async function connect(){
  const t=setTimeout(()=>{if(store==='wait'){store='slow';render()}},12000);
  const off=()=>{clearTimeout(t);if(store!=='on'&&store!=='fail'){store='off';if(!S)render()}};
  const[db,user]=await Promise.all([use('db'),use('user')]),id=db&&user?await user.id().catch(()=>null):null;
  if(!id)return off();
  bookRef=n=>db.doc(`data/users/${id}/book-${n}`);ref=db.doc(`data/users/${id}/state`);side=n=>db.doc(`data/users/${id}/${n}`);
  ref.onSnapshot(s=>{
    if(s.metadata.fromCache||s.metadata.hasPendingWrites)return; // 확인된 기록만 믿음
    const d=s.exists?{...clone(BLANK),...clone(s.data())}:null;
    if(store!=='on'&&store!=='fail'){clearTimeout(t);
      const old=unstash(),mine=G.rev?G:old&&old.rev>(d?.rev||0)?{...clone(BLANK),...old}:G;store='on';
      if(d)G=d;tidy();mig10();if(!G.ob&&!S&&!mine.rev)S=fresh('ob',{stage:'ob',pg:0});
      if(mine.rev){ // 불러오기 전에 이미 공부했다면 둘을 합침
        joinRec(mine,mine===old||mine.rev===old?.rev);save()}
      if(!S||S.stage==='ob')render();else notice();getSupply();quickGo();
    }else if(d&&d.rev>G.rev&&!DEV&&(S||dirty||pumping)){const m=G;G=d;joinRec(m,1);nmRen()}else if(d&&d.rev>G.rev&&!DEV){G=d;mig10();if(!/INPUT|TEXTAREA/.test(document.activeElement?.tagName))render()}
  },off)}
// 예전에 담긴 낱말과 틀린 문제의 번역을 지금 표기로 맞춤
function tidy(){for(const m of[...G.miss])if(m.q?.nm!=null&&m.q.name){const w=m.q.name+'|'+(m.q.type==='name'?2:1);G.miss.splice(G.miss.indexOf(m),1);(G.nr??={})[w]??=[m.box?1:0,m.due]}for(const w of G.words){const g=GLOSS.find(g=>g.en.toLowerCase()===w.en.toLowerCase());if(g)w.ko=g.ko}for(const m of G.miss){const b=BANK[m.topic]?.concat(APP[m.topic]).find(q=>q.question===m.q?.question);if(b)m.q=mix(clone(b))}}
const NOTE={slow:'기록을 불러오지 못하고 있어요. 공부한 것은 이 기기에 두었다가 연결되면 합쳐요.',off:'이 화면에서는 저장할 수 없어요. Claude 앱에 로그인해서 열어 주세요.',fail:'인터넷에 저장하지 못해 이 기기에 남겨 두었어요. 다음 문제를 풀 때 다시 저장해요.'};if(window.OWN)Object.assign(NOTE,{fail:'이 폰에 저장하지 못했어요. 폰의 저장 공간을 비우고, 나 화면의 기록과 앱에서 파일로 남겨 두세요.',off:NOTE.slow});
function notice(){const n=$('#note');n.textContent=NOTE[store]||'';n.hidden=!NOTE[store];fit()}
// 화면을 보며 공부한 시간만 셈. 1분 넘게 만지지 않으면 멈춤
const goalS=()=>(G.goal||20)*60;let touched=Date.now();for(const n of['pointerdown','keydown'])addEventListener(n,()=>{touched=Date.now()},true);
setInterval(()=>{if(S&&!document.hidden&&Date.now()-touched<6e4){const d=G.days[day()]??={q:0};d.s=(d.s||0)+5;if(d.s%30===0)savePos()}},5000);
let posT=0;function savePos(){if(DEV)return;if(store!=='on')stash();clearTimeout(posT);posT=setTimeout(save,4000)}
addEventListener('visibilitychange',()=>{if(document.hidden&&G.rev&&G.cur){clearTimeout(posT);save()}});
const mark=k=>{const d=G.days[day()]??={q:0};if(k)d[k]=1;return d};
const due=()=>G.miss.filter(m=>m.due<=day());
// 틀린 것이 쌓이면 하루 몫만 고름. 몫은 목표 시간과 푸는 빠르기로 정하고, 요즘 절반도 못 맞히면 줄이고, 사흘 치 넘게 밀리면 절반을 더함
// 고르는 차례: 비슷한 것(같은 key)끼리는 대표 하나, 아직 기억이 남은 것부터 일곱, 가장 오래 밀린 것 셋의 비율. 남은 자리는 나머지로 채움
const missCap=(sec,share,q,o,due=0)=>{const R=[1,2,3].map(i=>G.days[day(-i)]).filter(d=>d?.[q]),n=R.reduce((a,d)=>a+d[q],0),k=R.reduce((a,d)=>a+(d[o]||0),0);const c=Math.min(15,Math.max(5,Math.round((G.goal||20)*60*share/sec*(n>=8&&k/n<.5?.7:1)*(away()>3?.6:1))));return due>c*3?Math.min(20,Math.round(c*1.5)):c},missLeft=(cap,q)=>Math.max(0,cap-(G.days[day()]?.[q]||0));
const missKeep=(iv,dueD,n=dn())=>(1+FF*Math.max(0,iv+n-dn(dueD))/iv)**-.5;
function missPick(L,n){const D=L.filter(x=>x.due<=day());if(D.length<=n||n<1)return D.slice(0,Math.max(0,n));const by=new Map;for(const x of D){const g=by.get(x.key)||[];g.push(x);by.set(x.key,g)}
  const reps=[],rest=[];for(const g of by.values()){g.sort((a,b)=>b.r-a.r);g[0].v=g[0].r+Math.min(4,g.length-1)*.03+(g[0].now?.05:0)-(g[0].f>2?.08:0);reps.push(g[0]);rest.push(...g.slice(1))}
  const A=[...reps].sort((a,b)=>b.v-a.v),old=Math.min(Math.round(n*.3),Math.max(0,A.length-Math.ceil(n*.7))),out=A.slice(0,n-old),z=new Set(out);out.push(...A.filter(x=>!z.has(x)).sort((a,b)=>a.r-b.r).slice(0,old));return[...out,...rest.sort((a,b)=>b.r-a.r)].slice(0,n)}
const missQ=()=>G.miss.map((m,i)=>({m,due:m.due,key:m.topic+'-'+(m.q.card??idOf(m.q)),r:missKeep([1,3,7][m.box]||7,m.due),f:m.f||0,now:m.topic===G.topic})),capQ=()=>missCap(Math.min(90,Math.max(20,G.pace?.q||45)),.3,'mq','mo',due().length),
  dueNow=n=>missPick(missQ(),Math.min(n??99,missLeft(capQ(),'mq'))).map(x=>x.m);
const acc=t=>{const s=G.stats[t];return s?.n?Math.round(s.ok/s.n*100):null};
const weak=t=>{const s=G.stats[t];return!!s&&s.n>=3&&s.ok/s.n<.6};
// 이어 온 날. 7일을 채울 때마다 쉬는 날이 하나 생기고 둘까지 모임
const streak=()=>{let n=0,free=2,since=0,i=G.days[day()]?.q?0:-1;for(;i>-400;i--){if(G.days[day(i)]?.q){n++;if(++since>=7&&free<2){free++;since=0}continue}let g=1;while(g<free&&!G.days[day(i-g)]?.q)g++;if(g<=free&&G.days[day(i-g)]?.q){free-=g;since=0;i-=g-1}else break}return{n,free}},streakDays=()=>streak().n;
const nextEx=()=>G.exs.filter(x=>x[1]>=day()).sort((a,b)=>a[1]<b[1]?-1:1)[0],dleft=d=>Math.round((new Date(d+'T12:00')-new Date(day()+'T12:00'))/864e5);
const pace=(k,ms)=>{const x=ms/1000;if(x>1.5&&x<240)G.pace[k]=Math.round((G.pace[k]*.9+x*.1)*10)/10};

const week=(n=0)=>{const k=(new Date().getDay()+6)%7;return Array.from({length:7},(_,i)=>day(i-k+7*n))};
const weekSum=n=>{const D=week(n),o={days:D.map(d=>G.days[d]?.q||0),q:0,n:0,ok:0,ts:new Set};for(const d of D){const x=G.days[d];if(!x)continue;o.q+=x.q||0;if(x.ok!=null){o.n+=x.q-(x.sn||0);o.ok+=x.ok-(x.so||0)}for(const t of x.ts||[])o.ts.add(t)}
  for(const t in G.done)if(D.includes(G.done[t]))o.ts.add(+t);o.ts=[...o.ts].sort((a,b)=>a-b);o.done=Object.keys(G.done).filter(t=>D.includes(G.done[t])).map(Number);o.wrong=G.wrong.filter(w=>D.includes(w.d));o.words=G.words.filter(w=>D.includes(w.d));return o};
// 일요일이면 이번 주, 월~수에는 지난주에 못 한 복습을 알려 줌
const weekDue=()=>{const k=(new Date().getDay()+6)%7;if(k===6&&!G.weeks[week()[0]])return 0;if(k<3&&!G.weeks[week(-1)[0]]&&weekSum(-1).q)return-1;return null};

