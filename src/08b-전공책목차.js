// ───────── 전공책 문제: 장을 고르고 주제를 고르면 바로 시작 ─────────
// 화면은 둘뿐(장 목록, 주제 목록). 변형은 문제를 푼 자리에서 '비슷한 문제 더'로 받음
const BKC={},bkGet=ch=>BKC[ch]??=Promise.all(bkKeys(ch).map(t=>getQb(t).then(A=>A.filter(o=>o.bk&&+o.bk.split('-')[0]===ch).map(o=>({t,o,no:bkNo(o.bk)[0],sb:bkNo(o.bk)[1]}))))).then(L=>BKC[ch].L=L.flat().sort((a,b)=>a.no-b.no||(a.sb<b.sb?-1:1))).catch(e=>{delete BKC[ch];throw e});
const xOpen=x=>okQ(x.t,x.o)&&cardSeen(x.t,x.o.c),xGot=x=>(G.qb[x.t]||{})[(x.o.s-1)+x.o.id];
// 한 장의 문제를 주제로 묶음. 셋이 안 되는 주제는 '그 밖의 문제'로. 차례는 책의 번호 차례
const REST='그 밖의 문제',bkGrp=ch=>{const M={};for(const x of BKC[ch].L)(M[C[x.t][x.o.c].h]??=[]).push(x);const R=[],A=[];for(const k in M)M[k].length<3||k==='문제에 나오는 말'?R.push(...M[k]):A.push([k,M[k]]);const mid=X=>X[X.length>>1].no;A.sort((a,b)=>mid(a[1])-mid(b[1]));if(R.length)A.push([REST,R.sort((a,b)=>a.no-b.no)]);return A};
// 골라 둔 문제로 시작. X 문제, s 이어 풀 때 쓸 자리 {ch,g 주제|n 다음 번호|all}. 안 풀었거나 틀린 것만 번호 차례로 10개, 다 풀었으면 처음부터
function bkRun(X,title,s){const op=X.filter(xOpen);if(!op.length)return 0;const Q=(s.n!=null?op.slice(0,10):(L=>(L.length?L:op).slice(0,10))(op.filter(x=>xGot(x)!==1)));dir=1;G.bk=day();G.bkc=s.ch;save();
  S=fresh('review',{title,kind:'drill',kd:'bk',ch:s.ch,bs:{...s,last:Q.at(-1).no},bv:{tab:'ex',p:'book',ch:s.ch},queue:Q.map(x=>({topic:x.t,q:{...mix(toQ(x.t,x.o)),step:x.o.s-1}}))});load();return 1}
const bkTitle=(ch,g)=>`${ch}장 ${g}`,left1=X=>X.some(x=>xOpen(x)&&xGot(x)!==1);
// 계속하기: 같은 주제에 남은 것, 다 풀었으면 다음 주제. 번호로 왔으면 그다음 번호부터
function bkNext(s){const{ch,g,n,all,last}=s.bs,back=()=>{S=null;dir=1;V={...s.bv};render()};if(!BKC[ch]?.L)return back();if(n!=null){const X=BKC[ch].L.filter(x=>x.no>last);return bkRun(X,s.title,{ch,n:last+1})||back()}if(all)return bkRun(BKC[ch].L,s.title,{ch,all})||back();
  const A=bkGrp(ch),i=A.findIndex(a=>a[0]===g),k=[...A.slice(i),...A.slice(0,Math.max(0,i))].find(a=>left1(a[1]));k?bkRun(k[1],bkTitle(ch,k[0]),{ch,g:k[0]}):back()}
