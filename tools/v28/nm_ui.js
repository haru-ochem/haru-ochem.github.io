// ───────── 이름과 구조: 이름을 보고 그리고, 그림을 보고 이름을 씀 ─────────
// 기록 G.nm[이름]: 1 그리기, 2 이름 쓰기를 맞힘. G.nr[이름|1 또는 2]: 틀린 것 [맞힌 횟수, 다시 볼 날]
const NMI=k=>NMD[k][7],nmBit=(n,b)=>((G.nm?.[n]||0)&b)>0,nmDone=(k,b)=>NMI(k).reduce((a,x)=>a+(nmBit(x[1],b)?1:0),0),nmAll=()=>NMD.reduce((a,_,k)=>a+nmDone(k,1)+nmDone(k,2),0),nmSum=NMD.reduce((a,s)=>a+s[7].length*2,0),
  nmFig=(x,c)=>'~'+x[0]+'!'+(x[4]?'n'+x[4]:'')+(c&&x[7]?'!'+x[7].split(';').map(a=>a+'=').join(';'):'');
// 열 개씩 한 묶음. 넷이 안 되는 끝은 앞 묶음에 붙임
const NMS=NMD.map(D=>{const n=D[7].length,m=Math.max(1,Math.floor(n/10)+(n%10>3?1:0));return Array.from({length:m},(_,j)=>[j*10,j===m-1?n:j*10+10])}),
  nmSet=(k,b,j)=>{const[a,z]=NMS[k][j];return NMI(k).slice(a,z).reduce((s,x)=>s+(nmBit(x[1],b)?1:0),0)},nmFull=(k,b,j)=>nmSet(k,b,j)===NMS[k][j][1]-NMS[k][j][0],nmAt=(k,b)=>{const j=NMS[k].findIndex((_,j)=>!nmFull(k,b,j));return j<0?0:j};
// 다음 할 것: 단계마다 첫 묶음의 그리기와 이름 쓰기를 마치면 다음 단계로. 모두 돌면 덜 푼 묶음부터
const nmNext=()=>{for(let r=0;r<40;r++)for(let k=0;k<NMD.length;k++)if(r<NMS[k].length)for(const b of[1,2])if(!nmFull(k,b,r))return[k,b,r];return[0,1,0]};
// 틀린 것 모음
const nmWrong=()=>{const N=nmPos();return Object.entries(G.nr||{}).map(([n,v])=>{const i=n.lastIndexOf('|'),p=N.get(n.slice(0,i));return p&&{k:p[0],i:p[1],b:+n.slice(i+1),n:v[0],due:v[1]}}).filter(Boolean).sort((a,b)=>a.due<b.due?-1:a.due>b.due?1:a.k-b.k||a.i-b.i)};
let NMP=null;const nmPos=()=>NMP??=new Map(NMD.flatMap((D,k)=>D[7].map((x,i)=>[x[1],[k,i]])));
function nmMark(q,ok,re){const b=q.type==='name'?2:1,w=q.name+'|'+b,R=G.nr??={};if(ok)(G.nm??={})[q.name]=(G.nm[q.name]||0)|b;if(re)return;if(!ok)R[w]=[0,day(1)];else if(R[w]){if(R[w][0]>0)delete R[w];else R[w]=[1,day(3)]}}
// 한 문제. b 1 그리기, 2 이름 쓰기. 앞뒤(E, Z)를 가리거나 그림판에 다 안 들어가는 것은 그림에서 고름
function nmQ(k,i,b){const D=NMD[k],x=D[7][i],o={nm:k,name:x[1],al:x[2],st:x[3],nf:x[4],nc:x[7]||'',nk:x[8]||'',hint:x[3][0],terms:[],solution:x[3].join(' ')},t=D[3];
  if(b===2)return{topic:t,q:{...o,type:'name',question:'What is the name of this molecule?',ko:'이 분자의 이름을 영어로 적어 보세요.',smiles:x[0]}};
  if(!x[5]&&!x[6])return{topic:t,q:{...o,type:'draw',question:`Draw ${x[1]}.`,ko:`${x[1]}의 구조를 그려 보세요.`,target:x[0]}};
  const cn=s=>(s.match(/Cl|Br|[CNOSFI]/g)||[]).length,P=D[7].filter(y=>y!==x&&y[1]!==x[6]?.[1]).sort((a,c)=>Math.abs(cn(a[0])-cn(x[0]))-Math.abs(cn(c[0])-cn(x[0]))).slice(0,6),W=[...(x[6]?[x[6]]:[]),...shuffle(P)].slice(0,3);
  return{topic:t,q:mix({...o,type:'choice',question:`Which structure is ${x[1]}?`,ko:`${x[1]}의 구조는 어느 것일까요?`,options:[{text:'',ko:'',s:x[0],ok:true},...W.map(y=>({text:'',ko:'',s:y[0],why:`고른 것은 ${y[1]}${nmE(y[1])}.`,ok:false}))]})}}
