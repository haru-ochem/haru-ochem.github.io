// ───────── 원하는 곳에서 받기: 전공책 번호판, 개념, 찾기 ─────────
// 어디서 고르든 아래 띠는 같음: 고른 곳, 문제 수, 원서·섞어서·변형 단추
const BKC={},bkGet=ch=>BKC[ch]??=Promise.all(bkKeys(ch).map(t=>getQb(t).then(A=>A.filter(o=>o.bk&&+o.bk.split('-')[0]===ch).map(o=>({t,o,no:bkNo(o.bk)[0],sb:bkNo(o.bk)[1]}))))).then(L=>BKC[ch].L=L.flat().sort((a,b)=>a.no-b.no||(a.sb<b.sb?-1:1))).catch(e=>{delete BKC[ch];throw e});
const xOpen=x=>okQ(x.t,x.o)&&cardSeen(x.t,x.o.c),xGot=x=>(G.qb[x.t]||{})[(x.o.s-1)+x.o.id];
// 번호마다 바탕이 같은 변형 [유형, 차례]
const VNO={},vByNo=ch=>VNO[ch]??=(()=>{const R={};for(const k in VSR){const x=VSR[k],L=(Array.isArray(x)?[x[0],...Object.keys(x[1])]:[x]).filter(b=>b&&b.startsWith(ch+'-'));if(!L.length||!VF[k])continue;for(let i=0;i<VF[k][3];i++){const b=vsOf(k,i);if(b.startsWith(ch+'-'))(R[parseInt(b.split('-')[1])]??=[]).push([k,i])}}return R})();
// 고른 원서 문제와 이어진 변형: 그 번호에서 만든 것이 먼저, 모자라면 같은 원리의 것
function vPoolOf(X,ch,nos){const P=[],on=new Set,add=(k,i,w)=>{if(on.has(k+i)||!famOpen(k))return;on.add(k+i);P.push([k,i,w])};if(ch)for(const n of nos)for(const[k,i]of vByNo(ch)[n]||[])add(k,i,0);
  for(const k of new Set(X.flatMap(x=>x.o.v||[])))if(VF[k])for(let i=0;i<VF[k][3];i++)add(k,i,1);return P}
const TAKE=[5,10,20],takeN=()=>TAKE.includes(G.bkn)?G.bkn:10;
// m: 0 섞어서, 1 원서만, 2 변형만. X 원서 문제, P 변형 후보
async function take(sp){dir=1;const v=V,{X,P,m,n,title}=sp,op=X.filter(xOpen),nb=m===2?0:m===1?n:Math.ceil(n/2),Q=[],used=new Set;
  // 안 풀었거나 틀린 것부터 고르고, 내는 차례는 책의 번호 차례
  const B=op.map((x,i)=>[x,xGot(x)===1?1:0,i]).sort((a,b)=>a[1]-b[1]||a[2]-b[2]).slice(0,nb).sort((a,b)=>a[2]-b[2]).map(([x])=>({topic:x.t,q:{...mix(toQ(x.t,x.o)),step:x.o.s-1}}));
  try{if(m===1)Q.push(...B);else{const by={};for(const x of shuffle(P))(by[x[0]]??=[]).push(x);const K=Object.keys(by).sort((a,b)=>by[a][0][2]-by[b][0][2]||vNum(a)/VF[a][3]-vNum(b)/VF[b][3]),need=n-(m===0?B.length:0),W=[];
      for(const k of K){const sn=vSeen(k);by[k].sort((a,b)=>a[2]-b[2]||sn.has(String(a[1]))-sn.has(String(b[1])))}
      for(let r=0;W.length<need&&r<need;r++)for(const k of K)if(by[k][r]&&W.length<need)W.push(by[k][r]);
      await famLoad([...new Set(W.map(x=>x[0]))]);const U1=W.map(([k,i])=>toV(k,i,sp.t??vTop(k,null))).sort((a,b)=>a.q.step-b.q.step);
      // 섞어서: 원서 문제 다음에 같은 원리의 변형
      if(m===0){const left=[...U1];for(const b of B){Q.push(b);const f=new Set(b.q.v||[]),i=left.findIndex(u=>f.has(u.q.vk)||vsLike(u.q.vk,b.q.bk));if(i>=0)Q.push(left.splice(i,1)[0])}Q.push(...left)}else Q.push(...U1)}
  }catch{v.qErr=NOQ;if(V===v&&!S)render();return}
  if(V!==v||S&&S.stage!=='result'||!Q.length)return;G.bk=day();save();const vv={...v};delete vv.qErr;S=fresh('review',{title,kind:'drill',kd:'bk',ch:sp.ch,bm:m,bv:vv,queue:Q});load()}
