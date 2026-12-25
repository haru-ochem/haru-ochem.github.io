// ───────── 앱으로 설치: 링크로 들어온 사람에게 먼저 권하고, 설치한 앱을 열면 그다음 화면부터 이어짐 ─────────
// INS: null 아직, wait 준비 중, ready 누르면 설치, how 직접 하는 법, ing 설치 중, done 끝, has 이미 있음
let INS=null;const UA=navigator.userAgent,IOS=/iPhone|iPad|iPod/.test(UA)||/Macintosh/.test(UA)&&navigator.maxTouchPoints>1,insOn=()=>S?.stage==='ob'&&!S.pg||!S&&V.sub==='home',insSet=x=>{INS=x;if(insOn()){dir=0;render()}};
async function install(){if(INAPP)return toChrome();if(INIOS)return toSafari();if(IOS)return insSet('how');
  if(!window.ASK){insSet('wait');for(let i=0;i<20&&!window.ASK;i++)await new Promise(r=>setTimeout(r,200));return insSet(window.ASK?'ready':'how')}
  const e=window.ASK;window.ASK=null;try{e.prompt();const r=await e.userChoice;if(r.outcome!=='accepted')return insSet(null);insSet('ing');setTimeout(()=>{if(INS==='ing')insSet('done')},15000)}catch{insSet('how')}}
if(OWN){addEventListener('appinstalled',()=>{window.ASK=null;insSet('done')});if(!OWN_IN())navigator.getInstalledRelatedApps?.().then(L=>{if(L.length)insSet('has')}).catch(()=>{})}
// 설치된 앱을 엶. 폰이 앱을 바로 못 열면 아이콘을 누르라고 알려 줌
const openApp=()=>{location.href='intent://haru-ochem.github.io/#Intent;scheme=https;action=android.intent.action.VIEW;category=android.intent.category.BROWSABLE;end';setTimeout(()=>{if(!document.hidden)flash('홈 화면에 생긴 유기화학 아이콘을 눌러 주세요.')},1500)};
const SHR='M12 15V4M8 7.500 12 4l4 3.500M7 11H5v9h14v-9h-2',PLU='M5 5h14v14H5zM12 9v6M9 12h6';
const insHow=()=>IOS?[['아래쪽이나 위쪽의 공유 단추를 눌러요',SHR],['"홈 화면에 추가"를 골라요',PLU],['홈 화면의 유기화학 아이콘으로 열어요',null]]:/SamsungBrowser/.test(UA)?[['아래쪽 줄 세 개 단추를 눌러요','M4 7h16M4 12h16M4 17h16'],['"현재 페이지 추가"에서 "홈 화면"을 골라요',PLU],['홈 화면의 유기화학 아이콘으로 열어요',null]]:[['오른쪽 위 점 세 개를 눌러요','M12 6h.01M12 12h.01M12 18h.01'],['"앱 설치"나 "홈 화면에 추가"를 골라요',PLU],['홈 화면의 유기화학 아이콘으로 열어요',null]];
// 설치 화면의 알맹이. web은 설치하지 않고 이어 갈 때 할 일
function InsBody(web,wt){const nav=(...b)=>h('div.nav',null,b),w=(c='alt')=>btn(wt,web,c),big=(t,p)=>h('div.head.mid1.insd',null,h('i',{html:LOGO(72)}),h('h1.h.big',null,t),h('p.read',null,p));
  if(INS==='done'||INS==='has')return[big(INS==='has'?'이미 설치되어 있어요':'설치했어요',IOS?'홈 화면의 유기화학 아이콘으로 열면 이어서 시작해요.':'앱으로 열면 여기에서 바로 이어져요.'),nav(btn('브라우저에서 계속',web,'alt'),!IOS&&btn('앱으로 열기',openApp,'go'))];
  if(INS==='ing')return[big('설치하고 있어요','몇 초 걸려요. 끝나면 홈 화면에 아이콘이 생겨요.'),nav(btn('잠시만요',()=>{},'go',{disabled:true}))];
  if(INS==='how')return[h('div.head',null,h('h1.h.big',null,'홈 화면에 두는 법'),h('p.read',null,'이 브라우저에서는 직접 눌러야 해요. 세 번이면 끝나요.')),h('ol.insl',null,insHow().map(([t,i],k)=>h('li',null,h('i.num',null,String(k+1)),h('span',null,t),h('i.insi',{html:i?ICO(i):LOGO(28)})))),nav(w(),!IOS&&btn('다시 해 보기',()=>{INS=null;install()},'alt'))];
  return[nav(w(),btn(INS==='wait'?'준비하고 있어요':INS==='ready'?'지금 설치하기':'앱으로 설치',install,'go',{disabled:INS==='wait'}))]}
const askIn=()=>OWN&&!OWN_IN()&&!INAPP&&!INIOS&&!G.noIn&&Object.keys(G.les).length>0&&INS!=='has',errNew=()=>{try{const e=errs()[0];return OWN&&!!e&&localStorage.getItem('ochem-errs')!==e}catch{return false}};
// ───────── 얼마나 늘었나: 단원마다 처음 푼 열 문제와 가장 최근 열 문제를 견줌 ─────────
const bits=s=>[...s].filter(x=>x==='1').length,grown=()=>Object.entries(G.gw||{}).filter(([t,w])=>w[0].length>9&&w[1].length>9&&(G.stats[t]?.n||0)>19).map(([t,w])=>[+t,bits(w[0])*10,bits(w[1])*10]);
function Grow(){const L=grown();if(!L.length)return null;const m=i=>Math.round(L.reduce((a,x)=>a+x[i],0)/L.length),a=m(1),b=m(2),row=(n,x,y)=>h('div.grw',null,h('span.cut',{rich:n}),h('b',null,`${x}%`,h('i',{html:ICO('M5 12h14M13 6l6 6-6 6')}),`${y}%`));
  return[h('div.sech',null,h('h2',null,'얼마나 늘었나요'),h('span.small',null,'처음 10문제와 최근 10문제의 정답률')),h('div.grws',null,L.length>1&&row(`${L.length}단원 평균`,a,b),[...L].sort((x,y)=>(y[2]-y[1])-(x[2]-x[1])).slice(0,4).map(([t,x,y])=>row(`${t+1}. ${T[t][0]}`,x,y)))]}