const FINDI='M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500 20 20',findB=()=>icoB(FINDI,'번호, 쪽수, 개념으로 찾기',()=>{dir=1;V={tab:'ex',p:'find',from:{...V}};render()});
const mergeNo=(a,b)=>a===b?`${a}번`:`${a}~${b}번`,mergeP=(ch,a,b)=>{const p=BKP[ch],x=p[a-1],y=p[Math.min(b,p.length)-1];return x==null?'':x===y||y==null?`${x}쪽`:`${x}~${y}쪽`};
const bkFirst=ch=>Math.min(...bkKeys(ch))+1;
function PBook(){const v=V;if(!v.ch){const cur=bkOn(G.bkc)?G.bkc:+Object.keys(BKN).find(c=>bkOn(c))||0,box=h('div.list.toc1',null,BKT.map((t,i)=>{const c=i+1,on=bkOn(c),d=on?bkDone(c):0;return h('button.item'+(c===cur?'.now':''),{disabled:!on,on:()=>{dir=1;V={tab:'ex',p:'book',ch:c};render()}},h('i.no',null,String(c)),h('span',null,h('b.cut',null,t)),!on?h('span.small.nw',null,`${bkFirst(c)}단원부터`):d?h('span.small.nw',null,`${d} / ${bkAll(c)}`):null)}));
    later.push(()=>{const b=box.querySelector('.now'),m=b?.closest('.mid');if(b&&v.y==null&&cur>5)m.scrollTop=b.offsetTop-m.clientHeight/3;v.y=1});return[subBar('ex','전공책 문제',findB()),h('section.pad.grow.sc',null,box)]}
  const ch=v.ch,L=BKC[ch]?.L,top=subBar('ex',`${ch}장 ${BKT[ch-1]}`,null,{p:'book'});if(G.bkc!==ch&&bkOn(ch)){G.bkc=ch;save()}
  if(!L){if(!v.qErr)bkGet(ch).then(()=>{if(V===v&&!S)render()}).catch(()=>{v.qErr=NOQ;if(V===v&&!S)render()});return[top,h('section.pad.grow',null,h('p.small',{role:'status'},v.qErr||'주제를 펼치고 있어요'),v.qErr&&h('div.nav',null,btn('다시 받기',()=>{delete v.qErr;render()},'alt')))]}
  const A=bkGrp(ch),R=A.map(([g,X])=>({g,X,o:X.filter(xOpen),d:X.filter(x=>xGot(x)===1).length})),on=R.filter(r=>r.o.length),off=R.filter(r=>!r.o.length);
  return[top,h('section.pad.grow.sc',null,h('div.list',null,on.map(r=>h('button.item',{on:()=>bkRun(r.X,bkTitle(ch,r.g),{ch,g:r.g})},h('span',null,h('b.cut',{rich:r.g})),r.d>=r.o.length?h('i.okm',{'aria-label':'다 풀었음',html:ICO(IC.ck)}):h('span.small.nw',null,r.d?`${r.d} / ${r.o.length}`:`${r.o.length}문제`))),off.map(r=>h('button.item',{disabled:true},h('span',null,h('b.cut',{rich:r.g})),h('span.small.nw',null,`${Math.min(...r.X.map(x=>x.t))+1}단원부터`))))),
    h('div.pad.stkb',null,h('div.nav',null,btn('이 장 전체 풀기',()=>bkRun(L,`${ch}장`,{ch,all:1}),'go',{disabled:!on.length})))]}
// 번호나 쪽수로 바로 시작. 아직 안 배운 번호면 언제 열리는지 알려 줌
async function goNo(ch,a,b,v,put){try{await bkGet(ch)}catch{v.msg=NOQ;return put()}if(V!==v||S)return;const X=BKC[ch].L.filter(x=>x.no>=a&&x.no<=b);if(!X.length)v.msg=`${ch}장 ${mergeNo(a,b)}은 이 앱에 없는 문제예요.`;else if(!X.some(xOpen))v.msg=`${ch}장 ${mergeNo(a,b)}은 ${Math.min(...X.map(x=>x.t))+1}단원을 배우면 열려요.`;else return bkRun(BKC[ch].L.filter(x=>x.no>=a),`${ch}장 ${a}번부터`,{ch,n:a});put()}
// 찾기: 8-25, 225쪽, 개념 이름. 누르면 그 자리에서 바로 시작
const FX=t=>String(t).toLowerCase().replace(/[*_\s·,()\-–]/g,'').replace(/[₀-₉]/g,x=>'₀₁₂₃₄₅₆₇₈₉'.indexOf(x));
function findSpots(q,v,put){const R=[],z=FX(q),add=(b,s,f)=>{if(R.length<12)R.push([b,s,f])},okC=c=>BKN[c]!=null,toCh=c=>()=>{dir=1;V={tab:'ex',p:'book',ch:c};render()},chS=c=>bkOn(c)?add(`${c}장 ${BKT[c-1]}`,'주제 고르기',toCh(c)):add(`${c}장 ${BKT[c-1]}`,`${bkFirst(c)}단원부터`,null);let m;if(!q.trim())return R;
  if(m=q.match(/^\s*(\d+)\s*(?:장|-|\.|\s)\s*(\d+)\s*번?\s*$/)){const c=+m[1],a=+m[2];if(okC(c)&&a>=1&&a<=BKP[c].length)add(`${c}장 ${a}번부터`,`${BKT[c-1]} · ${mergeP(c,a,a)}`,()=>goNo(c,a,a,v,put))}
  if(m=q.match(/^\s*(\d+)\s*(쪽|장|p|P|페이지)?\s*$/)){const n=+m[1],k=m[2];if((!k||k==='장')&&okC(n))chS(n);if(k!=='장')for(const c in BKP){const I=BKP[c].map((p,i)=>p===n?i+1:0).filter(Boolean);if(I.length)add(`${n}쪽`,`${c}장 ${mergeNo(I[0],I.at(-1))}`,()=>goNo(+c,I[0],I.at(-1),v,put))}}
  if(z.length>1&&!/^\d+$/.test(z)){BKT.forEach((x,i)=>FX(x).includes(z)&&chS(i+1));const go=(F,u,t)=>{const O=F.filter(k=>famOpen(k));return O.length?()=>vGo({...VF0,u,F:O},t):null},sub=(F,t)=>F.some(k=>famOpen(k))?`${F.reduce((a,k)=>a+VF[k][3],0)}문제`:`${t+1}단원부터`,M={},sn=new Set;
    for(const k in VF)if(FX(VF[k][0]).includes(z))(M[VF[k][0]]??=[]).push(k);for(const n in M){sn.add(n);const F=M[n];add(n,sub(F,Math.min(...F.map(k=>VF[k][2][0][0]-1))),go(F,null,n))}
    T.forEach((x,t)=>seqOf(t).forEach(c=>{const y=C[t][c],F=famsAt(t,c);if(F.length&&!sn.has(y.h)&&(FX(y.h).includes(z)||FX(y.e||'').includes(z))){sn.add(y.h);add(y.h,sub(F,t),go(F,'t'+t,y.h))}}))}
  return R}
