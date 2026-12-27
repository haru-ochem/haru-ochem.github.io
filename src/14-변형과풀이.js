// ───────── 변형 문제: 문제 하나를 같은 원리의 다른 문제로 이어 풀기 ─────────
// 자료는 vb/번호.js, 유형 표는 vbn.js의 VF {유형:[이름, 자료가 있는 단원, [[단원, 개념]…], 문제 수]}
const VBQ={},VBL={},getVb=t=>VBQ[t]??=new Promise((ok,no)=>{const e=document.createElement('script');e.src=`vb/${t+1}.js`;e.onload=()=>{for(const x of window.XYV||[])Object.assign(XY,x);window.XYV=[];ok(VBL[t]=window.VBD[t])};e.onerror=()=>{delete VBQ[t];e.remove();no(new Error('vb'))};document.head.append(e)});
const famHas=(k,t,c)=>VF[k][2].some(x=>x[0]===t+1&&(c==null||x[1]===c)),famsAt=(t,c)=>Object.keys(VF).filter(k=>famHas(k,t,c)),famOpen=(k,t)=>VF[k][2].some(([a,c])=>(t==null||a===t+1)&&cardSeen(a-1,c)),
  famTop=(k,t)=>famHas(k,t)?t:VF[k][2][0][0]-1,famCard=(k,t)=>(VF[k][2].find(([a,c])=>a===t+1&&cardSeen(t,c))||VF[k][2].find(x=>x[0]===t+1)||VF[k][2][0])[1],famLoad=F=>Promise.all([...new Set(F.map(k=>VF[k][1]-1))].map(getVb));
const FNEG={};
// 물음말이 얼마나 닮았는지. 원래 문제와 가장 닮은 유형을 앞에 둠
const STOPW=new Set('which what this that these the for are does how and with from into its has have can give gives when major most best true molecule compound structure starting product organic many one two'.split(' ')),tok=s=>new Set((String(s).toLowerCase().replace(/[₀-₉\d]+/g,'').match(/[a-zδαβσπ]{3,}/g)||[]).map(x=>x.replace(/s$/,'')).filter(x=>!STOPW.has(x))),likeF=(q,k)=>{const A=tok(q.question);let b=0;const T1=new Set;for(const o of VBL[VF[k][1]-1]?.[k]||[]){const t=tpl(o.q);if(T1.has(t))continue;T1.add(t);const B=tok(o.q);let n=0;for(const x of A)if(B.has(x))n++;b=Math.max(b,n/Math.max(1,A.size+B.size-n)+(o.t===q.type?.15:0))}return b};
const vSeen=k=>new Set((G.vr[k]?.[3]||'').split(',').filter(Boolean)),vRun=k=>G.vr[k]?.[2]||0,vNum=k=>vSeen(k).size;
const vMiss=k=>new Set((G.vr[k]?.[4]||'').split(',').filter(Boolean)),vWeak=k=>{const r=G.vr[k];return!!r&&r[0]>=3&&r[2]<3&&r[1]/r[0]<.75};
function vMark(k,i,ok){const r=G.vr[k]??=[0,0,0,''];r[0]++;if(ok)r[1]++;r[2]=ok?r[2]+1:0;const s=vSeen(k),m=vMiss(k);s.add(String(i));ok?m.delete(String(i)):m.add(String(i));r[3]=[...s].join(',');if(m.size||r[4])r[4]=[...m].join(',')}
const toV=(k,i,t)=>{const o=VBL[VF[k][1]-1][k][i],a=famTop(k,t),q=toQ(a,{...o,k:o.e.join(' '),c:famCard(k,a)});delete q.qid;q.vid=o.id;if(!q.hint&&o.e.length>1&&!(o.t==='number'&&o.e[0].match(/\d+(\.\d+)?/g)?.includes(String(o.a))))q.hint=o.e[0];const g=o.t==='number'&&!/How many|percent| ee\?/.test(o.q)&&(FNEG[k]??=VBL[VF[k][1]-1][k].some(x=>x.a<0));return{topic:a,q:{...mix(q),vk:k,vi:i,step:o.s-1,sg:g}}};
// 가까운 유형부터, 안 풀어 본 것과 같은 꼴의 물음을 먼저 고름
const famsOf=(q,t)=>{const F=q.vk?[q.vk]:[...new Set([...(q.bk?Object.keys(VSR).filter(k=>vsLike(k,q.bk)):[]),...(q.v||[])])];if(F.length)return F.slice(0,3);const A=famsAt(t,q.card);return(A.length?shuffle(A):shuffle(famsAt(t))).slice(0,2)};
function varPick(q,t,F,n=4){const out=[],got=new Set,kinds={},take=(k,m)=>{const L=VBL[VF[k][1]-1]?.[k];if(!L)return;const sn=vSeen(k),s=(q.step??2)+1;
    const Z=L.map((o,i)=>({o,i,w:(sn.has(String(i))?40:0)+(o.t===q.type?0:5)+Math.abs(o.s-s)*2+Math.random()*4})).filter(({o,i})=>!got.has(k+i)&&!(q.vk===k&&q.vi===i)&&!(o.q===q.question&&(o.m||'')===(q.smiles||q.code||'')&&(!o.rx||o.rx.join()===(q.scheme||[]).join()))).sort((a,b)=>a.w-b.w).slice(0,60);for(const x of Z)x.t=x.o.t+tpl(x.o.q);
    for(let r=0;r<m;r++){let b=null,bw=1e9;for(const x of Z){if(got.has(k+x.i))continue;const w=x.w+(kinds[x.t]||0)*9;if(w<bw){bw=w;b=x}}if(!b)break;got.add(k+b.i);kinds[b.t]=(kinds[b.t]||0)+1;out.push([k,b.i])}};
  const E=F.filter(k=>VBL[VF[k][1]-1]?.[k]?.length);E.forEach((k,j)=>take(k,j?1:n-E.length+1));for(const k of E)if(out.length<n)take(k,n-out.length);
  return out.slice(0,n).map(([k,i])=>toV(k,i,t)).sort((a,b)=>a.q.step-b.q.step)}