// 풀고 나서 이어 받기: 원서면 다음 번호들, 개념이면 같은 자리의 안 푼 것
function takeNext(s){const v=s.bv;S=null;V={...v};if(v.p==='book'&&v.sel&&s.bm!==2){const L=BKC[v.ch]?.L||[],[a,b]=v.sel,left=L.filter(x=>x.no>=a&&x.no<=b&&xOpen(x)&&xGot(x)!==1);if(!left.length||s.queue.length<takeN()){const nx=[...new Set(L.filter(x=>x.no>b&&xOpen(x)).map(x=>x.no))].slice(0,Math.max(5,b-a+1));if(nx.length){V.sel=[nx[0],nx.at(-1)];V.pg=null}}}dir=1;render();document.querySelectorAll('.tk3 button')[[1,0,2][s.bm]]?.click()}
const FINDI='M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500 20 20',findB=()=>icoB(FINDI,'번호, 쪽수, 개념으로 찾기',()=>{dir=1;V={tab:'ex',p:'find',from:{...V}};render()});
// 가로로 미는 번호 줄. 고른 번호가 가운데로 옴
const NSTR=(n,cur,on,name,go)=>{const box=h('div.nstr',{role:'tablist','aria-label':name},[...Array(n)].map((_,i)=>h('button'+(on(i+1)?'':'.l'),{role:'tab','aria-selected':String(i+1===cur),'aria-label':`${i+1}${name}`,on:()=>{if(i+1===cur)return;dir=0;go(i+1);render()}},String(i+1))));later.push(()=>{const b=box.querySelector('[aria-selected=true]');if(b)box.scrollLeft=b.offsetLeft-box.clientWidth/2+b.offsetWidth/2});return box};
// 아래 띠. d 고른 곳 이름, x 한 줄 설명, X 원서, P 변형, go(m)
function takeBar(d,x,X,P,go,lock){const n=takeN(),a=Math.min(n,X.filter(xOpen).length),b=Math.min(n,P.length),c=a&&b?Math.min(n,Math.min(Math.ceil(n/2),a)+b):0;
  return h('div.pad.stkb.tkb',null,h('div.tkd',null,h('span',null,h('b.cut',{rich:d}),x&&h('span.small.cut',{rich:x})),(a>0||b>0)&&h('button.link.tkn',{'aria-label':`한 번에 ${n}문제. 누르면 바뀜`,on:()=>{G.bkn=TAKE[(TAKE.indexOf(n)+1)%3];save();render()}},`${n}문제씩`)),
    !a&&!b?h('div.nav',null,btn(lock?`${lock.t+1}단원 수업으로 가기`:'번호를 골라 주세요',()=>lock&&openCh(lock.t),'alt',{disabled:!lock})):h('div.nav.tk3',null,btn(a?`원서 ${a}`:'원서',()=>go(1),'go',{disabled:!a}),btn(c?`섞어서 ${c}`:'섞어서',()=>go(0),'alt',{disabled:!c}),btn(b?`변형 ${b}`:'변형',()=>go(2),'alt',{disabled:!b})))}
