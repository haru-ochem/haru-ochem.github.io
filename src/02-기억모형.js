// ───────── 기억 모형: 망각곡선(FSRS)으로 개념마다 다시 볼 날을 정함 ─────────
// [S 기억이 버티는 날, D 어려운 정도, 마지막으로 본 날, 본 횟수, 틀린 날]. S일이 지나면 떠올릴 확률이 90%로 내려옴
const FW=[.40255,1.18385,3.173,15.69105,7.1949,.5345,1.4604,.0046,1.54575,.1192,1.01925,1.9395,.11,.29605,2.2698,.2315],FF=19/81,dn=(d=day())=>Math.round(new Date(d+'T12:00Z')/864e5),
  inD=x=>Math.min(10,Math.max(1,x)),D0=g=>inD(FW[4]-Math.exp(FW[5]*(g-1))+1),recall=(m,n=dn())=>(1+FF*Math.max(0,n-m[2])/m[0])**-.5,
  // 시험이 있으면 남은 날의 20%보다 뜸하게 보지 않음
  capD=()=>{const x=nextEx(),d=x?dleft(x[1]):0;return d>0?Math.max(1,Math.round(d*.2)):365},memFit=()=>{const[n,p,o]=G.fz||[0,0,0];if(n<30)return 1;const P=Math.min(.99,p/n),A=Math.min(.99,Math.max(.4,o/n));return Math.min(2,Math.max(.5,(P**-2-1)/(A**-2-1)))},
  gapOf=(m,cap=capD())=>Math.max(1,Math.min(Math.round(m[0]*memFit()),cap)),
  seenC=t=>{const L=LES[t],o={};L.forEach((l,i)=>{if(!lesDone(t,i))return;let d=G.les[lesKey(t,i)]||G.done[t];if(d&&!/^\d{4}-\d\d-\d\d$/.test(d))d=day(-7);if(d&&(!o[l.c]||d>o[l.c]))o[l.c]=d});return o},
  memOf=(t,c)=>{const m=G.mm[t+'-'+c];if(m)return m;const d=seenC(t)[c];return d?[FW[2],D0(3),dn(d),0]:null};
// g 1 틀림, 2 겨우 맞음, 3 맞음. 하루에 한 번만 늘어나고, 그날 틀리면 줄어듦
function memUp(t,c,g){const n=dn(),m=memOf(t,c);if(!m)return null;const was=gapOf(m,365),fail=(S,D,r)=>Math.min(S,Math.max(.4,D**-FW[12]*((S+1)**FW[13]-1)*Math.exp(FW[14]*(1-r))*FW[11]));let[S,D,d,k,w]=m;const r=recall(m,n);if(n>d&&k){const z=G.fz??=[0,0,0];if(z[0]>=200)for(const i of[0,1,2])z[i]/=2;z[0]++;z[1]+=(1+FF*(n-d)/(S*memFit()))**-.5;z[2]+=g>1?1:0}
  if(!k&&d===n){S=FW[g-1];D=D0(g)}else if(d===n){if(g>1||w===n)return null;S=fail(S,D,1)}
  // 고르기는 찍어 맞힐 수도 있으므로 한 번에 두 배 넘게는 늘리지 않음
  else{S=g===1?fail(S,D,r):Math.min(Math.max(S,n-d)*2,S*(1+(11-D)*S**-FW[9]*(Math.exp(FW[10]*(1-r))-1)*(g===2?FW[15]:1)*Math.exp(FW[8])));D=inD(FW[7]*D0(4)+(1-FW[7])*(D-FW[6]*(g-3)*(10-D)/9))}
  const o=G.mm[t+'-'+c]=[+Math.min(365,S).toFixed(2),+D.toFixed(2),n,k+1,g===1?n:w||0];return[was,gapOf(o,365)]}