async function startVar(q,t){const v=S,from=S?.kind==='var'?S.from:S;let L;dir=1;try{const F=famsOf(q,t);await famLoad(F);L=varPick(q,t,[...F].sort((a,b)=>vsLike(b,q.bk)-vsLike(a,q.bk)||likeF(q,b)-likeF(q,a)))}catch{if(S===v){const n=$('#note');n.textContent=NOQ;n.hidden=false;setTimeout(notice,3000)}return}if(S!==v||!L.length)return;$('.sheet')?.remove();S=fresh('review',{title:'변형 문제',kind:'var',from,vq:[q,t],queue:L});load()}
// 수업과 실력 올리기에서 틀리면 똑같은 문제 대신 변형을 한 번 더 냄
const varNow=(q,t)=>{if(q.vk)return null;let F=(q.v||[]).filter(k=>famOpen(k)&&VBL[VF[k][1]-1]);if(!F.length&&q.kq&&q.card!=null)F=famsAt(t,q.card).filter(k=>VBL[VF[k][1]-1]);return F.length?varPick(q,t,F.sort((a,b)=>likeF(q,b)-likeF(q,a)).slice(0,1),1)[0]||null:null};
// 변형 고르기. 마지막으로 고른 조건은 G.vf에 남김. u 범위(null 배운 곳, 'all' 전체, 'p3' 부, 't14' 단원), F 유형, lv 난이도, ty 방식, st 어떤 것, n 문제 수
const VF0={u:null,F:null,lv:0,ty:0,st:0,n:10},VLV=['맞춤','쉬움','보통','어려움'],VTY=['모두','고르기','계산','그리기','짚기'],VST=['모두','안 푼 것','틀린 것','약한 유형'],VN=[5,10,20,40],vfNow=()=>({...VF0,...G.vf});
const vUnits=u=>u==null||u==='all'?[0,N]:u[0]==='p'?U[+u.slice(1)].slice(2,4):[+u.slice(1),+u.slice(1)+1],vIn=u=>{const K=Object.keys(VF);if(u==null)return K.filter(k=>famOpen(k));const[a,b]=vUnits(u);return K.filter(k=>VF[k][2].some(([x])=>x>a&&x<=b))},
  vTop=(k,u)=>{const[a,b]=vUnits(u),L=VF[k][2].filter(([x])=>x>a&&x<=b);return((L.find(([x,c])=>cardSeen(x-1,c))||L[0]||VF[k][2][0])[0])-1},vScope=u=>u==null?'배운 단원 모두':u==='all'?`${N}단원 모두`:u[0]==='p'?uName(U[+u.slice(1)]):`${+u.slice(1)+1}단원 ${T[+u.slice(1)][0]}`;