// 시험 기록을 차례로 남겨 지난번과 견줌
const exLog=(s,ok)=>{const k=s.ek||s.kind,L=(G.exh??={})[k]??=[];L.push([day(),ok,s.queue.length]);if(L.length>12)L.shift()},exUp=k=>{const L=G.exh?.[k];if(!L||L.length<2)return'';const p=x=>Math.round(x[1]/x[2]*100),d=p(L.at(-1))-p(L.at(-2));return d>0?` (+${d}%)`:d<0?` (−${-d}%)`:''};
// ───────── 친구에게 도전: 방금 푼 문제를 주소에 담아 보냄. 서버에 남는 것은 없음 ─────────
const chOf=s=>s.mode!=='review'||s.kind==='place'||['pre','bz','nm'].includes(s.kd)?[]:s.log.filter(r=>!r.re&&r.q.qid).map(r=>[r.t,r.q.qid]).slice(0,10);
async function chSend(s){const L=chOf(s),ok=s.log.filter(r=>!r.re&&r.q.qid).slice(0,10).filter(r=>r.ok).length,url=await linkV(`c=${L.map(([t,i])=>t+'.'+i).join(',')}&s=${ok}`),d={title:'유기화학 도전',text:`유기화학 ${L.length}문제 중 ${ok}개 맞혔어요. 같은 문제를 풀어 볼래요?`,url};try{if(navigator.share)await navigator.share(d);else throw{}}catch(e){if(e?.name==='AbortError')return;try{await navigator.clipboard.writeText(d.text+' '+url);flash('주소를 복사했어요. 붙여 넣어 보내세요.')}catch{flash('보내지 못했어요.')}}}
const chGet=()=>{try{return JSON.parse(localStorage.getItem('ochem-ch')||'null')}catch{return null}};
{const m=OWN&&/[?&]c=([\w.,-]{3,900})&s=(\d{1,2})/.exec(location.search);if(m){const L=m[1].split(',').map(x=>{const i=x.indexOf('.');return[+x.slice(0,i),x.slice(i+1)]}).filter(([t,i])=>T[t]&&i).slice(0,10);if(L.length)try{localStorage.setItem('ochem-ch',JSON.stringify({L,s:Math.min(+m[2],L.length)}))}catch{}if(!INAPP&&!INIOS)history.replaceState(history.state,'',location.pathname)}}
const chRow=()=>{const c=OWN&&chGet();if(!c)return null;const need=Math.max(...c.L.map(x=>x[0])),on=c.L.every(([t])=>someIn(t));return h('button.todo.gift.on',{on:()=>on?chGo(c):flash(`${need+1}단원까지 배우면 풀 수 있어요.`)},h('i.ck',{html:ICO(FLAME)}),h('span',null,'친구의 도전'),h('span.small.nw',null,on?`${c.L.length}문제, 친구는 ${c.s}개`:`${need+1}단원을 배우면 열려요`))},someIn=t=>learned(t)||LES[t].some((_,i)=>lesDone(t,i));
async function chGo(c){dir=1;const v=V;try{const Q=[];for(const[t,id]of c.L){const o=(await getQb(t)).find(o=>o.id===id);if(o)Q.push({topic:t,q:{...mix(toQ(t,o)),step:o.s-1}})}if(!Q.length){localStorage.removeItem('ochem-ch');return render()}S=fresh('review',{title:'친구의 도전',kind:'drill',kd:'ch',from2:'home',fr:c.s,queue:Q});load()}catch{v.qErr=NOQ;if(V===v&&!S)render()}}
function chEnd(s){try{localStorage.removeItem('ochem-ch')}catch{}}
// ───────── 그림 돌려 보기: 문제와 풀이의 구조식을 크게 띄워 돌리고 뒤집음 ─────────
const turnable=()=>{const L=[];for(const m of document.querySelectorAll('.mid .mol')){if(m.closest('.trn,.pad2,.tapq'))continue;const c=(m._d?.[0]||m._s||'');if(!c||c[0]==='@'||c[0]==='+'||c.includes('.')||L.includes(c))continue;try{if(xyOf(c.replace(/^~/,'').split('!')[0])?.P.length>2)L.push(c)}catch{}}return L.slice(0,8)};
const thumbs=(L,i,set)=>h('div.thb'+(L.length>4?'.t5':''),{role:'group','aria-label':'그림 고르기'},L.map((c,j)=>h('button'+(j===i?'.on':''),{'aria-pressed':String(j===i),'aria-label':`${j+1}번 그림`,on:()=>set(j)},h('div.mol',{draw:[c,48]}))));
function turnSheet(){const L=turnable();if(!L.length)return;let i=0;const T={},box=h('div.trs'),put=()=>{const l0=later;later=[];box.replaceChildren(turnMol(L[i],Math.min(220,innerHeight*(L.length>1?.2:.26)),T[i]??={},true),L.length>1?thumbs(L,i,j=>{i=j;put()}):'');const run=later;later=l0;run.forEach(f=>f())};drawer('그림 돌려 보기',box);put();fit()}