function nmGo(title,L,nr){if(!L.length)return;dir=1;S=fresh('review',{title,kind:'drill',kd:'nm',nr,queue:L.map(([k,i,b])=>nmQ(k,i,b))});load()}
// 묶음 풀기: 안 푼 것부터 차례로. 다 푼 묶음은 순서를 섞어 처음부터
function nmRun(k,b,j,all){const[a,z]=NMS[k][j],I=Array.from({length:z-a},(_,n)=>a+n),u=I.filter(i=>!nmBit(NMI(k)[i][1],b)),full=all||!u.length;nmGo(NMD[k][1],(full?shuffle(I):u).map(i=>[k,i,b]),{k,b,j})}
const nmOne=(k,i,b)=>nmGo(NMD[k][1],[[k,i,b]],{one:1,k,b}),nmMiss=()=>{const W=nmWrong(),d=W.filter(w=>w.due<=day());nmGo('틀린 이름과 구조',(d.length?d:W).slice(0,10).map(w=>[w.k,w.i,w.b]),{miss:1})},
  nmMix=()=>{const L=NMD.flatMap((D,k)=>D[7].flatMap((x,i)=>[1,2].filter(b=>nmBit(x[1],b)).map(b=>[k,i,b])));nmGo('이름과 구조',shuffle(L).slice(0,10),{mix:1})};
const NMB=b=>b===1?'그리기':'이름 쓰기';
// 결과에서 이어 갈 것
function nmMore(r){if(!r||r.one)return['목록으로',()=>{S=null;dir=-1;render()}];if(r.mix)return['계속하기',nmMix];if(r.miss){const n=nmWrong().filter(w=>w.due<=day()).length;return n?[`남은 ${n}개 풀기`,nmMiss]:null}
  const{k,b,j}=r,n=NMS[k][j][1]-NMS[k][j][0]-nmSet(k,b,j);if(n)return[`남은 ${n}개 풀기`,()=>nmRun(k,b,j)];if(b===1&&!nmFull(k,2,j))return['이름 쓰기로',()=>nmRun(k,2,j)];if(j<NMS[k].length-1)return[`${j+2}묶음으로`,()=>nmRun(k,1,j+1)];if(k<NMD.length-1)return['다음 단계로',()=>{S=null;dir=1;V={tab:'ex',p:'nm',k:k+1,seg:0};render()}];return null}
