// ───────── 이름과 구조: 이름을 보고 그리고, 그림을 보고 이름을 씀 ─────────
// 기록 G.nm[이름]: 1 그리기, 2 이름 쓰기를 맞힘
const NMI=k=>NMD[k][7],nmBit=(n,b)=>((G.nm?.[n]||0)&b)>0,nmDone=(k,b)=>NMI(k).filter(x=>nmBit(x[1],b)).length,nmAll=()=>NMD.reduce((a,_,k)=>a+nmDone(k,1)+nmDone(k,2),0),nmSum=NMD.reduce((a,s)=>a+s[7].length*2,0),
  nmOn=k=>NMI(k).some(x=>G.nm?.[x[1]]),nmNext=()=>{const i=NMD.findIndex((_,k)=>nmDone(k,1)+nmDone(k,2)<Math.min(20,NMI(k).length));return i<0?0:i},nmFig=x=>'~'+x[0]+'!'+(x[4]?'n'+x[4]:'');
// 한 문제. b 1 그리기, 2 이름 쓰기. 앞뒤(E, Z)를 가리거나 그림판에 다 안 들어가는 것은 그림에서 고름
function nmQ(k,i,b){const D=NMD[k],x=D[7][i],o={nm:k,name:x[1],al:x[2],st:x[3],nf:x[4],hint:x[3][0],terms:[],solution:x[3].join(' ')},t=D[3];
  if(b===2)return{topic:t,q:{...o,type:'name',question:'What is the name of this molecule?',ko:'이 분자의 이름을 영어로 적어 보세요.',smiles:x[0]}};
  if(!x[5]&&!x[6])return{topic:t,q:{...o,type:'draw',question:`Draw ${x[1]}.`,ko:`${x[1]}의 구조를 그려 보세요.`,target:x[0]}};
  const cn=s=>(s.match(/Cl|Br|[CNOSFI]/g)||[]).length,P=D[7].filter(y=>y!==x&&y[1]!==x[6]?.[1]).sort((a,c)=>Math.abs(cn(a[0])-cn(x[0]))-Math.abs(cn(c[0])-cn(x[0]))).slice(0,6),W=[...(x[6]?[x[6]]:[]),...shuffle(P)].slice(0,3);
  return{topic:t,q:mix({...o,type:'choice',question:`Which structure is ${x[1]}?`,ko:`${x[1]}의 구조는 어느 것일까요?`,options:[{text:'',ko:'',s:x[0],ok:true},...W.map(y=>({text:'',ko:'',s:y[0],why:`고른 것은 ${y[1]}예요.`,ok:false}))]})}}
function nmRun(ks,b,one){dir=1;let Q;if(one!=null)Q=[nmQ(ks[0],one,b||1)];else{
    const L=ks.flatMap(k=>NMI(k).flatMap((x,i)=>(b?[b]:[1,2]).map(z=>({k,i,z,d:nmBit(x[1],z)})))),two=ks.length>1;
    const nw=L.filter(x=>!x.d),od=shuffle(L.filter(x=>x.d)),S0=two?shuffle(nw):nw;let P;
    if(b)P=[...S0,...od].slice(0,10);else{const A=S0.filter(x=>x.z===1),B=S0.filter(x=>x.z===2),oA=od.filter(x=>x.z===1),oB=od.filter(x=>x.z===2);P=[];for(let j=0;j<5;j++){const p=A.shift()||oA.shift(),q=B.shift()||oB.shift();if(p)P.push(p);if(q)P.push(q)}}
    Q=P.map(x=>nmQ(x.k,x.i,x.z))}
  if(!Q.length)return;S=fresh('review',{title:ks.length>1?'이름과 구조':NMD[ks[0]][1],kind:'drill',kd:'nm',nr:[ks,b,one!=null],queue:Q});load()}
const nmMix=()=>{const on=NMD.map((_,k)=>k).filter(nmOn);nmRun(on.length?on:[nmNext()],0)};
function PNm(){const go1=(k,seg)=>()=>{dir=1;V={tab:'ex',p:'nm',k,seg};render()};if(V.k!=null)return NmStage(V.k);const nx=nmNext(),n=nmAll();
  return[subBar('ex','이름과 구조',h('span.small',null,`${n} / ${nmSum.toLocaleString()}`)),h('section.pad.grow.sc.nmh',null,h('p.goalp',null,'이름을 보고 그리고, 그림을 보고 이름을 써요. 위에서부터 차례로 하면 돼요.'),
    NMG.map(([g,L])=>h('div.list',null,h('h2.sec',null,g),L.map(key=>{const k=NMD.findIndex(x=>x[0]===key),D=NMD[k],a=nmDone(k,1)+nmDone(k,2),m=D[7].length*2;return h('button.item'+(k===nx?'.now':''),{on:go1(k,a?1:0)},h('i.num'+(a===m?'.d':k===nx?'.c':''),null,String(k+1)),h('span',null,h('b',{rich:D[1]}),h('span.small',{rich:D[2]})),h('span.small.nw',null,`${a} / ${m}`))}))),
    h('div.stkb',null,h('div.nav',null,btn('섞어 풀기',nmMix,'alt',{disabled:!n}),btn(`${nx+1}단계 ${n?'이어서':'시작'}`,go1(nx,nmOn(nx)?1:0),'go'))))]}