// 배운 개념을 잊기 쉬운 것부터
const memAll=()=>{const n=dn(),cap=capD(),L=[];for(let t=0;t<N;t++){const o=seenC(t);for(const c in o){const m=G.mm[t+'-'+c]||[FW[2],D0(3),dn(o[c]),0];L.push({t,c:+c,m,r:recall(m,n),at:m[2]+gapOf(m,cap)})}}return L.sort((a,b)=>a.r-b.r)},
  memDue=()=>{const n=dn();return memAll().filter(x=>x.at<=n)},
  // 며칠 쉬고 오면 다섯 문제로 가볍게
  away=()=>{if(G.days[day()]?.q)return 0;const L=Object.keys(G.days).filter(d=>d<day()&&(G.days[d].q||G.days[d].l||G.days[d].s>60)).sort().at(-1);return L?Math.round((new Date(day()+'T12:00')-new Date(L+'T12:00'))/864e5):0},
  revN=()=>[1,2,3].some(i=>G.days[day(-i)]?.q)||G.days[day()]?.q?10:5,revCnt=()=>{const k=new Set(due().map(m=>m.topic+'-'+m.q.card)),n=k.size+memDue().filter(x=>!k.has(x.t+'-'+x.c)).length;const w=Math.min(3,nmDue().length);return n||w?Math.min(revN(),Math.max(w?1:5,n+w)):0};

// ───────── 영어 발음 ─────────
let voice=null;const canSay=()=>!!voice||'speechSynthesis'in window;
async function say(t,lang='en'){t=t.replace(/[₀-₉]/g,c=>'₀₁₂₃₄₅₆₇₈₉'.indexOf(c));
  if(voice)try{return await voice.speak(t,{language:lang,rate:lang==='en'?.9:1})}catch(e){if(!['not_granted','unavailable'].includes(e?.code))return}
  try{const u=new SpeechSynthesisUtterance(t);u.lang=lang==='ko'?'ko-KR':'en-US';u.rate=.9;speechSynthesis.cancel();speechSynthesis.speak(u)}catch{}}
function addWord(en,ko){en=en.trim();if(!en||!ko)return false;const i=G.words.findIndex(w=>w.en.toLowerCase()===en.toLowerCase());if(i>=0)return false;G.words.unshift({en,ko:ko.trim(),d:day()});save();return true}

// ───────── Claude ─────────
const RULE=`너는 한국 대학에서 유기화학을 영어 원서로 가르치는 교수다. 학생은 처음 배운다.
문제, 보기, 단위는 미국 대학 교재에서 쓰는 쉽고 정확한 영어로 쓴다. 풀이와 설명은 쉬운 한국어 해요체로 쓴다. 용어에 정확한 우리말 번역이 있으면 leaving group(이탈기)처럼 영어 뒤에 괄호로 뜻을 붙인다. 번역이 소리만 옮긴 말(알켄, 케톤, orbital, 에탄올 따위)이면 쓰지 말고 alkene, ketone, orbital, ethanol처럼 영어만 적는다. 영어 발음을 한글로 적지 않는다.
글 속의 화학식은 CH3CH2OH처럼 숫자를 그대로 쓴다(앱이 첨자로 바꾼다). 마크다운과 이모지는 쓰지 않는다. 화학 사실이 확실한 것만 다룬다.`;
const TALK=`너는 유기화학을 영어 원서로 가르치는 한국 교수다. 학생은 처음 배운다. 쉬운 한국어 해요체로 쓴다. 용어에 정확한 우리말 번역이 있으면 leaving group(이탈기)처럼 영어 뒤에 괄호로 뜻을 붙인다. 번역이 소리만 옮긴 말(알켄, 케톤, orbital, 에탄올 따위)이면 쓰지 말고 alkene, ketone, orbital, ethanol처럼 영어만 적는다. 영어 발음을 한글로 적지 않는다. 화학식은 CH3CH2OH처럼 쓰고 마크다운과 이모지는 쓰지 않는다. 확실한 화학만 말한다.`;
const drawRule=t=>`분자 그림은 앱이 SMILES로 그린다. "smiles"에는 분자 하나의 올바른 SMILES만 넣고, 필요 없거나 SMILES로 나타낼 수 없는 그림(Newman 투영, 화살표 등)이면 빈 문자열로 두고 말로 설명한다.
${[0,2,3].includes(t)?'이 단원은 수소까지 모두 [H]로 적는다. 예: [H]C([H])([H])[H]':'수소는 적지 않는다. 예: CC(=O)O'}. 원자 12개 이내.`;
const SHAPE=t=>`${drawRule(t)} 그림이 정답을 그대로 보여 주면 빈 문자열로 둔다.
문제 JSON 모양은 둘 중 하나다. "ko"는 바로 앞 영어의 자연스러운 한국어 번역이다.
보기형 {"type":"choice","question":"영어, 130자 이내","ko":"질문 번역","terms":[{"en":"질문 속 핵심 용어","ko":"뜻"} 1~3개],"smiles":"","options":[{"text":"영어, 24자 이내","ko":"보기 번역","why":"이 보기가 왜 틀렸는지 한국어 45자 이내, 정답이면 빈 문자열"} 정확히 4개],"answer":정답 보기의 번호 0~3,"hint":"정답을 말하지 않는 한국어 힌트 40자 이내","solution":"한국어 풀이 60자 이내","card":이 문제와 가장 관련 있는 개념 번호,"page":"근거가 된 교재 쪽, 없으면 빈 문자열"}
숫자형 {"type":"number","question":"영어, 130자 이내, 무엇을 세는지 분명하게","ko":"질문 번역","terms":[...],"smiles":"","answer":0 이상의 정수,"unit":"영어 단위, 예: bonds","hint":"...","solution":"한국어 풀이 60자 이내","card":번호,"page":""}
정답은 하나뿐이어야 한다. 풀이와 why에서 보기의 순서나 번호를 말하지 않는다. 음수가 답이면 보기형으로 낸다. 질문이 그림을 가리키면 smiles를 꼭 넣는다.`;
const LEVEL=['가장 기본','기본에서 한 단계 더','학교 시험 수준'];
let sampler;
async function ask(prompt){
  sampler??=await Promise.race([use('sample'),new Promise(r=>setTimeout(r,65000,null))]);
  if(!sampler){sampler=undefined;throw{code:'absent'}}
  const d=mark();d.c=(d.c||0)+1;save();
  const c=new AbortController,t=setTimeout(()=>c.abort(),90000);
  try{return await sampler.json(prompt,{cache:false,modelTier:'default',signal:c.signal})}
  catch(e){throw c.signal.aborted?{code:'slow'}:e}finally{clearTimeout(t)}}