// 조건에 맞는 문제 [유형, 번호, 난이도]. 문제 파일을 받지 않고 유형표만으로 셈
function vPool(f){const P=[];for(const k of f.F?.length?f.F:vIn(f.u)){if(f.st===3&&!vWeak(k))continue;const c=VF[k][4],no=f.st===1&&vSeen(k),ms=f.st===2&&vMiss(k);for(let i=0;i<c.length;i++){const x=c.charCodeAt(i)-65,s=(x>>2)+1;if(f.lv&&(s<3?1:s-1>3?3:s-1)!==f.lv||f.ty&&(x&3)+1!==f.ty||no&&no.has(String(i))||ms&&!ms.has(String(i)))continue;P.push([k,i,s])}}return P}
// 푸는 동안 난이도가 따라옴. 둘 이어 맞히면 한 단계 위, 틀리면 같은 유형의 더 쉬운 문제를 한 번 더
async function vGo(f,title='변형 골라 풀기'){dir=1;const v=V,by={},cap0=vPool(f);for(const x of cap0)(by[x[0]]??=[]).push(x);const w=k=>{const r=G.vr[k];return(r?r[1]/r[0]*50+Math.min(20,r[0]):25)+Math.random()*30},n=Math.min(f.n,cap0.length),K=[];let c=0;if(!n)return;
  for(const[k]of Object.keys(by).map(k=>[k,w(k)]).sort((a,b)=>a[1]-b[1])){if(K.length>=Math.max(4,Math.ceil(n/2))&&c>=n)break;K.push(k);c+=by[k].length}
  try{await famLoad(K)}catch{v.qErr=NOQ;if(V===v&&!S)render();return}if(V!==v)return;const r=K.reduce((a,k)=>[a[0]+(G.vr[k]?.[0]||0),a[1]+(G.vr[k]?.[1]||0)],[0,0]);
  S=fresh('review',{title,kind:'drill',kd:'var',vf:f,vp:{P:K.flatMap(k=>by[k]),n,lv:r[0]<6?2:r[1]/r[0]>.85?4:r[1]/r[0]>.7?3:2,up:0,used:new Set,last:[],ct:{}}});S.queue.push(nextV(S));load()}
function nextV(s,g){const p=s.vp,q0=s.log.at(-1)?.q,un=p.P.filter(x=>!p.used.has(x[0]+'.'+x[1])),A=un.length?un:p.P,tp=(k,i)=>tpl(VBL[VF[k][1]-1][k][i].q);let ag=0,L=A;
  if(g){p.up=g.ok?Math.max(0,p.up)+1:-1;if(p.up>=2&&p.lv<5){p.lv++;p.up=0}else if(!g.ok&&p.lv>1)p.lv--;if(!g.ok&&q0?.vk&&!s.slot.ag){const M=A.filter(x=>x[0]===q0.vk&&x[2]<=q0.step+1);if(M.length){L=M;ag=1}}}
  const sc=x=>Math.abs(x[2]-(ag?q0.step:p.lv))*8+(ag?0:(p.last.includes(x[0])?14:0)+(p.ct[x[0]]||0)*4)+(vSeen(x[0]).has(String(x[1]))?5:0)+(p.last.t===tp(x[0],x[1])?7:0)+Math.random()*4,o=L.map(x=>[x,sc(x)]).sort((a,b)=>a[1]-b[1])[0][0],[k,i]=o;
  p.used.add(k+'.'+i);p.ct[k]=(p.ct[k]||0)+1;const t=tp(k,i);p.last=[k,p.last[0]].filter(Boolean);p.last.t=t;return{...toV(k,i,vTop(k,s.vf.u)),ag}}