function NmStage(k){const D=NMD[k],g=V.seg||0,L=D[7],pickB=k=>L[0][6],ok1=()=>h('i.nmk',{html:ICO('m5 12 5 5 9-10')});
  const body=g===0?[h('ul.sum.nmr',null,D[5].map(x=>h('li',null,h('span',null,x.split('*').map((y,i)=>y&&h(i%2?'b':'span',{rich:y})))))),h('h2.sec',null,'이렇게 읽어요'),D[6].map(i=>{const x=L[i];return h('div.nmx',null,h('div.mol',{draw:[nmFig(x),104]}),h('b.en',{lang:'en'},x[1]),h('ul',null,x[3].map(s=>{const j=s.indexOf(': ');return h('li',null,j>0&&h('b',{lang:'en'},s.slice(0,j)),h('span',{rich:j>0?s.slice(j+2):s}))})))}),
      h('div.stkb',null,h('div.nav',null,btn(pickB()?'이름 보고 찾기':'이름 보고 그리기',()=>nmRun([k],1),'alt eq'),btn('이름 쓰기',()=>nmRun([k],2),'go'))) ]
    :[g===1?h('div.list',null,L.map((x,i)=>{const d=nmBit(x[1],1);return h('button.item.nmi',{on:()=>nmRun([k],1,i)},h('span',null,h('b',{lang:'en'},x[1])),d?ok1():GOI())}))
      :h('div.mgrid.nmg',null,L.map((x,i)=>{const d=nmBit(x[1],2);return h('button'+(d?'.d':''),{'aria-label':d?x[1]:`${i+1}번 분자의 이름 쓰기`,on:()=>nmRun([k],2,i)},h('div.mol',{draw:['~'+x[0],56]}),d&&h('span.small.cut',{lang:'en'},x[1]))})),
      h('div.stkb',null,h('div.nav',null,btn(nmDone(k,g)===L.length?'처음부터 다시 풀기':`안 푼 것부터 ${Math.min(10,L.length)}개 풀기`,()=>nmRun([k],g),'go')))];
  return[subBar('ex',D[1],h('span.small',null,g?`${nmDone(k,g)} / ${L.length}`:`${k+1}단계`),{p:'nm'}),STRIP(['규칙',pickB()?'이름 → 찾기':'이름 → 그리기','그림 → 이름'],g,i=>{V={tab:'ex',p:'nm',k,seg:i}}),h('section.pad.grow.sc.nms',null,body)]}