const smi=v=>{v=typeof v==='string'?v.trim():'';return v&&v.length<=90&&parses(v)?v:''};
function clean(q,t,pages){
  if(!q||!str(q.question,220)||!str(q.ko,200)||!str(q.solution,200))return null;
  if(str(q.smiles,999)&&!smi(q.smiles))return null;
  const n=C[t].length,o={type:q.type,question:q.question.trim(),ko:q.ko.trim(),terms:(Array.isArray(q.terms)?q.terms:[]).filter(x=>str(x?.en,40)&&str(x?.ko,30)).slice(0,3).map(x=>({en:x.en.trim(),ko:x.ko.trim()})),hint:clip(q.hint,60),card:q.card>=1&&q.card<=n?Math.round(q.card)-1:0,smiles:smi(q.smiles),solution:clip(q.solution,90),page:pages.includes(String(q.page??'').replace(/[^\w.-]/g,''))?String(q.page).replace(/[^\w.-]/g,''):''};
  if(q.type==='number')return Number.isInteger(q.answer)&&q.answer>=0?{...o,answer:q.answer,unit:str(q.unit,24)?q.unit.trim():''}:null;
  if(q.type!=='choice'||!Array.isArray(q.options)||q.options.length!==4||!Number.isInteger(q.answer)||!q.options[q.answer])return null;
  if(!q.options.every(x=>x&&str(String(x.text??''),44)&&str(String(x.ko??''),40))||new Set(q.options.map(x=>String(x.text).trim())).size<4)return null;
  return mix({...o,options:q.options.map((x,i)=>({text:String(x.text).trim(),ko:String(x.ko).trim(),why:clip(x.why,70),ok:i===q.answer}))})}
const mix=q=>{if(q.options){shuffle(q.options);q.answer=q.options.findIndex(x=>x.ok)}return q};
const outline=t=>C[t].map((c,k)=>`${k+1}) ${c.e}`).join(', ');
const concepts=t=>C[t].map((c,k)=>`${k+1}) ${c.e}: ${(c.p||c.s.map(x=>x.p).join(' ')).replaceAll('*','')}`).join('\n');