const famRun=(k,t)=>vGo({...VF0,u:t==null?null:'t'+t,F:[k]},VF[k][0]),varMix=t=>vGo({...VF0,u:t==null?null:'t'+t},'변형 섞어 풀기');
const vDone=F=>F.filter(k=>vRun(k)>=3).length;
const vSet=o=>{G.vf={...vfNow(),...o};save();dir=0;render()};
function vPickU(){const f=vfNow(),row=(u,b,r,on=1)=>h('button.item'+(f.u===u?'.now':''),{'aria-pressed':String(f.u===u),on:()=>{shut();vSet({u,F:null})}},h('span',null,h('b.cut',{rich:b})),h('span.small.nw',null,r)),n=u=>vIn(u).length+'유형',box=h('div.list.vpk'),
  part=i=>{const u=U[i],on=T.slice(u[2],u[3]).some((_,j)=>vIn('t'+(u[2]+j)).some(k=>famOpen(k,u[2]+j)));return h('button.item',{'aria-expanded':'false',on:e=>{const b=e.currentTarget,x=b.nextElementSibling;x.hidden=!x.hidden;b.setAttribute('aria-expanded',String(!x.hidden));if(!x.hidden)b.scrollIntoView({block:'start',behavior:calmQ.matches?'auto':'smooth'})}},h('span',null,h('b',null,uName(u))),h('span.small.nw',null,on?`${u[2]+1}~${u[3]}단원`:'아직 안 배움'),h('i.go1.dn',{html:ICO('m6 9 6 6 6-6')}))};
  box.append(row(null,'배운 단원 모두',n(null)),row('all',`${N}단원 모두`,n('all')),...U.flatMap((u,i)=>[part(i),h('div.vsub',{hidden:true},row('p'+i,'이 부 모두',n('p'+i)),T.slice(u[2],u[3]).map((x,j)=>row('t'+(u[2]+j),`${u[2]+j+1}단원 ${x[0]}`,n('t'+(u[2]+j)))))]));const shut=drawer('어느 단원에서 낼까요',box);$('.sheet')?.classList.add('tall')}
function vPickF(){const f=vfNow(),K=vIn(f.u),on=new Set(f.F||[]),go=h('button.go',{on:()=>{shut();vSet({F:on.size&&on.size<K.length?[...on]:null})}}),up=()=>{go.textContent=on.size&&on.size<K.length?`${on.size}개 유형만 풀기`:'모든 유형 풀기'},L=h('div.list.vpk',null,K.map(k=>{const b=h('button.item',{role:'checkbox','aria-checked':String(on.has(k)),on:()=>{on.has(k)?on.delete(k):on.add(k);b.setAttribute('aria-checked',String(on.has(k)));up()}},h('i.ckb',{html:ICO('m5 12 5 5 9-10')}),h('span',null,h('b.cut',{rich:VF[k][0]})),h('span.small.nw',null,vWeak(k)?'약함':vRun(k)>=3?'익힘':`${vNum(k)} / ${VF[k][3]}`));return b}));
  up();const shut=drawer('어떤 유형을 낼까요',L,h('div.nav.stk',null,go));$('.sheet')?.classList.add('tall')}
