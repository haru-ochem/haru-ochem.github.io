p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
# 1. 틀린 변형을 따로 기억
R("""function vMark(k,i,ok){const r=G.vr[k]??=[0,0,0,''];r[0]++;if(ok)r[1]++;r[2]=ok?r[2]+1:0;const s=vSeen(k);s.add(String(i));r[3]=[...s].join(',')}""",
"""const vMiss=k=>new Set((G.vr[k]?.[4]||'').split(',').filter(Boolean)),vWeak=k=>{const r=G.vr[k];return!!r&&r[0]>=3&&r[2]<3&&r[1]/r[0]<.75};
function vMark(k,i,ok){const r=G.vr[k]??=[0,0,0,''];r[0]++;if(ok)r[1]++;r[2]=ok?r[2]+1:0;const s=vSeen(k),m=vMiss(k);s.add(String(i));ok?m.delete(String(i)):m.add(String(i));r[3]=[...s].join(',');if(m.size||r[4])r[4]=[...m].join(',')}""")
a=s.index('async function famRun(k,t)');b=s.index('// ───────── 풀이: 번호 붙은 짧은 줄 한 장.')
new=r"""// 변형 고르기. 마지막으로 고른 조건은 G.vf에 남김. u 범위(null 배운 곳, 'all' 전체, 'p3' 부, 't14' 단원), F 유형, lv 난이도, ty 방식, st 어떤 것, n 문제 수
const VF0={u:null,F:null,lv:0,ty:0,st:0,n:10},VLV=['맞춤','쉬움','보통','어려움'],VTY=['모두','고르기','계산','그리기','짚기'],VST=['모두','안 푼 것','틀린 것','약한 유형'],VN=[5,10,20,40],vfNow=()=>({...VF0,...G.vf});
const vUnits=u=>u==null||u==='all'?[0,N]:u[0]==='p'?U[+u.slice(1)].slice(2,4):[+u.slice(1),+u.slice(1)+1],vIn=u=>{const K=Object.keys(VF);if(u==null)return K.filter(k=>famOpen(k));const[a,b]=vUnits(u);return K.filter(k=>VF[k][2].some(([x])=>x>a&&x<=b))},
  vTop=(k,u)=>{const[a,b]=vUnits(u),L=VF[k][2].filter(([x])=>x>a&&x<=b);return((L.find(([x,c])=>cardSeen(x-1,c))||L[0]||VF[k][2][0])[0])-1},vScope=u=>u==null?'배운 단원 모두':u==='all'?'46단원 모두':u[0]==='p'?uName(U[+u.slice(1)]):`${+u.slice(1)+1}단원 ${T[+u.slice(1)][0]}`;
// 조건에 맞는 문제 [유형, 번호, 난이도]. 문제 파일을 받지 않고 유형표만으로 셈
function vPool(f){const P=[];for(const k of f.F?.length?f.F:vIn(f.u)){if(f.st===3&&!vWeak(k))continue;const c=VF[k][4],no=f.st===1&&vSeen(k),ms=f.st===2&&vMiss(k);for(let i=0;i<c.length;i++){const x=c.charCodeAt(i)-65,s=(x>>2)+1;if(f.lv&&(s<3?1:s-1>3?3:s-1)!==f.lv||f.ty&&(x&3)+1!==f.ty||no&&no.has(String(i))||ms&&!ms.has(String(i)))continue;P.push([k,i,s])}}return P}
// 푸는 동안 난이도가 따라옴. 둘 이어 맞히면 한 단계 위, 틀리면 같은 유형의 더 쉬운 문제를 한 번 더
async function vGo(f,title='변형 골라 풀기'){dir=1;const v=V,by={},cap0=vPool(f);for(const x of cap0)(by[x[0]]??=[]).push(x);const w=k=>{const r=G.vr[k];return(r?r[1]/r[0]*50+Math.min(20,r[0]):25)+Math.random()*30},n=Math.min(f.n,cap0.length),K=[];let c=0;if(!n)return;
  for(const[k]of Object.keys(by).map(k=>[k,w(k)]).sort((a,b)=>a[1]-b[1])){if(K.length>=Math.max(4,Math.ceil(n/2))&&c>=n)break;K.push(k);c+=by[k].length}
  try{await famLoad(K)}catch{v.qErr=NOQ;if(V===v&&!S)render();return}if(V!==v)return;const r=K.reduce((a,k)=>[a[0]+(G.vr[k]?.[0]||0),a[1]+(G.vr[k]?.[1]||0)],[0,0]);
  S=fresh('review',{title,kind:'drill',kd:'var',vf:f,vp:{P:K.flatMap(k=>by[k]),n,lv:r[0]<6?2:r[1]/r[0]>.85?4:r[1]/r[0]>.7?3:2,up:0,used:new Set,last:[]}});S.queue.push(nextV(S));load()}
function nextV(s,g){const p=s.vp,q0=s.log.at(-1)?.q,un=p.P.filter(x=>!p.used.has(x[0]+'.'+x[1])),A=un.length?un:p.P,tp=(k,i)=>tpl(VBL[VF[k][1]-1][k][i].q);let ag=0,L=A;
  if(g){p.up=g.ok?Math.max(0,p.up)+1:-1;if(p.up>=2&&p.lv<5){p.lv++;p.up=0}else if(!g.ok&&p.lv>1)p.lv--;if(!g.ok&&q0?.vk&&!s.slot.ag){const M=A.filter(x=>x[0]===q0.vk&&x[2]<=q0.step+1);if(M.length){L=M;ag=1}}}
  const sc=x=>Math.abs(x[2]-(ag?q0.step:p.lv))*8+(ag?0:p.last.includes(x[0])?14:0)+(vSeen(x[0]).has(String(x[1]))?5:0)+(p.last.t===tp(x[0],x[1])?7:0)+Math.random()*4,o=L.map(x=>[x,sc(x)]).sort((a,b)=>a[1]-b[1])[0][0],[k,i]=o;
  p.used.add(k+'.'+i);const t=tp(k,i);p.last=[k,p.last[0]].filter(Boolean);p.last.t=t;return{...toV(k,i,vTop(k,s.vf.u)),ag}}
const famRun=(k,t)=>vGo({...VF0,u:t==null?null:'t'+t,F:[k]},VF[k][0]),varMix=t=>vGo({...VF0,u:t==null?null:'t'+t},'변형 섞어 풀기');
const vDone=F=>F.filter(k=>vRun(k)>=3).length,vTabs=()=>h('div.tabs4',{role:'tablist'},['골라 풀기','유형별'].map((x,k)=>h('button',{role:'tab','aria-selected':String(k===(V.sg||0)),on:()=>{dir=Math.sign(k-(V.sg||0));V={tab:'ex',p:'var',sg:k};render()}},x)));
const vSet=o=>{G.vf={...vfNow(),...o};save();dir=0;render()};
function vPickU(){const f=vfNow(),row=(u,b,r,on=1)=>h('button.item'+(f.u===u?'.now':''),{'aria-pressed':String(f.u===u),on:()=>{shut();vSet({u,F:null})}},h('span',null,h('b.cut',{rich:b})),h('span.small.nw',null,r)),n=u=>vIn(u).length+'유형',box=h('div.list.vpk'),
  part=i=>{const u=U[i],on=T.slice(u[2],u[3]).some((_,j)=>vIn('t'+(u[2]+j)).some(k=>famOpen(k,u[2]+j)));return h('button.item',{'aria-expanded':'false',on:e=>{const b=e.currentTarget,x=b.nextElementSibling;x.hidden=!x.hidden;b.setAttribute('aria-expanded',String(!x.hidden));if(!x.hidden)b.scrollIntoView({block:'start',behavior:calmQ.matches?'auto':'smooth'})}},h('span',null,h('b',null,uName(u))),h('span.small.nw',null,on?`${u[2]+1}~${u[3]}단원`:'아직 안 배움'),h('i.go1.dn',{html:ICO('m6 9 6 6 6-6')}))};
  box.append(row(null,'배운 단원 모두',n(null)),row('all','46단원 모두',n('all')),...U.flatMap((u,i)=>[part(i),h('div.vsub',{hidden:true},row('p'+i,'이 부 모두',n('p'+i)),T.slice(u[2],u[3]).map((x,j)=>row('t'+(u[2]+j),`${u[2]+j+1}단원 ${x[0]}`,n('t'+(u[2]+j)))))]));const shut=drawer('어느 단원에서 낼까요',box);$('.sheet')?.classList.add('tall')}
function vPickF(){const f=vfNow(),K=vIn(f.u),on=new Set(f.F||[]),go=h('button.go',{on:()=>{shut();vSet({F:on.size&&on.size<K.length?[...on]:null})}}),up=()=>{go.textContent=on.size&&on.size<K.length?`${on.size}개 유형만 풀기`:'모든 유형 풀기'},L=h('div.list.vpk',null,K.map(k=>{const b=h('button.item',{role:'checkbox','aria-checked':String(on.has(k)),on:()=>{on.has(k)?on.delete(k):on.add(k);b.setAttribute('aria-checked',String(on.has(k)));up()}},h('i.ckb',{html:ICO('m5 12 5 5 9-10')}),h('span',null,h('b.cut',{rich:VF[k][0]})),h('span.small.nw',null,vWeak(k)?'약함':vRun(k)>=3?'익힘':`${vNum(k)} / ${VF[k][3]}`));return b}));
  up();const shut=drawer('어떤 유형을 낼까요',L,h('div.nav.stk',null,go));$('.sheet')?.classList.add('tall')}
function VPick(){const f=vfNow(),n=vPool(f).length,sg=(t,k,L,v=L.map((_,i)=>i))=>h('div.setr.vsr',{role:'group','aria-label':t},h('b',null,t),h('div.segc',null,L.map((x,i)=>h('button'+(f[k]===v[i]?'.on':''),{'aria-pressed':String(f[k]===v[i]),on:()=>vSet({[k]:v[i]})},String(x))))),
    big=f.u!=null&&f.u!=='all',row=(t,b,on)=>h('button.item.vrow1',{disabled:!on,on},h('span.small.vl',null,t),h('span',null,h('b.cut',{rich:b})),on&&GOI());
  return h('section.pad.grow.vpg',null,V.qErr&&h('p.small',{role:'alert'},V.qErr),h('div.list',null,row('단원',vScope(f.u),vPickU),row('유형',f.F?.length?f.F.length===1?VF[f.F[0]][0]:`${VF[f.F[0]][0]} 외 ${f.F.length-1}개`:big?'모두':'단원을 고르면 고를 수 있어요',big?vPickF:null)),
    h('div.vsg',null,sg('난이도','lv',VLV),sg('방식','ty',VTY),sg('문제','st',VST),sg('개수','n',VN,VN)),
    h('div.nav.vgo',null,h('p.small',{role:'status'},n?`조건에 맞는 문제 ${n.toLocaleString()}개`:f.u==null&&!vIn(null).length?'수업을 하나 끝내거나 단원을 직접 골라 주세요':f.st===2?'틀린 변형이 없어요':f.st===3?'약한 유형이 없어요. 유형마다 세 문제 넘게 풀면 가려져요':'조건에 맞는 문제가 없어요. 하나만 넓혀 보세요'),btn(`${Math.min(f.n,n)||f.n}문제 풀기`,()=>vGo(f),'go',{disabled:!n})))}
function PVar(){const all=Object.keys(VF);
  if(!V.sg)return[subBar('ex','변형 훈련'),vTabs(),VPick()];
  if(V.vu==null)return[subBar('ex','변형 훈련'),vTabs(),h('section.pad.grow',null,PARTS((u,i)=>{const F=all.filter(k=>VF[k][2].some(([a])=>a-1>=u[2]&&a-1<u[3]));return{sub:`${vDone(F)} / ${F.length}`,p:Math.round(vDone(F)/F.length*100),on:()=>{dir=1;V.vu=i;render()}}}))];
  const u=U[V.vu],back=(t,x)=>bar(h('button.back',{on:()=>{dir=-1;if(V.tab==='unit')V={tab:'unit',t:V.t,sg:1};else if(V.vt!=null){V.vt=null;V.pg=0}else V.vu=null;render()}},chev(),h('span.cut',{rich:t})),x);
  if(V.vt==null)return[back(uName(u)),h('section.pad.grow',null,h('div.list',null,T.slice(u[2],u[3]).map((x,j)=>{const t=u[2]+j,F=famsAt(t),n=F.filter(k=>famOpen(k,t)).length;return h('button.item',{on:()=>{dir=1;V.vt=t;V.pg=0;render()}},h('i.num'+(vDone(F)===F.length?'.d':''),null,String(t+1)),h('span',null,h('b.cut',{rich:x[0]}),h('span.small',null,`유형 ${F.length}개 중 ${vDone(F)}개 익힘${n?'':', 아직 안 배운 단원'}`)),GOI())})))];
  const t=V.vt,F=famsAt(t).sort((a,b)=>famOpen(b,t)-famOpen(a,t)),per=innerHeight<700?6:8,mx=Math.ceil(F.length/per)-1,pg=Math.min(V.pg||0,mx);
  return[back(T[t][0],mx>0&&h('span.small',null,`${pg+1} / ${mx+1}`)),h('section.pad.grow',null,V.qErr&&h('p.small',{role:'alert'},V.qErr),h('div.list',null,F.slice(pg*per,pg*per+per).map(k=>{const r=vRun(k),n=vNum(k);return h('button.item',{on:()=>famRun(k,t)},h('span',null,h('b.cut',{rich:VF[k][0]}),h('span.small',null,vWeak(k)?`약한 유형, ${G.vr[k][0]}문제 중 ${G.vr[k][1]}개 맞힘`:`${n} / ${VF[k][3]}문제`)),r>=3?h('i.okm',{'aria-label':'익힘',html:ICO('m5 12 5 5 9-10')}):h('span.runs',{'aria-label':`이어서 ${r}번 맞힘`},[0,1,2].map(i=>h('i'+(i<r?'.d':'')))))})),
    h('div.nav.same',null,mx>0&&btn('다른 유형',()=>{V.pg=pg<mx?pg+1:0;render()},'alt'),btn('이 단원 섞어 풀기',()=>varMix(t),'go')))]}
"""
s=s[:a]+new+s[b:]
# 2. 진행
R("if(s.kind==='up'&&s.i<UT-1)","if(s.vp&&s.i<s.vp.n-1)s.queue.push(nextV(s,g));\n  if(s.kind==='up'&&s.i<UT-1)")
R("if(s.kind==='up'){s.queue[s.i]=nextUp(s);return load()}","if(s.kind==='up'||s.vp){s.queue[s.i]=s.vp?nextV(s):nextUp(s);return load()}")
R("else if(st==='quiz'&&nq){f=(s.i+(s.graded?1:0))/nq;","else if(st==='quiz'&&nq){const nq=s.vp?.n||s.queue.length;f=(s.i+(s.graded?1:0))/nq;")
R("const last=s.kind==='up'?s.i===UT-1:","const last=s.vp?s.i===s.vp.n-1:s.kind==='up'?s.i===UT-1:")
# 3. 틀린 문제는 두 번째부터 다른 모습으로
R("s.q=slot?.word?mix(wordQ(slot.word)):slot?.miss?mix(clone(slot.miss.q)):","if(!s.i)missLoad(s.queue.flatMap(u=>u.miss?[u.miss]:[]));\n  s.q=slot?.word?mix(wordQ(slot.word)):slot?.miss?missAs(slot):")
R("const pure=q=>","""// 틀린 문제: 다음 날은 같은 문제, 그다음부터는 같은 유형의 다른 문제. 외운 답이 아니라 원리를 확인하려고
const missF=m=>m.box>0?m.q.vk?[m.q.vk]:(m.q.v||[]).slice(0,2):[],missLoad=L=>famLoad([...new Set(L.flatMap(missF))]).catch(()=>{});
function missAs(u){const m=u.miss,F=missF(m).filter(k=>VBL[VF[k][1]-1]);u.nv=0;if(F.length){const x=varPick(m.q,m.topic,F.sort((a,b)=>likeF(m.q,b)-likeF(m.q,a)).slice(0,1),1)[0];if(x){u.nv=1;return x.q}}return mix(clone(m.q))}
const pure=q=>""")
R("const i=G.miss.findIndex(m=>idOf(m.q)===idOf(q));","const i=k?G.miss.indexOf(k):G.miss.findIndex(m=>idOf(m.q)===idOf(q));")
R("else if(!ok){const m={topic:t,q:pure(q),box:0,due:day(1)};","else if(!ok){const m=k&&s.slot.nv?{...k,box:0,due:day(1)}:{topic:t,q:pure(q),box:0,due:day(1)};")
R("box.append(qt,hint);","const tg=!g&&(s.slot?.ag?'틀린 유형을 한 번 더':s.slot?.nv?'틀렸던 문제의 다른 모습':'');if(tg)box.append(h('p.small.tagv',null,tg));box.append(qt,hint);")
# 4. 결과
R("s.kd==='var'?{tab:'ex',p:'var',...(s.fam?.[1]!=null?{vu:U.findIndex(u=>s.fam[1]>=u[2]&&s.fam[1]<u[3]),vt:s.fam[1]}:{})}:","s.kd==='var'?V.p==='var'?V:{tab:'ex',p:'var'}:")
R("['계속하기',()=>s.fam[0]?famRun(...s.fam):varMix(s.fam[1]??undefined)]","['계속하기',()=>vGo(s.vf,s.title)]")
R("!up&&!unit&&bad.length>0&&h('div.list'","s.vp&&bv.length>0&&h('div.list',null,h('h2',null,'더 풀어 볼 유형'),bv.slice(0,innerHeight<700?2:3).map(([k,m])=>h('button.item',{on:()=>vGo({...VF0,u:s.vf.u,F:[k]},VF[k][0])},h('span',null,h('b.cut',{rich:VF[k][0]}),h('span.small',null,`${m}개 틀림`)),GOI()))),!s.vp&&!up&&!unit&&bad.length>0&&h('div.list'")
R("const home=()=>{if(s.kind==='var'&&s.from)","const bv=Object.entries(s.log.reduce((a,r)=>{if(!r.ok&&r.q.vk)a[r.q.vk]=(a[r.q.vk]||0)+1;return a},{})).sort((a,b)=>b[1]-a[1]);\n  const home=()=>{if(s.kind==='var'&&s.from)")
R("exams:{},days:{}","exams:{},vf:null,days:{}")
open(p,'w').write(s)
p='/home/claude/app/index.html';s=open(p).read()
R(".setr{display:grid;",".vsg{display:grid;flex:none;border-top:1px solid var(--line)}.vsr.setr{grid-template-columns:48px minmax(0,1fr);gap:8px;min-height:60px}.vsr b{font-weight:500;color:var(--soft);font-size:var(--f4)}.vsr .segc{padding:2px}.vsr .segc button{font-size:14px;padding:0 2px;white-space:nowrap;letter-spacing:-.02em}.vrow1 .vl{flex:none!important;width:40px}.vgo{display:grid;gap:8px;justify-items:center}.vsub{padding-left:16px;border-top:1px solid var(--line)}.vsub[hidden]{display:none}.dn{transition:transform .2s ease-out}[aria-expanded=true]>.dn{transform:rotate(180deg)}.ckb{width:22px;height:22px;border-radius:7px;box-shadow:inset 0 0 0 1.5px var(--bd);flex:none;display:grid;place-items:center;color:transparent}.ckb svg{width:14px;height:14px;stroke-width:3}[aria-checked=true]>.ckb{background:var(--main);box-shadow:none;color:var(--on)}.stk{position:sticky;bottom:0;background:var(--bg);padding:8px 0}.tagv{color:var(--link);font-weight:600}\n.setr{display:grid;")
open(p,'w').write(s)