const mergeNo=(a,b)=>a===b?`${a}번`:`${a}~${b}번`,mergeP=(ch,a,b)=>{const p=BKP[ch],x=p[a-1],y=p[Math.min(b,p.length)-1];return x==null?'':x===y||y==null?`${x}쪽`:`${x}~${y}쪽`};
// 전공책 번호판: 장을 고르고, 번호를 누르거나 밀어서 여러 개를 고름
function PBook(){const ch=V.ch??=BKN[G.bkc]?G.bkc:+Object.keys(BKN).find(c=>bkOn(c))||1;if(G.bkc!==ch){G.bkc=ch;save()}const v=V,L=BKC[ch]?.L,top=[subBar('ex','문제 모음',findB()),pickS(0),NSTR(31,ch,bkOn,'장',c=>{V={tab:'ex',p:'book',ch:c}})];
  if(!L){if(!v.qErr)bkGet(ch).then(()=>{if(V===v&&!S)render()}).catch(()=>{v.qErr=NOQ;if(V===v&&!S)render()});return[...top,h('section.pad.grow',null,h('h1.h.bkh',null,`${ch}장 ${BKT[ch-1]}`),h('p.small',{role:'status'},v.qErr||'번호를 펼치고 있어요'),v.qErr&&h('div.nav',null,btn('다시 받기',()=>{delete v.qErr;render()},'alt')))]}
  const max=Math.max(BKP[ch].length,L.at(-1)?.no||0),H=innerHeight,per=6*(H<700?4:H<800?5:6),By={};for(const x of L)(By[x.no]??=[]).push(x);const VN0=vByNo(ch),has=n=>!!By[n]||!!VN0[n]?.length,openN=n=>By[n]?.some(xOpen)||VN0[n]?.some(([k])=>famOpen(k));
  // 고르지 않았으면 이어서 풀 다섯 번호를 미리 골라 둠
  if(!v.sel){const N1=[...Array(max).keys()].map(i=>i+1).filter(n=>By[n]?.some(xOpen)),i=N1.findIndex(n=>By[n].some(x=>xOpen(x)&&xGot(x)!==1)),R=N1.slice(Math.max(0,i),Math.max(0,i)+5);v.sel=R.length?[R[0],R.at(-1)]:null;v.auto=1}
  const pgs=Math.ceil(max/per);if(v.pg==null)v.pg=v.sel?Math.floor((v.sel[0]-1)/per):0;const pg=Math.min(v.pg,pgs),sel=v.sel,IN=sel?[...Array(sel[1]-sel[0]+1).keys()].map(i=>i+sel[0]):[],X=IN.flatMap(n=>By[n]||[]),P=vPoolOf(X.filter(xOpen),ch,IN),
    d1=X.filter(x=>xGot(x)===1).length,first=X[0],lock=X.length?X.map(x=>x.t).sort((a,b)=>a-b).find(t=>!learned(t)):Math.min(...bkKeys(ch)),
    cell=n=>{const A=By[n]||[],op=openN(n),got=A.length>0&&A.every(x=>xGot(x)===1),bad=A.some(x=>xGot(x)===0);return h('button.bn'+(!has(n)?'.n':!op?'.l':got?'.d':bad?'.x':''),{'data-n':n,disabled:!has(n),'aria-pressed':String(!!sel&&n>=sel[0]&&n<=sel[1]),'aria-label':`${n}번${got?', 맞힘':bad?', 틀림':!op?', 아직 안 배움':''}`},String(n))},
    grid=h('div.bgr',{role:'group','aria-label':`${ch}장 문제 번호. 누르거나 밀어서 고르기`},[...Array(per)].map((_,i)=>pg*per+i+1).filter(n=>n<=max).map(cell));
  // 누르면 하나, 민 만큼 여러 개. 미는 동안에는 색만 바꾸고 손을 떼면 아래 띠를 새로 셈
  let a=null,s0=null;const at=e=>+document.elementFromPoint(e.clientX,e.clientY)?.closest?.('.bgr .bn')?.dataset.n||0,paint=()=>{for(const b of grid.children){const n=+b.dataset.n;b.setAttribute('aria-pressed',String(n>=v.sel[0]&&n<=v.sel[1]))}},pickN=(x,y)=>{v.sel=[Math.min(x,y),Math.max(x,y)];v.auto=0};
  grid.onpointerdown=e=>{const n=at(e);if(!n||a!=null||e.button)return;a=n;s0=v.sel;pickN(n,n);paint();try{grid.setPointerCapture(e.pointerId)}catch{}};
  grid.onpointermove=e=>{if(a==null)return;const n=at(e);if(!n)return;const o=String(v.sel);pickN(a,n);if(String(v.sel)!==o){paint();try{navigator.vibrate?.(4)}catch{}}};
  grid.onpointerup=()=>{if(a==null)return;a=null;if(IN.length===1&&!v.auto&&String(s0)===String(v.sel))v.sel=null;still=1;render()};grid.onpointercancel=()=>{if(a==null)return;a=null;v.sel=s0;paint()};
  grid.onclick=e=>{const n=+e.target.closest?.('.bn')?.dataset.n;if(n&&!e.detail){pickN(n,n);still=1;render()}};
  const O=(VCH[ch]||[]).filter(k=>famOpen(k)),vt=pg===pgs,go=m=>take({X,P,m,n:takeN(),ch,title:`${ch}장 ${sel?mergeNo(...sel):''}`});
  return[...top,h('section.pad.grow'+(vt?'.sc':'.bks'),null,v.qErr&&h('p.small',{role:'alert'},v.qErr),h('div.bkh',null,h('h1.h.cut',null,BKT[ch-1]),h('span.small.nw',null,`${bkDone(ch)} / ${bkAll(ch)}`)),
    STRIP([...[...Array(pgs)].map((_,i)=>`${i*per+1}~${Math.min(max,(i+1)*per)}`),'변형 유형'],pg,i=>{v.pg=i;v.sel??=null},'.bkt'),vt?[O.length>0&&famRows(O,null),O.length<VCH[ch].length&&h('p.small',null,`${O.length?'나머지 ':''}${VCH[ch].length-O.length}개 유형은 단원을 배우면 열려요.`)]:grid),
    !vt&&takeBar(sel?`${v.auto?'이어서 ':''}${mergeNo(...sel)}`:'번호를 누르거나 밀어서 골라요',sel?[mergeP(ch,...sel),X.length===1||sel[0]===sel[1]&&first?first.o.ko:X.length?(k=>k?`원서 ${X.length-k}문제, 배우면 ${k}개 더`:`원서 ${X.length}문제 중 ${d1}개 맞힘`)(X.filter(x=>!xOpen(x)).length):'이 번호는 변형으로만 있어요'].filter(Boolean).join(' · '):'',X,P,go,X.some(xOpen)||P.length?null:lock!=null&&isFinite(lock)?{t:lock}:null)]}