function PFind(){const v=V,out=h('div.list.fnd',{role:'status'}),put=()=>{const q=v.q||'',R=findSpots(q,v,put);out.replaceChildren(...(v.msg||v.qErr?[h('p.small',{role:'alert'},v.msg||v.qErr)]:[]),...(R.length?R.map(([b,s,to])=>h('button.item',{disabled:!to,on:()=>{v.msg=v.qErr=null;to()}},h('span',null,h('b.cut',{rich:b}),h('span.small.cut',{rich:s})),to&&GOI())):[h('p.small',null,q.trim()?'찾는 곳이 없어요. 장-번호, 쪽수, 개념 이름으로 적어 보세요.':'이렇게 찾아요'),...(q.trim()?[]:[['8-25','8장 25번부터'],['225쪽','그 쪽의 문제'],['epoxide','개념과 유형']].map(([a,b])=>h('button.item',{on:()=>{v.q=a;inp.value=a;put()}},h('span',null,h('b',null,a)),h('span.small.nw',null,b))))]))},
    inp=h('input.fin',{id:'find',type:'search',enterKeyHint:'search',autocomplete:'off',placeholder:'장-번호, 쪽수, 개념','aria-label':'번호, 쪽수, 개념으로 찾기',value:v.q||'',oninput:e=>{v.msg=v.qErr=null;v.q=e.target.value;put()},onkeydown:e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();out.querySelector('button')?.click()}}});
  put();later.push(()=>{if(!v.q)inp.focus({preventScroll:true})});return[bar(h('button.back',{on:()=>{dir=-1;V=v.from||{tab:'ex',p:'book'};render()}},chev(),'찾기')),h('section.pad.grow.sc',null,inp,out)]}
// 문제에 적힌 출처를 누르면: 같은 원리의 문제, 그 장의 주제 목록
function srcSheet(q,t,gr){const b=/^(\d+)-/.exec(q.bk||vsOf(q.vk,q.vi)||''),L=[],row=(a,s,on)=>L.push(h('button.item',{on:()=>{$('.sheet')?.remove();S.sheet=false;on()}},h('span',null,h('b',null,a),h('span.small',null,s)),GOI()));if(gr&&S.kind!=='var')row('비슷한 문제 더','네 문제를 풀고 이 문제로 돌아와요',()=>startVar(q,t));
  if(b)row(`${b[1]}장의 다른 주제`,'지금 풀던 묶음은 여기서 끝나요',()=>{S=null;dir=1;V={tab:'ex',p:'book',ch:+b[1]};render()});drawer(bkRef(q.bk||vsOf(q.vk,q.vi),q.vk?1:0),h('div.list',null,L))}