function VPick(){const f=vfNow(),n=vPool(f).length,sg=(t,k,L,v=L.map((_,i)=>i))=>h('div.setr.vsr',{role:'group','aria-label':t},h('b',null,t),h('div.segc',null,L.map((x,i)=>h('button'+(f[k]===v[i]?'.on':''),{'aria-pressed':String(f[k]===v[i]),on:()=>vSet({[k]:v[i]})},String(x))))),
    big=f.u!=null&&f.u!=='all',row=(t,b,on)=>h('button.item.vrow1',{disabled:!on,on},h('span.small.vl',null,t),h('span',null,h('b.cut',{rich:b})),on&&GOI());
  return h('section.pad.grow.vpg',null,V.qErr&&h('p.small',{role:'alert'},V.qErr),h('div.list',null,row('단원',vScope(f.u),vPickU),row('유형',f.F?.length?f.F.length===1?VF[f.F[0]][0]:`${VF[f.F[0]][0]} 외 ${f.F.length-1}개`:big?'모두':'단원을 고르면 고를 수 있어요',big?vPickF:null)),
    h('div.vsg',null,sg('난이도','lv',VLV),sg('방식','ty',VTY),sg('문제','st',VST),sg('개수','n',VN,VN)),
    h('div.nav.vgo',null,h('p.small',{role:'status'},n?`조건에 맞는 문제 ${n.toLocaleString()}개`:f.u==null&&!vIn(null).length?'수업을 하나 끝내거나 단원을 직접 골라 주세요':f.st===2?'틀린 변형이 없어요':f.st===3?'약한 유형이 없어요. 유형마다 세 문제 넘게 풀면 가려져요':'조건에 맞는 문제가 없어요. 하나만 넓혀 보세요'),btn(`${Math.min(f.n,n)||f.n}문제 풀기`,()=>vGo(f),'go',{disabled:!n})))}
function PVar(){if(V.tab!=='unit')return[subBar('ex','유형별 문제'),pickS(2),VPick()];
  const t=V.vt,F=famsAt(t).sort((a,b)=>famOpen(b,t)-famOpen(a,t));
  return[bar(h('button.back',{on:()=>{dir=-1;V={tab:'unit',t:V.t,sg:1};render()}},chev(),h('span.cut',null,'변형 문제')),h('span.small.nw',{rich:chName(t)})),h('section.pad.grow.sc',null,V.qErr&&h('p.small',{role:'alert'},V.qErr),famRows(F,t)),
    h('div.pad.stkb',null,h('div.nav',null,btn('섞어서 풀기',()=>varMix(t),'go')))]}