// 개념으로 고르기: 단원 번호 줄과 개념 목록. 여러 개를 함께 고를 수 있음
function PTopic(){const t=V.t??=Math.max(0,nowCh()),v=V,A=window.QBD?.[t],top=[subBar('ex','문제 모음',findB()),pickS(1),NSTR(N,t+1,n=>learned(n-1)||LES[n-1].some((_,i)=>lesDone(n-1,i)),'단원',n=>{V={tab:'ex',p:'topic',t:n-1}})];
  if(!A||!QB[t]){if(!v.qErr)getQb(t).then(()=>{if(V===v&&!S)render()}).catch(()=>{v.qErr=NOQ;if(V===v&&!S)render()});return[...top,h('section.pad.grow',null,h('h1.h.bkh',{rich:T[t][0]}),h('p.small',{role:'status'},v.qErr||'개념을 펼치고 있어요'),v.qErr&&h('div.nav',null,btn('다시 받기',()=>{delete v.qErr;render()},'alt')))]}
  const B=A.filter(o=>o.bk).map(o=>({t,o,no:0})),cs=seqOf(t).filter(c=>B.some(x=>x.o.c===c)||famsAt(t,c).length),seen=cs.filter(c=>cardSeen(t,c));v.sel??=[];const sel=v.sel.filter(c=>seen.includes(c)),use=sel.length?sel:seen,
    pv=c=>famsAt(t,c).filter(k=>famOpen(k,t)).flatMap(k=>[...Array(VF[k][3]).keys()].map(i=>[k,i,0])),X=B.filter(x=>use.includes(x.o.c)),seenK=new Set,P=use.flatMap(pv).filter(x=>!seenK.has(x[0]+x[1])&&seenK.add(x[0]+x[1]));
  return[...top,h('section.pad.grow.sc',null,v.qErr&&h('p.small',{role:'alert'},v.qErr),h('div.bkh',null,h('h1.h.cut',{rich:T[t][0]}),sel.length>0&&h('button.link',{on:()=>{v.sel=[];still=1;render()}},'고르기 지우기')),
    h('div.list.tpl',null,cs.map(c=>{const on=seen.includes(c),s=sel.includes(c),nb=B.filter(x=>x.o.c===c).length,nv=famsAt(t,c).reduce((a,k)=>a+VF[k][3],0);return h('button.item'+(s?'.on':''),{role:'checkbox','aria-checked':String(s),disabled:!on,on:()=>{v.sel=s?sel.filter(x=>x!==c):[...sel,c];still=1;render()}},h('i.ckb',{html:s?ICO(IC.ck):''}),h('span',null,h('b.cut',{rich:C[t][c].h})),on?h('span.small.nw',null,`원서 ${nb} · 변형 ${nv}`):LOCK())}))),
    takeBar(sel.length===1?C[t][sel[0]].h:sel.length?`개념 ${sel.length}개`:seen.length?'배운 개념 모두':`${t+1}단원`,sel.length||seen.length?`원서 ${X.length} · 변형 ${P.length}`:'수업을 하나 끝내면 열려요',X,P,m=>take({X,P,m,n:takeN(),t,title:sel.length===1?C[t][sel[0]].h:T[t][0]}),seen.length?null:{t})]}