const nmView=(k,seg,st)=>()=>{dir=1;V={tab:'ex',p:'nm',k,seg,st};render()},nmDot=()=>h('i.nmk',{html:ICO('m5 12 5 5 9-10')});
// 이름을 조각으로 풀어 보여 줌. 점의 색은 그림의 색과 같음
const nmParts=x=>h('ul.nmu',null,x[3].map((s,n)=>{const j=s.indexOf(': '),c=(x[8]||'')[n];return h('li'+(j>0?'':'.w'),null,j>0&&h('b',{lang:'en'},x[7]&&c&&c!=='-'&&h('i.nd.'+c),s.slice(0,j)),h('span',{rich:j>0?s.slice(j+2):s}))}));
const nmFull1=(x,sz)=>[h('div.mol',{draw:[nmFig(x,1),sz]}),h('b.en',{lang:'en'},x[1]),x[2].length>0&&h('p.small',null,'이렇게도 써요: ',h('span',{lang:'en'},x[2].slice(0,3).join(', '))),nmParts(x)];
function nmSheet(k,i){const x=NMI(k)[i],cl=f=>()=>{$('.sheet')?.remove();f()};drawer(NMD[k][1],h('div.nmx.sh',null,nmFull1(x,120),h('div.nav',null,btn(x[5]||x[6]?'그림 고르기':'그려 보기',cl(()=>nmOne(k,i,1)),'alt eq'),btn('이름 써 보기',cl(()=>nmOne(k,i,2)),'alt eq'))));const m=$('.sheet .nmx>.mol');if(m)fig(m,m._d[0],m._d[1],{big:true});fit()}
// 분자 찾기: 이름의 앞부분이 맞는 것부터
function nmFind0(t){const z=nmN(t);if(z.length<2)return[];const A=[],B=[];NMD.forEach((D,k)=>D[7].forEach((x,i)=>{const L=[x[1],...x[2]].map(nmN);if(L.some(n=>n===z))A.unshift([k,i]);else if(L.some(n=>n.startsWith(z)))A.push([k,i]);else if(L.some(n=>n.includes(z)))B.push([k,i])}));return[...A,...B]}
function PNm(){if(V.k!=null)return NmStage(V.k);if(V.w)return NmMissP();const[nk,nb,nj]=nmNext(),n=nmAll(),W=nmWrong(),d=W.filter(w=>w.due<=day()).length,gi=NMG.findIndex(([,L])=>L.includes(NMD[nk][0])),op=V.u??gi,out=h('div'),
    list=()=>h('div.list.tcl',null,NMG.map(([g,L],u)=>{const K=L.map(key=>NMD.findIndex(x=>x[0]===key)),a=K.reduce((s,k)=>s+nmDone(k,1)+nmDone(k,2),0),m=K.reduce((s,k)=>s+NMI(k).length*2,0);
      return[h('button.item.tcp'+(u===gi?'.now':''),{'aria-expanded':String(u===op),on:()=>{dir=0;V.u=u===op?-1:u;render()}},h('span',null,h('b',{rich:g})),h('span.small.nw',null,a?`${a<m?Math.min(99,Math.max(1,Math.round(a/m*100))):100}%`:`${L.length}단계`),h('i.go1.dn',{html:ICO('m6 9 6 6 6-6')})),
        u===op&&h('div.tcs',null,K.map(k=>{const D=NMD[k],p=nmDone(k,1)+nmDone(k,2),q=D[7].length*2;return h('button.item',{on:nmView(k,p?(nmDone(k,1)<D[7].length?1:2):0)},h('i.num'+(p===q?'.d':k===nk?'.c':''),null,String(k+1)),h('span',null,h('b',{rich:D[1]}),h('span.small',{rich:D[2]})),h('span.small.nw',null,p?`${p} / ${q}`:`${D[7].length}개`))}))]})),
    show=()=>{const t=(V.f||'').trim();if(!t){out.replaceChildren(list());return}const L=nmFind0(t);out.replaceChildren(L.length?h('div.list',null,L.slice(0,30).map(([k,i])=>{const x=NMI(k)[i];return h('button.item.nmf1',{on:()=>nmSheet(k,i)},h('div.mol'),h('span',null,h('b.en',{lang:'en'},x[1]),h('span.small',{rich:NMD[k][1]})))}),L.length>30&&h('p.small.pv',null,`${L.length}개 가운데 30개예요. 이름을 더 적어 보세요.`)):h('p.pv',null,t.length<2?'두 글자부터 찾아요.':'찾는 이름이 없어요. 철자를 다시 보세요.'));out.querySelectorAll('.nmf1 .mol').forEach((m,n)=>fig(m,'~'+NMI(L[n][0])[L[n][1]][0]+'!',40));fit()};
  const inp=h('input',{id:'nmq',type:'search',lang:'en',autocomplete:'off',autocapitalize:'off',spellcheck:'false',placeholder:'영어 이름으로 분자 찾기','aria-label':'분자 찾기',value:V.f||'',oninput:e=>{V.f=e.target.value;show()}});if(V.f)later.push(show);else show();
  return[subBar('ex','이름과 구조',h('span.small',null,`${n.toLocaleString()} / ${nmSum.toLocaleString()}`)),h('section.pad.grow.sc.nmh',null,
    h('div.mixc.nmc',null,h('h2',{rich:`${nk+1}단계 ${NMD[nk][1]}`}),h('p',null,`${nj+1}묶음, ${NMB(nb)}`),h('div.nav',null,btn('규칙',nmView(nk,0),'alt'),btn(nmSet(nk,nb,nj)?'이어서 풀기':'풀기',()=>nmRun(nk,nb,nj),'white'))),
    (W.length>0||n>9)&&h('div.list.nm2',null,W.length>0&&ROW1(IC.back,'틀린 것',d?`오늘 ${d}개`:`${W.length}개`,()=>{dir=1;V={tab:'ex',p:'nm',w:1};render()}),n>9&&ROW1(IC.swap,'맞힌 것 섞어 풀기','10문제',nmMix)),inp,out)]}