// 적은 이름 채점: 띄어쓰기, 하이픈, 괄호, 대소문자는 보지 않음
const nmN=s=>String(s).toLowerCase().replace(/[‐-―−]/g,'-').trim().replace(/^ortho-?/,'o').replace(/^meta-?(?!l)/,'m').replace(/^para-?/,'p').replace(/\btert(iary)?-?/g,'tert').replace(/(^|[\s-])t-(?=but)/g,'$1tert').replace(/\bsec(ondary)?-?(?=but)/g,'sec').replace(/[\s\-,.()[\]'’]/g,''),nmD=s=>nmN(s).replace(/\d/g,''),nmS=s=>[...nmD(s)].sort().join(''),
  nmZ=s=>nmN(s).replace(/^(cis|trans|[ez])(?=\d|[a-z])/,''),lev=(a,b)=>{let p=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){const c=[i];for(let j=1;j<=b.length;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=c}return p[b.length]};
let NMX=null;const nmX=()=>{if(!NMX){NMX=new Map;for(const D of NMD)for(const x of D[7])for(const n of[x[1],...x[2],...(x[6]?[]:[])]){const z=nmN(n);if(!NMX.has(z))NMX.set(z,x)}for(const D of NMD)for(const x of D[7])if(x[6]&&!NMX.has(nmN(x[6][1])))NMX.set(nmN(x[6][1]),[x[6][0],x[6][1],[],[],''])}return NMX};
function nmChk(v,q){const A=[q.name,...q.al],z=nmN(v),is=f=>A.some(n=>f(n)===f(v));
  if(A.some(n=>nmN(n)===z)||A.some(n=>!/\bN-/.test(n)&&nmN(n)===nmN(v.replace(/(^|[\s-])n-(?=prop|but|pent|hex|hept|oct|non|dec)/gi,'$1'))))return{s:1,m:nmN(q.name)===z?'':`맞아요. ${q.name}라고도 해요.`};
  if(/^\(?[EZ]\)?-|^(cis|trans)-/i.test(q.name)&&A.some(n=>nmZ(n)===nmZ(v)))return{s:.5,m:nmZ(v)===z?'나머지는 맞아요. 이름 맨 앞에 (E)나 (Z)를 붙여야 해요.':'나머지는 맞아요. E와 Z를 다시 보세요. 두 탄소에서 순위가 높은 기가 같은 쪽이면 Z예요.'};
  const o=nmX().get(z);if(o&&o[0]!==q.smiles)return{s:is(nmD)?.5:0,m:`${v.trim()}는 다른 분자의 이름이에요. 적은 이름의 분자를 그리면 아래 그림이에요.`,o:o[0]};
  if(is(nmD))return{s:.5,m:/\d/.test(v)?'이름 조각은 모두 맞아요. 번호만 다시 세어 보세요. 반대쪽 끝에서도 세어 보고 작은 쪽을 고르세요.':'이름 조각은 모두 맞아요. 어느 탄소에 붙었는지 번호를 적어야 해요.'};
  const TK=s=>nmD(s).match(/methyl|ethyl|propyl|butyl|an(?=e|o|a|$)|en(?=e|o|a|$)|yn(?=e|o|$)|ol$|al$|one$/g)||[],SPL='거의 맞았어요. 철자를 한 글자씩 다시 보세요.';if(is(nmS)&&A.some(n=>nmS(n)===nmS(v)&&TK(v).length<TK(n).length))return{s:.5,m:SPL};
  if(is(nmS))return{s:.5,m:'조각은 모두 있는데 놓인 순서가 달라요. 치환기는 알파벳 순서로 적고 접미사는 맨 뒤에 와요.'};
  const nx=s=>nmD(s).replace(/tetra|tri|di/g,'');if(is(nx))return{s:.5,m:'같은 것이 몇 개인지 다시 보세요. 둘이면 di, 셋이면 tri, 넷이면 tetra를 붙여요.'};
  if(A.some(n=>{const a=nmD(n),b=nmD(v),t=TK(n),u=TK(v);return a.length>5&&lev(a,b)<=(a.length>9?2:1)&&u.every(x=>t.includes(x))&&t.every(x=>/yl$/.test(x)||u.includes(x))}))return{s:.5,m:SPL};
  // 빠진 조각을 이름은 알려 주지 않고 말로 짚어 줌
  const miss=q.st.find(s=>{const j=s.indexOf(': ');return j>0&&!z.includes(nmD(s.slice(0,j)))});return{s:0,m:miss?`이 부분을 다시 보세요. ${miss.slice(miss.indexOf(': ')+2)}`:'규칙을 하나씩 다시 맞춰 보세요.'}}
// 이름 쓰기: 숫자와 하이픈은 단추로도 넣음
function nameUI(sec,q,g){if(g){sec.append(h('div.nma',null,h('b.en',{lang:'en'},q.name),q.al.length>0&&h('p.small',null,'이렇게도 써요: ',h('span',{lang:'en'},q.al.slice(0,3).join(', ')))));if(q.oth)sec.append(h('div.row2.cmp',null,h('figure',null,h('div.mol',{draw:['~'+q.oth,72]}),h('figcaption',null,'적은 이름의 분자')),h('figure',null,h('div.mol',{draw:['~'+q.smiles,72]}),h('figcaption',null,'문제의 분자'))));return}
  const inp=h('input',{id:'nmi',type:'text',lang:'en',autocomplete:'off',autocapitalize:'off',autocorrect:'off',spellcheck:'false',enterkeyhint:'done',maxLength:80,placeholder:'영어 이름','aria-label':'영어 이름'}),tell=h('p.hintbox',{role:'status',hidden:!q.try1}),oth=h('div.fig.nmo',{hidden:!q.oth});if(q.w)inp.value=q.w;inp.addEventListener('input',()=>{q.w=inp.value});
  const show=()=>{tell.textContent=q.try1;tell.hidden=!q.try1;oth.replaceChildren();oth.hidden=!q.oth;if(q.oth){const m=h('div.mol');oth.append(m);fig(m,'~'+q.oth+'!',72)}};if(q.try1)later.push(show);
  const put=c=>{const a=inp.selectionStart??inp.value.length,b=inp.selectionEnd??a;inp.value=inp.value.slice(0,a)+c+inp.value.slice(b);q.w=inp.value;inp.focus();inp.setSelectionRange(a+c.length,a+c.length)};
  sec.append(tell,oth,h('form.num.nmf',{onsubmit:e=>{e.preventDefault();const v=inp.value.trim();if(!v)return inp.focus();if(/[ㄱ-힣]/.test(v)){tell.textContent='이름은 영어로 적어 주세요.';tell.hidden=false;return}const r=nmChk(v,q);q.oth=r.o||null;if(r.s<1&&!q.try1){q.try1=r.m+' 한 번 더 써 볼까요?';show();inp.select();fit();sec.querySelector('.nmp')?.scrollIntoView({block:'nearest'});return}inp.blur();q.say=r.m;if(r.s===1)q.oth=null;grade(v,r.s)}},inp,h('button.go',null,'확인')),
    h('div.nmp',{role:'group','aria-label':'숫자와 기호 넣기'},[...'123456',',','-'].map(c=>{const b=h('button.alt',{type:'button','aria-label':c==='-'?'하이픈':c===','?'쉼표':c,on:()=>put(c)},c);b.addEventListener('pointerdown',e=>e.preventDefault());return b})))}