// 찾기: 8-25, 225쪽, 개념 이름. 누르면 그 자리가 골라진 채로 열림
const FX=t=>String(t).toLowerCase().replace(/[*_\s·,()\-–]/g,'').replace(/[₀-₉]/g,x=>'₀₁₂₃₄₅₆₇₈₉'.indexOf(x));
function findSpots(q){const R=[],z=FX(q),bk=(ch,a,b=a)=>({tab:'ex',p:'book',ch,sel:[a,b],auto:0}),add=(b,s,v)=>{if(R.length<12)R.push([b,s,v])},okC=c=>BKN[c]!=null;let m;if(!q.trim())return R;
  if(m=q.match(/^\s*(\d+)\s*(?:장|-|\.|\s)\s*(\d+)\s*(?:[~\-]\s*(\d+))?\s*번?\s*$/)){const[,c,a,b]=m.map(Number);if(okC(c)&&a>=1&&a<=BKP[c].length){const e=b>a?Math.min(b,BKP[c].length):a;add(`${c}장 ${mergeNo(a,e)}`,`${BKT[c-1]} · ${mergeP(c,a,e)}`,bk(c,a,e))}}
  if(m=q.match(/^\s*(\d+)\s*(쪽|장|단원|p|P|페이지)?\s*$/)){const n=+m[1],k=m[2];if((!k||k==='장')&&okC(n))add(`${n}장 ${BKT[n-1]}`,'원서 번호판',{tab:'ex',p:'book',ch:n});if(!k||/쪽|p|페/i.test(k))for(const c in BKP){const I=BKP[c].map((p,i)=>p===n?i+1:0).filter(Boolean);if(I.length)add(`${n}쪽`,`${c}장 ${mergeNo(I[0],I.at(-1))}`,bk(+c,I[0],I.at(-1)))}if((!k||k==='단원')&&n>=1&&n<=N)add(`${n}단원 ${T[n-1][0]}`,'개념으로 고르기',{tab:'ex',p:'topic',t:n-1})}
  if(z.length>1&&!/^\d+$/.test(z)){BKT.forEach((x,i)=>FX(x).includes(z)&&add(`${i+1}장 ${x}`,'원서 번호판',{tab:'ex',p:'book',ch:i+1}));T.forEach((x,t)=>FX(x[0]).includes(z)&&add(`${t+1}단원 ${x[0]}`,'개념으로 고르기',{tab:'ex',p:'topic',t}));
    T.forEach((x,t)=>seqOf(t).forEach(c=>{if(C[t][c].h!=='문제에 나오는 말'&&(FX(C[t][c].h).includes(z)||FX(C[t][c].e||'').includes(z))&&(famsAt(t,c).length||c<C[t].length))add(C[t][c].h,`${t+1}단원 ${x[0]}`,{tab:'ex',p:'topic',t,sel:[c]})}));
    const sn=new Set;for(const k in VF)if(FX(VF[k][0]).includes(z)&&!sn.has(VF[k][0])){sn.add(VF[k][0]);const b=/^(\d+)-(\d+)/.exec(vsNo(k)),x=VF[k][2][0];add(VF[k][0],b?`${b[1]}장 ${b[2]}번과 변형`:`${x[0]}단원 변형`,b?bk(+b[1],+b[2]):{tab:'ex',p:'topic',t:x[0]-1,sel:[x[1]]})}}
  return R}