// ───────── 풀이: 번호 붙은 짧은 줄 한 장. 다른 보기의 까닭은 접어 둠 ─────────
const optFace=(o,i)=>o.s?h('div.mol',{draw:[o.s,48]}):h('b',{rich:o.ko||o.text});
// 문제의 모양마다 선생님이 먼저 보는 곳
const HOWS=[[q=>q.scheme&&q.scheme.at(-1)==='?'||q.type==='draw'&&q.start&&q.rx,'출발 물질에서 전자가 풍부한 곳과 부족한 곳을 먼저 찾아요. 그다음 시약이 무엇을 붙이거나 제거하는지 보고, 바뀌는 자리만 고쳐요. 나머지 뼈대는 그대로 두세요.'],
[q=>q.scheme?.[1]==='?','왼쪽과 오른쪽을 나란히 놓고 달라진 곳만 봐요. 없어진 결합과 새로 생긴 결합, 늘거나 준 탄소 수를 말로 적으면 시약이 좁혀져요.'],
[q=>q.scheme?.[0]==='?','생성물에서 새로 생긴 결합을 지우고 시약이 붙인 것을 제거해 봐요. 남는 모습이 출발 물질이에요. 거꾸로 온 뒤에는 앞으로 한 번 돌려 확인해요.'],
[q=>q.type==='order','목표에서 거꾸로 한 단계씩 생각해요. 마지막에 생긴 작용기가 무엇인지 보고, 그것을 만드는 시약을 맨 뒤에 놓아요.'],
[q=>q.spec||/NMR|IR |M\+|mass spec/i.test(q.question),'분자식이 있으면 불포화도부터 세요. IR로 작용기를 정하고, NMR은 신호 수, 자리, 넓이, 갈라짐 순서로 읽은 뒤 단서를 모두 만족하는지 확인해요.'],
[q=>/\bR or S\b|configuration|\bE or Z\b/i.test(q.question),'순위부터 매겨요. 바로 붙은 원자의 원자 번호가 큰 쪽이 높고, 같으면 한 칸 더 나가 견줘요. 방향은 순위를 다 매긴 뒤에 읽어요.'],
[q=>/IUPAC|name of/i.test(q.question),'접미사를 정하는 작용기를 먼저 찾고, 그것이 든 가장 긴 사슬을 골라요. 번호는 작용기가 작은 쪽부터, 치환기는 알파벳 순서로 적어요.'],
[q=>q.type==='draw'&&!q.start,'이름이나 조건을 조각으로 나눠요. 뼈대를 먼저 그리고 번호를 매긴 뒤 치환기를 달아요. 끝으로 탄소마다 결합이 4개인지 세어 봐요.'],
[q=>/acid|pKa|basic|base\b/i.test(q.question),'H⁺가 떨어진 뒤나 붙은 뒤의 모습을 그려 봐요. 전하가 전기음성도가 큰 원자에 있거나 공명으로 비편재화될수록 안정하고, 그쪽이 더 잘 일어나요.'],
[q=>q.type==='rank','견줄 성질 하나를 정하고 양 끝부터 골라요. 가장 센 것과 가장 약한 것을 먼저 놓으면 가운데가 쉬워져요.'],
[q=>/^How many/i.test(q.question),'무엇을 세는지 먼저 밝히고, 그림에 숨은 C와 H까지 눈에 보이게 적은 뒤 세요. 대칭이면 같은 것끼리 묶어요.']],
howTo=q=>q.nm!=null?NMD[q.nm][4]:HOWS.find(([f])=>{try{return f(q)}catch{return false}})?.[1];
function solve(q,t,alt){const l0=later;later=[];const fig0=q.nm!=null?h('div.nma.mid2',null,h('div.mol',{draw:[nmFig([q.target||q.smiles||q.options?.[q.answer]?.s,0,0,0,q.nf,0,0,q.nc],1),110]}),h('b.en',{lang:'en'},q.name)):q.type==='draw'?h('div',null,rgtOf(q),h('div.solf'+(q.start?'':'.one'),null,q.start&&h('div.mol',{draw:['~'+q.start,56]}),q.start&&h('i.arw',{html:ICO('M4 12h15M14 7l5 5-5 5')}),h('div.mol',{draw:['~'+q.target,56]}))):null,st=(q.st?.length?q.st:String(q.solution||'').split(/(?<=[요다]\.)\s+/)).filter(Boolean),bad=(q.options||[]).filter(o=>!o.ok&&o.why);
  const more=h('div.whyl',{hidden:!alt},bad.map(o=>h('div'+(o.s?'.sd':''),null,optFace(o),h('span',{richc:o.why})))),tg=!alt&&bad.length>0&&h('button.link.whyb',{'aria-expanded':'false',on:e=>{more.hidden=!more.hidden;const b=e.currentTarget;b.setAttribute('aria-expanded',String(!more.hidden));b.firstChild.textContent=more.hidden?'다른 보기는 왜 아닐까요':'접기';if(!more.hidden){more.querySelectorAll('.mol').forEach(m=>fig(m,m._d[0],m._d[1],{big:true}));more.scrollIntoView({block:'nearest'})}}},h('span',null,'다른 보기는 왜 아닐까요'));
  const c=q.card!=null&&C[t]?.[q.card],how=[howTo(q),q.hint&&!/…$/.test(q.hint)?q.hint:''].filter(Boolean).join(' ');
  drawer('풀이',!q.kq&&[h('h2.sec.s1',null,'무엇을 묻나요'),h('p',{richc:q.ko})],how&&[h('h2.sec.s1',null,'이렇게 생각해요'),h('p',{richc:how})],h('h2.sec.s1',null,'풀이'),fig0,q.nm!=null?nmParts([0,0,0,st,0,0,0,q.nc,q.nk]):h('ol.sol',null,st.map(x=>h('li',{richc:x}))),matOf(q,t).map(([n,x])=>[h('h2.sec.s1',{rich:n}),x]),c?.p&&[h('h2.sec.s1',null,'기억할 것'),reader(c.p,true)],tg,more);const run=later;later=l0;for(const f of run)f()}