// 틀린 것 모음: 맞히면 3일 뒤에 한 번 더, 또 맞히면 빠짐
function NmMissP(){const W=nmWrong(),d=W.filter(w=>w.due<=day()).length;return[subBar('ex','틀린 이름과 구조',h('span.small',null,`${W.length}개`),{p:'nm'}),h('section.pad.grow.sc.nms',null,W.length?[h('p.goalp',null,'맞히면 3일 뒤에 한 번 더 나오고, 또 맞히면 여기에서 빠져요.'),h('div.list',null,W.slice(0,60).map(w=>{const x=NMI(w.k)[w.i];return h('button.item.nmf1',{on:()=>nmOne(w.k,w.i,w.b)},w.b===2?h('div.mol',{draw:['~'+x[0],40]}):h('i.nmd',{html:ICO('M4 20l1-4L16 5l3 3L8 19zM14 7l3 3')}),h('span',null,w.b===2?h('b',null,'이름 쓰기'):h('b.en',{lang:'en'},x[1]),h('span.small',{rich:NMD[w.k][1]})),h('span.small.nw',null,w.due<=day()?'오늘':w.due.slice(5).replace('-','/')))})),h('div.stkb',null,h('div.nav',null,btn(d?`오늘 볼 ${Math.min(10,d)}개 풀기`:`${Math.min(10,W.length)}개 미리 풀기`,nmMiss)))]:h('p.pv',null,'틀린 것이 없어요. 틀리면 여기에 모여요.'))]}
function NmStage(k){const D=NMD[k],g=V.seg||0,L=D[7],pick0=!!L[0][6],n=g?nmDone(k,g):0,at=g?nmAt(k,g):0,op=V.st??at;
  const tabs=STRIP(['규칙',pick0?'그림 고르기':'그리기','이름 쓰기'],g,i=>{V={tab:'ex',p:'nm',k,seg:i}}),bar1=subBar('ex',D[1],h('span.small',null,g?`${n} / ${L.length}`:`${k+1}단계`),{p:'nm'});
  if(!g)return[bar1,tabs,h('section.pad.grow.sc.nms',null,h('ol.nmr',null,D[5].map((x,i)=>h('li',null,h('i.num',null,String(i+1)),h('span',null,x.split('*').map((y,i)=>y&&h(i%2?'b':'span',{rich:y})))))),h('h2.sec',null,'이렇게 읽어요'),D[6].map(i=>h('div.nmx',null,nmFull1(L[i],112))),h('div.stkb',null,h('div.nav',null,btn(pick0?'그림 고르기 시작':'그리기 시작',nmView(k,1),'go'))))];
  if(V.st==null&&at>0)later.push(()=>{const m=$('.mid'),b=m?.querySelector('.tcp[aria-expanded=true]');if(b&&m.scrollHeight>m.clientHeight+8)m.scrollTop=Math.max(0,b.offsetTop-m.offsetTop-64)});
  const doneAll=n===L.length,cell=i=>{const x=L[i],d=nmBit(x[1],g),w=!!G.nr?.[x[1]+'|'+g],on=()=>d&&!w?nmSheet(k,i):nmOne(k,i,g);return g===1?h('button.item.nmi',{on},h('span',null,h('b.en',{lang:'en'},x[1])),w?h('span.small.late',null,'틀림'):d?nmDot():GOI()):h('button'+(w?'.w':d?'.d':''),{'aria-label':d?x[1]:`${i+1}번 분자의 이름 쓰기`,on},h('div.mol',{draw:['~'+x[0],60]}),w?h('span.small.late',null,'틀림'):d&&h('span.small.cut',{lang:'en'},x[1]))};
  return[bar1,tabs,h('section.pad.grow.sc.nms',null,h('div.list.tcl',null,NMS[k].map(([a,z],j)=>{const c=nmSet(k,g,j),m=z-a;return[h('button.item.tcp',{'aria-expanded':String(j===op),on:()=>{dir=0;V.st=j===op?-1:j;render()}},h('i.num'+(c===m?'.d':j===at&&!doneAll?'.c':''),null,String(j+1)),h('span',null,h('b',null,`${j+1}묶음`)),h('span.small.nw',null,`${c} / ${m}`),h('i.go1.dn',{html:ICO('m6 9 6 6 6-6')})),
      j===op&&h('div.tcs',null,h('div.'+(g===1?'list':'mgrid.nmg'),null,Array.from({length:m},(_,i)=>cell(a+i))),c===m&&h('div.nav',null,btn('순서 섞어 다시 풀기',()=>nmRun(k,g,j,1),'alt eq')))]})),
    h('div.stkb',null,h('div.nav',null,btn(doneAll?'전체에서 10개 섞어 풀기':`${at+1}묶음 ${nmSet(k,g,at)?'이어서 풀기':'풀기'}`,()=>doneAll?nmGo(D[1],shuffle(L.map((_,i)=>[k,i,g])).slice(0,10),{one:1,k,b:g}):nmRun(k,g,at),'go'))))]}