function PFind(){const v=V,out=h('div.list.fnd',{role:'status'}),put=()=>{const q=v.q||'',R=findSpots(q);out.replaceChildren(...(R.length?R.map(([b,s,to])=>h('button.item',{on:()=>{dir=1;V={...to};render()}},h('span',null,h('b.cut',{rich:b}),h('span.small.cut',{rich:s})),GOI())):[h('p.small',null,q.trim()?'찾는 곳이 없어요. 장-번호, 쪽수, 개념 이름으로 적어 보세요.':'이렇게 찾아요'),...(q.trim()?[]:[['8-25','8장 25번'],['8-25~30','여러 번호'],['225쪽','그 쪽의 문제'],['epoxide','개념과 유형']].map(([a,b])=>h('button.item',{on:()=>{v.q=a;inp.value=a;put()}},h('span',null,h('b',null,a)),h('span.small.nw',null,b))))]))},
    inp=h('input.fin',{id:'find',type:'search',enterKeyHint:'search',autocomplete:'off',placeholder:'장-번호, 쪽수, 개념','aria-label':'번호, 쪽수, 개념으로 찾기',value:v.q||'',oninput:e=>{v.q=e.target.value;put()},onkeydown:e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();out.querySelector('button')?.click()}}});
  put();later.push(()=>{if(!v.q)inp.focus({preventScroll:true})});return[bar(h('button.back',{on:()=>{dir=-1;V=v.from||{tab:'ex',p:'book'};render()}},chev(),'찾기')),h('section.pad.grow.sc',null,inp,out)]}
// 문제에 적힌 출처를 누르면: 같은 원리의 변형, 책의 그 자리
function srcSheet(q,t,gr){const b=/^(\d+)-(\d+)/.exec(q.bk||vsOf(q.vk,q.vi)||''),L=[];if(gr&&S.kind!=='var')L.push(h('button.item',{on:()=>{$('.sheet')?.remove();S.sheet=false;startVar(q,t)}},h('span',null,h('b',null,'이 문제의 변형 4개'),h('span.small',null,'풀고 나면 이 문제로 돌아와요')),GOI()));
  if(b)L.push(h('button.item',{on:()=>{$('.sheet')?.remove();S=null;dir=1;V={tab:'ex',p:'book',ch:+b[1],sel:[+b[2],+b[2]],auto:0};render()}},h('span',null,h('b',null,`${b[1]}장 ${b[2]}번 둘레로 가기`),h('span.small',null,'지금 풀던 묶음은 여기서 끝나요')),GOI()));drawer(bkRef(q.bk||vsOf(q.vk,q.vi),q.vk?1:0),h('div.list',null,L))}
