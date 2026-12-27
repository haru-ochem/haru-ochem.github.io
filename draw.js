'use strict';
// 글자(화학식·용어)와 분자 그림을 그리는 도구
// C3H8 → 아래첨자, sp3 → 위첨자, NH4+ → 전하. 글은 항상 글자로만 넣음
// 전하는 위 첨자(Br⁻, H⁺, Mg²⁺), 결합은 긴 줄(C–H, –CH2–)로 바꿔 적음. 문제 자료에는 자판 글자(-, +)로 적혀 있음
const CEL='Ar|Cl|Br|Na|Li|Mg|Al|Fe|Os|Hg|Cr|Mn|Zn|Pd|Pt|Cu|Sn|Ce|Ag|Cs|Si|Ti|Ca|Ph|Et|Me|Bu|Ac|Ts|Ms|Tf|Cp|Nu|Pr|LG|NAD|R\'?|[CHNOSPFIKBDAXEM]',
  CT0=new RegExp(`(?<![\\w\\u2080-\\u2089.'])((?:[tni]-|tert-)?(?:[(\\[]?:?(?:${CEL})\\d{0,2}:?[)\\]]?\\d{0,2}[=≡:]?)+)([-−+])(?=[\\s,.;:)\\]?!"'/>|가-힣→⇌↔←⟶≫≪]|$)`,'g'),
  CNAME=/^( ?(말단|선택|공격|첨가|acyl|alkyl|성격|방향|값|치환|양성자화|당|계열|으로 적|를 쓰|를 붙|접두|또는 N)|\)?(이성질|거울상))/,CBOND=/^( ?(결합|다리|치환기|bond|linkage|group|기를 뜻))/,
  CBB=/(?<![\w)'–\-\u2060])([CHNOSPFIB]|Br|Cl|Mg|Li|Si|Cu)((?:-(?:[CHNOSPFIB]|Br|Cl|Mg|Li|Si|Cu))+)(?![\w(\-−+⁺⁻=≡'])/g;
const chgM=new Map(),chg=t0=>{let t=String(t0);if(!/[-–−+]/.test(t))return t;const c=chgM.get(t);if(c!=null)return c;
  t=t.replace(CT0,(m,x,s,at)=>{const pre=t.slice(0,at),b=pre.at(-1)||'',atom=/[\w)\]:'][-–−]$/.test(pre),af=t.slice(at+m.length);
    if(/^\([RSEZ]\)$|^[RSEZ]\)$|^C\d$/.test(x)&&!/^ ?(가|나|이온)/.test(af)||s!=='+'&&/^[CNOSDA]$/.test(x)&&CNAME.test(af)||/^[CNOS]$/.test(x)&&/^(,| 및|와|과| ?\/)? ?(and |or |또는 )?[CNOS]-/.test(af))return m;
    if(s==='-'){const open=x.split('(').length>x.split(')').length,ox=/(^|[^C])(O|S|OH|OR|O:\]|S:\]|C≡C:|AlH3|N=N)$/.test(x),salt=/(COO|CO2|SO3)$/.test(x);let bond;
      if(/[-–−]/.test(b)&&!/[+⁺][-–−]$/.test(pre))bond=!(salt||x==='OH'||ox&&atom&&!CBOND.test(af)||open);
      else if(/[≡=]/.test(b))bond=!/[+⁺]\)?[=≡]$/.test(pre)&&!open;
      else bond=/=CH$/.test(x)||CBOND.test(af);
      if(bond)return x+'–'}
    const e=s==='+'?'⁺':'⁻',v=x.match(/^([(\[]?)(Mg|Hg|Ca|Fe|Cu|Zn|Al|Pd|Pt|Cr|Ti|Mn|Sn|Ce|O|S)([234])$/);
    return v&&(s==='+'||/^[OS]$/.test(v[2]))?v[1]+v[2]+'²³⁴'[v[3]-2]+e:x+e})
   .replace(/([NPOSC])\+(?=[=≡]|R\d|\((?:C|M|R|O|H)|[-–−]O)/g,'$1⁺').replace(/\^([2-4])([-−+])(?!\d)/g,(m,n,s)=>'²³⁴'[n-2]+(s==='+'?'⁺':'⁻')).replace(/\(M\+(\d)\)\+/g,'(M+$1)⁺').replace(/(?<![A-Za-z])e-(?=[\s,.;)]|$)/g,'e⁻').replace(/δ([-−+])(?!\d)/g,(m,s)=>s==='+'?'δ⁺':'δ⁻')
   .replace(/–(?=[A-Z(])/g,'–\u2060')
   .replace(CBB,(m,a,r)=>a+r.replace(/-/g,'–\u2060'));
  if(chgM.size>4000)chgM.clear();chgM.set(t0,t);return t};
const FORM=/\^\([^()]*(?:\([^()]*\)[^()]*)*\)|\^[-−+]?\d+(?:\.\d+)?[-−+]?(?![\d])|\^[nΔ][A-Za-z]*|(?<![\w.])O3(?!\w)|(?<=OAc\)|Pr\))2|(?<![\w.])[1-5][spdf]\d{1,2}(?![\w])|\bsp([23])\b|\bpKa\b|(?<![A-Za-z])(?!\(SN[12])(?:(?:\(?(?:Ar|Cl|Br|Na|Li|Mg|Al|Fe|Os|Hg|Cr|Mn|Zn|Pd|Pt|Cu|Sn|Ce|Ag|Cs|Si|Ti|Ca|Ph|Et|Me|Bu|Ac|R'?|[CHNOSPFIKBD])\d{0,2}\)?\d{0,2}){2,}|(?:He|H|Br|Cl|O|N|I|F)2)(?![a-z\d])([+]|-(?=[\s,.)이가은는을를의과와]|$))?/g;
// 음수의 빼기표는 붙임표가 아니라 −
function rich(el,t){t=chg(t).replace(/(^|[\s(=:~,<>])-(?=\d)(?!\d(?:,\d)*-[a-z])/g,'$1−').replace(/(\d\)?) - (?=[\d(])/g,'$1 − ').replace(/(?<![\w,.-])(\d+(?:-\d+)+) ?= ?(?=[+−-]?\d)/g,(m,a)=>a.replace(/-/g,' − ')+' = ').replace(/(−\d+) C(?=[;,.)\s]|$)/g,'$1 °C').replace(/[^\s가-힣]+/g,w=>w.length>24||!/[A-Za-z]/.test(w)?w:w.replace(/([\w)\]])-(?=[\w(\[])/g,'$1-\u2060'));el.textContent='';let at=0;const add=(x,tag)=>{if(x)el.append(tag?Object.assign(document.createElement(tag),{textContent:x}):x)};
  for(const m of t.matchAll(FORM)){add(t.slice(at,m.index));at=m.index+m[0].length;
    if(m[0][0]==='^'){add(m[0].slice(1).replace(/^\((.*)\)$/,'$1').replace(/-/g,'−'),'sup');continue}
    if(/^[1-5][spdf]\d/.test(m[0])){add(m[0].slice(0,2));add(m[0].slice(2),'sup');continue}
    if(/^SN[12]/.test(m[0])){add('S');add('N','sub');add(m[0].slice(2));continue}if(m[0]==='pKa'){add('pK');add('a','sub');continue}
    if(m[1]){add('sp');add(m[1],'sup');continue}
    const ch=m[2]||'';for(const p of m[0].slice(0,m[0].length-ch.length).split(/(\d+)/))add(p,/^\d/.test(p)&&'sub');add(ch&&(ch==='-'?'−':ch),'sup')}
  add(t.slice(at))}
// *굵게* 표시한 영어 용어
function bold(el,t){el.textContent='';t.split('*').forEach((x,i)=>{if(!x)return;const n=document.createElement(i%2?'b':'span');rich(n,x);el.append(n)})}
// 분자식 코드(SMILES)를 교과서식 구조로 그림
const COL=Object.fromEntries('C H B P S SI'.split(' ').map(k=>[k,'currentColor']).concat([['O','var(--o)'],['N','var(--n)'],['F','var(--x)'],['CL','var(--x)'],['BR','var(--x)'],['I','var(--x)'],['BACKGROUND','transparent']]));
function parses(s){let ok=false;try{window.SmilesDrawer.parse(s,()=>{ok=true},()=>{})}catch{}return ok}
// 구조식으로 못 그리는 Newman 투영과 의자형
function special(k){
  {const i=k.indexOf(':'),f=PICS[i<0?k:k.slice(0,i)];if(f)return f(i<0?'':k.slice(i+1))}
  if(k.startsWith('m:')){const[,i,n]=k.split(':');const st=ARW[+i].st;return mech({...st,R:st.R.slice(0,+n),lp:1})}
  if(k.startsWith('en:')){const two=k[3]==='2',E=document.createElementNS('http://www.w3.org/2000/svg','svg'),t=(x,y,s,c='currentColor')=>`<text x="${x}" y="${y}" text-anchor="middle" font-size="13" font-weight="600" fill="${c}">${s}</text>`;
    E.setAttribute('viewBox','0 0 270 132');E.innerHTML='<path d="M14 8V118H262" fill="none" stroke="var(--edge)" stroke-width="1.4"/>'+(two?'<path d="M22 84H52C74 84 78 24 98 24S120 62 138 62S154 40 170 40S196 100 218 100H250" fill="none" stroke="currentColor" stroke-width="2"/>'+t(98,17,'TS 1','var(--no)')+t(172,33,'TS 2','var(--no)')+t(138,80,'중간체','var(--link)')+t(40,102,'출발')+t(236,92,'도착'):'<path d="M22 76H58C92 76 98 26 126 26S172 100 206 100H250" fill="none" stroke="currentColor" stroke-width="2"/><path d="M126 30V76" stroke="var(--link)" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M62 76H134" stroke="var(--edge)" stroke-width="1" stroke-dasharray="3 3"/>'+t(126,19,'TS','var(--no)')+t(198,46,'에너지 장벽 높이','var(--link)')+t(40,95,'출발')+t(230,92,'도착'));return E}
  if(k.startsWith('rs:')){const g=k.slice(3).split(','),w=document.createElementNS('http://www.w3.org/2000/svg','svg'),Q=[[0,-46],[-44,17],[22,42],[46,4]],T=[['middle',0,-6],['end',-6,6],['middle',4,18],['start',6,4]];let h='<text x="0" y="5" text-anchor="middle" font-size="15" font-weight="600" fill="currentColor">C</text>';
    Q.forEach(([x,y],i)=>{const l=Math.hypot(x,y),u=x/l,v=y/l,a=[u*10,v*10],c=g[i][0]==='C'&&!g[i].startsWith('Cl')?'currentColor':COL[g[i].replace(/[^A-Za-z]/g,'').match(/^(Br|Cl|[A-Z])/)[0].toUpperCase()]||'currentColor';
      if(i<2)h+=`<path d="M${a}L${x} ${y}" stroke="currentColor" stroke-width="1.6"/>`;else if(i===2)h+=`<path d="M${a}L${x-v*5} ${y+u*5}L${x+v*5} ${y-u*5}Z" fill="currentColor"/>`;else for(let j=1;j<=6;j++){const t=.28+.72*j/6,r=t*5;h+=`<path d="M${x*t-v*r} ${y*t+u*r}L${x*t+v*r} ${y*t-u*r}" stroke="currentColor" stroke-width="1.5"/>`}
      const[an,dx,dy]=T[i];h+=`<text x="${x+dx}" y="${y+dy}" text-anchor="${an}" font-size="14" font-weight="600" fill="${c}">${subs(g[i])}</text>`});w.setAttribute('viewBox','-104 -66 216 134');w.innerHTML=h;return w}
  let nl=null;if(k.startsWith('n:')){const q=k.split(':');nl=[q[2],q[3]];k=q[1]}if(k==='e2'){nl=['H','Br'];k='anti'}let ch=null;if(k.startsWith('ch:')){const q=k.split(':');ch=[q[1]==='a'?0:1,+q[2]];k='chair'}
  let h='';const L=(x,y,a,b,w=1.4)=>`<path d="M${x} ${y}L${a} ${b}" stroke="currentColor" stroke-width="${w}" stroke-linecap="round"/>`,X=(x,y,t,c)=>`<text x="${x}" y="${y+4.5}" text-anchor="middle" font-size="12" font-weight="600" fill="${c||'currentColor'}">${t}</text>`,
    P=(r,d)=>[r*Math.sin(d*Math.PI/180),-r*Math.cos(d*Math.PI/180)];let box;
  if(k==='chair'){ // 실제 입체 좌표(반지름 1.45, 높이 ±0.25 Å)를 비스듬히 본 그림
    const V=(x,y,z)=>[36*x,-36*(z*.94+y*.34)],A=[0,1,2,3,4,5].map(i=>{const t=(i*60+12)*Math.PI/180;return{c:Math.cos(t),s:Math.sin(t),z:i%2?-1:1}}),at=a=>V(1.45*a.c,1.45*a.s,.25*a.z);
    A.forEach((a,i)=>{h+=L(...at(a),...at(A[(i+1)%6]),1.6)});
    for(const a of ch?[A[ch[1]?0:3]]:[A[0],A[3]])for(const eq of ch?[ch[0]]:[0,1]){const f=d=>eq?V((1.45+d*.94)*a.c,(1.45+d*.94)*a.s,(.25-d*.33)*a.z):V(1.45*a.c,1.45*a.s,(.25+d)*a.z);h+=L(...at(a),...f(.9))+X(...f(ch?1.35:1.2),ch?'CH₃':eq?'e':'a',ch?'var(--link)':eq?'var(--n)':'var(--o)')}
    box=ch?'-124 -78 248 156':'-98 -66 196 132'}
  else{const rot=k==='anti'||k==='gauche'?60:+k,me=k==='anti'?180:k==='gauche'?60:nl?rot:-1,fl=nl?.[0]||'CH₃',bl=nl?.[1]||'CH₃',cl=t=>/Br/.test(t)?'var(--x)':'var(--o)';
    const ec=rot<20?9:0;for(const d of[0,120,240]){const a=P(40,d),t=me>=0&&d===0;h+=L(0,0,...a)+X(...P(t&&ec?54:49,d-(t&&ec?15:ec)),t?fl:'H',t&&cl(fl))}
    for(const q of[0,120,240]){const d=(q+rot)%360,t=d===me;h+=L(...P(22,d),...P(40,d))+X(...P(t?(ec?54:52):49,d+(t&&ec?15:ec)),t?bl:'H',t?cl(bl):rot<20&&'var(--soft)')}
    h+='<circle r="22" fill="none" stroke="currentColor" stroke-width="1.4"/><circle r="2.5" fill="currentColor"/>';box='-66 -58 132 116'}
  const v=document.createElementNS('http://www.w3.org/2000/svg','svg');v.setAttribute('viewBox',box);v.innerHTML=h;return v}
// 치환기 없는 사슬은 교과서처럼 한 줄로 곧게 펴고 수소를 위·아래·양 끝에 둠
function line(P,E){
  const nb=P.map(()=>[]);for(const e of E){nb[e.sourceId].push(e.targetId);nb[e.targetId].push(e.sourceId)}
  const H=i=>P[i].e==='H',hv=P.map((_,i)=>i).filter(i=>!H(i)),hn=i=>nb[i].filter(j=>!H(j)),R=30;
  if(hv.length===1){const i=hv[0],hs=nb[i],D={4:[[-R,0],[0,-R],[R,0],[0,R]],3:[[-R,0],[R,0],[0,R]],2:[[-23,19],[23,19]],1:[[R,0]]}[hs.length];if(D&&hs.length===P.length-1){P[i].x=P[i].y=0;hs.forEach((j,n)=>{P[j].x=D[n][0];P[j].y=D[n][1]})}return}
  if(hv.length<2||hv.length>7||hv.some(i=>hn(i).length>2))return;
  const ends=hv.filter(i=>hn(i).length===1);if(ends.length!==2)return;
  const path=[ends[0]];while(path.length<hv.length){const k=hn(path.at(-1)).find(j=>!path.includes(j));if(k===undefined)return;path.push(k)}
  path.forEach((i,k)=>{const x=k*R,hs=nb[i].filter(H),s=k===0?-1:1,end=k===0||k===path.length-1;P[i].x=x;P[i].y=0;
    const D=end?(hs.length===3?[[s*R,0],[0,-R],[0,R]]:hs.length===2?[[s*21,-21],[s*21,21]]:[[s*R,0]]):[[0,-R],[0,R]];
    hs.forEach((j,n)=>{P[j].x=x+D[n][0];P[j].y=D[n][1]})})}

// 반응 mechanism 그림. A 원자[글자,x,y], B 결합[i,j,차수,점선], R 굽은 화살표[출발,도착,휨] (숫자=원자, 배열=결합 가운데)
function mech(st){
  const A=st.A,w=i=>6+A[i][0].replace(/[⁺⁻]/g,'').length*4.2,at=p=>Array.isArray(p)?[(A[p[0]][1]+A[p[1]][1])/2,(A[p[0]][2]+A[p[1]][2])/2]:[A[p][1],A[p][2]];let h='';
  for(const[i,j,n=1,dash]of st.B||[]){const[a,b]=at(i),[c,d]=at(j),L=Math.hypot(c-a,d-b),u=(c-a)/L,v=(d-b)/L,s=k=>Math.abs(u)>.6?w(k)+2:10;
    for(let k=0;k<n;k++){const o=(k-(n-1)/2)*5;h+=`<path d="M${a+u*s(i)-v*o} ${b+v*s(i)+u*o}L${c-u*s(j)-v*o} ${d-v*s(j)+u*o}" stroke="currentColor" stroke-width="1.5"${dash?' stroke-dasharray="4 4"':''}/>`}}
  for(const[t,x,y]of A){const col=/Br|Cl/.test(t)?'var(--x)':/O/.test(t)&&!/C/.test(t)?'var(--o)':'currentColor';h+=`<text x="${x}" y="${y+5}" text-anchor="middle" font-size="14" font-weight="600" fill="${col}">${t}</text>`}
  // 비공유 전자쌍: 결합이 없는 쪽에 점 두 개씩
  const DT=[];if(st.lp)A.forEach(([t,x,y],i)=>{let n=LP[t];if(!n)return;const ds=(st.B||[]).filter(b=>b[0]===i||b[1]===i).map(b=>{const q=A[b[0]===i?b[1]:b[0]];return Math.atan2(q[2]-y,q[1]-x)}),L=t.replace(/[⁺⁻]/g,m=>m),ch=[...L],k=ch.findIndex(c=>/[ONFC]/.test(c)||c==='B'),big=/^…CH⁻CN$/.test(t)?1:/^(EtO₂CCH₂⁻|CH₃COCH₂⁻|CH₂⁻|CH⁻|C⁻)$/.test(t)?ch.lastIndexOf('C'):/^(CH₃NH₂|CH₃NH|R₂N|H₂N|H₂N⁻|H₂NR|N⁻)$/.test(t)?ch.indexOf('N'):/^I⁻?$/.test(t)?0:/^CH₃O$/.test(t)?ch.lastIndexOf('O'):/^(CH₃O⁻|CH₃OH|CH₃CH₂O⁻)$/.test(t)?ch.lastIndexOf('O'):/^(H₃N|⁻NH₂|NH₃)$/.test(t)?ch.indexOf('N'):/^⁻CN$/.test(t)?ch.indexOf('C'):k,ox=(big+.5-ch.length/2)*7.6,
    side=[[-Math.PI/2,ox,-15],[Math.PI/2,ox,15],[0,ch.length*4.2+8,0],[Math.PI,-ch.length*4.2-8,0]].filter(([a])=>ds.every(d=>Math.abs(Math.atan2(Math.sin(a-d),Math.cos(a-d)))>.8));
    for(const[a,dx,dy]of side.slice(0,n)){const v=Math.abs(dy)>1;DT.push([i,x+dx,y+dy]);for(const z of[-3,3])h+=`<circle cx="${x+dx+(v?z:0)}" cy="${y+dy+(v?0:z)}" r="1.7" fill="var(--link)"/>`}});
  for(const[f,t,b0,tone='var(--no)']of st.R||[]){const p=at(f),q=at(t),L=Math.hypot(q[0]-p[0],q[1]-p[1])||1,mid=b=>[(p[0]+q[0])/2-(q[1]-p[1])/L*b,(p[1]+q[1])/2+(q[0]-p[0])/L*b],
      // 글자 위를 지나지 않는 휨을 고름(되도록 원래 휨)
      hit=c=>{const P0=Array.isArray(f)?p:(DT.filter(d=>d[0]===f).sort((a,b)=>Math.hypot(a[1]-c[0],a[2]-c[1])-Math.hypot(b[1]-c[0],b[2]-c[1]))[0]||[0,...p]).slice(-2);let n=0;for(let u=.1;u<.8;u+=.05){const x=(1-u)**2*P0[0]+2*u*(1-u)*c[0]+u*u*q[0],y=(1-u)**2*P0[1]+2*u*(1-u)*c[1]+u*u*q[1];for(const a of A)if(Math.abs(x-a[1])<w(A.indexOf(a))-1&&Math.abs(y-a[2])<9)n+=1;for(const d of DT)if(Math.hypot(d[1]-x,d[2]-y)<5&&d[0]!==f)n+=.5}return n},
      b=[1,1.35,1.7,-1,-1.35,-1.7].map((k,i)=>[hit(mid(b0*k))*2+i*.9,b0*k]).sort((x,y)=>x[0]-y[0])[0][1],c=mid(b),
      cut=(z,k)=>{const D=Math.hypot(c[0]-z[0],c[1]-z[1]);return[z[0]+(c[0]-z[0])/D*k,z[1]+(c[1]-z[1])/D*k]},own=Array.isArray(f)?null:DT.filter(d=>d[0]===f).sort((a,b)=>Math.hypot(a[1]-c[0],a[2]-c[1])-Math.hypot(b[1]-c[0],b[2]-c[1]))[0],s=own?cut([own[1],own[2]],6):cut(p,Array.isArray(f)?4:13),e=(()=>{let k=Array.isArray(t)?6:13,z=cut(q,k);while(k<26&&DT.some(d=>Math.hypot(d[1]-z[0],d[2]-z[1])<8))z=cut(q,++k);return z})(),g=Math.atan2(e[1]-c[1],e[0]-c[0]),k=d=>`${e[0]-8*Math.cos(g+d)} ${e[1]-8*Math.sin(g+d)}`;
    h+=`<path d="M${s}Q${c} ${e}" class="arr" fill="none" stroke="${tone}" stroke-width="2"/><path d="M${k(.45)}L${e}L${k(-.45)}" class="arr" fill="none" stroke="${tone}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`}
  const v=document.createElementNS('http://www.w3.org/2000/svg','svg');v.setAttribute('viewBox',st.lp?'0 -8 320 140':'0 0 320 124');v.setAttribute('role','img');v.setAttribute('aria-label','반응 mechanism 그림: '+st.p.replaceAll('*',''));v.style.cssText='width:100%;max-height:150px';v.innerHTML=h;return v}

// ───────── 구조식 그리기 하나로: 좌표는 xy.js(없으면 smiles-drawer), 글자와 선은 여기서 ─────────
// 글자 크기 15, 결합 30. 선은 글자 상자 앞에서 멈추고, 전하와 전자쌍은 선과 글자가 없는 쪽을 찾아 놓음
const HV={C:4,N:3,O:2,S:2,F:1,Cl:1,Br:1,I:1,H:1},LW={C:10.4,H:10.6,N:10.9,O:11.4,F:8.8,S:9.6,B:9.7,P:9.5,D:10.6,I:4.6,Cl:14.2,Br:15.4,Si:14,Mg:22.6,Li:12.4,Na:19.4,K:9.8,Al:14,Sn:17,Cu:18.6,Pd:18.4,Hg:19.6};
function graph(s){
  if(Object.hasOwn(XY,s)){const{P,B}=xyOf(s),E=B.map(([a,b,k])=>({a,b,n:k==='='?2:k==='#'?3:1,w:k==='^'||k==='v'?k:'',sourceId:a,targetId:b}));for(const p of P){p.n=0;p.d=0;p.bh=null}for(const e of E)for(const i of[e.a,e.b]){P[i].n+=e.n;P[i].d++}return{P,E,ok:1}}
  let g=null;const d=new SmilesDrawer.SvgDrawer({width:300,height:150,compactDrawing:false,terminalCarbons:true,explicitHydrogens:true,themes:{app:COL}});
  SmilesDrawer.parse(s,t=>{const v=document.createElementNS('http://www.w3.org/2000/svg','svg');d.draw(t,v,'app');g=d.preprocessor.graph},()=>{});if(!g)return null;
  const P=g.vertices.map(v=>{const b=v.value.bracket,e=v.value.element;return{e:e[0].toUpperCase()+e.slice(1).toLowerCase(),ar:e[0]!==e[0].toUpperCase()||!!v.value.isPartOfAromaticRing,x:-v.position.x,y:v.position.y,c:b?.charge==='-'?-1:b?.charge==='+'?1:+b?.charge||0,bh:b?+b.hcount||0:null,n:0,d:0}});
  const E=g.edges.map(e=>({a:e.sourceId,b:e.targetId,n:{'=':2,'#':3}[e.bondType]||1,w:'',sourceId:e.sourceId,targetId:e.targetId}));
  for(const e of E)for(const i of[e.a,e.b]){P[i].n+=e.n;P[i].d++}
  for(const p of P)p.h=p.e==='H'?0:p.bh!=null?p.bh:p.ar?(p.e==='C'?3-p.d:0):Math.max(0,(HV[p.e]??0)-p.n);return{P,E}}
const angd=(a,b)=>Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)));
// o: bare 끝 탄소도 글자 없이, hid 모든 C와 H를 글자로, exp 수소까지 그린 그림, num 탄소 번호, lp 전자쌍, on 강조, GR 무리 색, tap 누를 자리, qs/ans 전하 적기
function compose(g,o={}){const{P,E}=g,on=o.on||new Set,k=o.hid?1.42:1,GR=o.GR||[],GC=['var(--g1)','var(--g2)','var(--g3)','var(--g4)'],F=15;if(k!==1)for(const p of P){p.x*=k;p.y*=k}
  const real=P.map(p=>p.c);if(o.qs)P.forEach(p=>{p.c=0});
  const dirs=P.map((p,i)=>E.filter(e=>e.a===i||e.b===i).map(e=>{const q=P[e.a===i?e.b:e.a];return Math.atan2(q.y-p.y,q.x-p.x)}));
  let bg='',h='',top='',box=[1e9,1e9,-1e9,-1e9];const grow=(x0,y0,x1,y1)=>{box=[Math.min(box[0],x0),Math.min(box[1],y0),Math.max(box[2],x1),Math.max(box[3],y1)]},R=[],segs=[],n1=x=>+x.toFixed(1);
  // radical은 홀전자를 점으로, 이중결합 둘 사이의 탄소(allene, CO2)는 C를 적어 꼭짓점이 있음을 보임
  P.forEach((p,i)=>{p.rad=p.e==='C'&&!p.ar&&!real[i]&&p.h!=null&&4-p.n-p.h===1;p.cum=p.e==='C'&&p.d===2&&p.n===4&&E.filter(e=>(e.a===i||e.b===i)&&e.n===2).length===2});
  // 1. 글자 자리: 수소는 비어 있는 쪽에
  P.forEach((p,i)=>{p.t=p.e!=='C'||o.exp||o.hid||p.c||real[i]||p.rad||p.cum||!p.d||!o.bare&&p.d===1?p.e:'';p.box=[];if(!p.t){grow(p.x-2,p.y-2,p.x+2,p.y+2);return}
    const w=LW[p.t]||F*.7*p.t.length,H=o.exp?0:p.h||0;p.col=COL[p.e.toUpperCase()]||'currentColor';p.box.push([p.x-w/2,p.y-5.6,p.x+w/2,p.y+5.6]);
    if(H){const D=dirs[i],free=a=>D.length?Math.min(...D.map(z=>angd(a,z))):9,hw=10.6+(H>1?6.6:0),c=[[0,'R'],[Math.PI,'L'],[Math.PI/2,'D'],[-Math.PI/2,'U']].map(([a,s])=>[free(a),s]),pickd=c[0][0]>1.0?'R':c[1][0]>1.0?'L':(c.sort((a,b)=>b[0]-a[0]),c[0][1]);p.side=pickd;
      const x=pickd==='R'?p.x+w/2+.6:pickd==='L'?p.x-w/2-.6-hw:p.x-5.3,y=pickd==='D'?p.y+13:pickd==='U'?p.y-13:p.y;p.hx=x;p.hy=y;p.H=H;p.box.push([x,y-5.6,x+hw,y+(H>1?8.4:5.6)])}
    for(const b of p.box)grow(b[0]-1,b[1]-2,b[2]+1,b[3]+2);R.push(...p.box)});
  // 2. 결합: 글자 상자 앞에서 멈춤
  const exitT=(x,y,u,v,L,B)=>{let t=0;for(const[b0,b1,b2,b3]of B){const m=2.6;let a=0,z=L;for(const[q,d,lo,hi]of[[x,u,b0-m,b2+m],[y,v,b1-m,b3+m]]){if(Math.abs(d)<1e-6){if(q<lo||q>hi){a=1;z=0;break}continue}let s=(lo-q)/d,e=(hi-q)/d;if(s>e)[s,e]=[e,s];a=Math.max(a,s);z=Math.min(z,e)}if(a<=z&&a<L*.6)t=Math.max(t,z)}return Math.min(t,L*.45)};
  const sw=1.7,seg=(x,y,a,b,w=sw)=>{segs.push([x,y,a,b]);grow(Math.min(x,a)-1.2,Math.min(y,b)-1.2,Math.max(x,a)+1.2,Math.max(y,b)+1.2);h+=`<path d="M${n1(x)} ${n1(y)}L${n1(a)} ${n1(b)}" stroke="currentColor" stroke-width="${w}" stroke-linecap="round"/>`};
  for(const e of E){const a=P[e.a],b=P[e.b],L=Math.hypot(b.x-a.x,b.y-a.y)||1,u=(b.x-a.x)/L,v=(b.y-a.y)/L,cut=(d,sa=0,sb=0)=>{const x=a.x-v*d,y=a.y+u*d,X=b.x-v*d,Y=b.y+u*d,s=Math.max(exitT(x,y,u,v,L,a.box),sa),z=Math.max(exitT(X,Y,-u,-v,L,b.box),sb);return[x+u*s,y+v*s,X-u*z,Y-v*z]};
    if(e.w){const[x,y,X,Y]=cut(0);segs.push([x,y,X,Y]);grow(X-4.5,Y-4.5,X+4.5,Y+4.5);if(e.w==='^')h+=`<path d="M${n1(x)} ${n1(y)}L${n1(X-v*4)} ${n1(Y+u*4)}L${n1(X+v*4)} ${n1(Y-u*4)}Z" fill="currentColor" stroke="currentColor" stroke-width=".6" stroke-linejoin="round"/>`;else for(let i=1;i<=6;i++){const t=i/6,r=4*t+.3,q=x+(X-x)*t,w=y+(Y-y)*t;h+=`<path d="M${n1(q-v*r)} ${n1(w+u*r)}L${n1(q+v*r)} ${n1(w-u*r)}" stroke="currentColor" stroke-width="1.5"/>`}continue}
    if(e.n===3){for(const d of[0,4,-4])seg(...cut(d,d?1:0,d?1:0));continue}
    if(e.n===2){const nb=i=>E.filter(x=>x!==e&&(x.a===i||x.b===i)).map(x=>P[x.a===i?x.b:x.a]),A=nb(e.a),B=nb(e.b),sd=[...A,...B].reduce((s,q)=>s+Math.sign(Math.round(-v*(q.x-a.x)+u*(q.y-a.y))),0),inner=o.exp?0:A.length&&B.length?(sd||0):(A.length||B.length)===1?sd:0;
      if(inner){const d=5*Math.sign(inner);seg(...cut(0));seg(...cut(d,A.length?3.2:0,B.length?3.2:0))}else if(A.length&&B.length&&!o.exp&&A.length+B.length>2){seg(...cut(0));seg(...cut(5,3.2,3.2))}else{seg(...cut(2.4));seg(...cut(-2.4))}continue}
    seg(...cut(0))}
  // 3. 빈 orbital 찾기
  const dist=(x,y,[a,b,c,d])=>{const L=(c-a)**2+(d-b)**2||1,t=Math.max(0,Math.min(1,((x-a)*(c-a)+(y-b)*(d-b))/L));return Math.hypot(x-a-t*(c-a),y-b-t*(d-b))},rd=(x,y,[a,b,c,d])=>Math.hypot(Math.max(a-x,0,x-c),Math.max(b-y,0,y-d));
  const spot=(p,r,rad,pref,B=p.box)=>{let best=null;const w=B.length?(B[0][2]-B[0][0])/2:0;for(let k=0;k<24;k++){const a=k*Math.PI/12,x=p.x+Math.cos(a)*(rad+Math.max(0,w-5)*Math.abs(Math.cos(a))),y=p.y+Math.sin(a)*rad;let c=0;for(const s of segs)c+=Math.max(0,r+3.4-dist(x,y,s))*6;for(const b of R)c+=Math.max(0,r+1.6-rd(x,y,b))*6;for(const q of P)if(q!==p&&!q.t)c+=Math.max(0,r+4-Math.hypot(q.x-x,q.y-y))*4;c+=pref==null?0:angd(a,pref)*.8;if(!best||c<best[0]-1e-6)best=[c,x,y,a]}return best};
  // 4. 색 무리와 강조
  const GS=GC.map(c=>c.replace(')','s)')),blob=(I,c,w)=>{let z='';for(const e of E)if(I.includes(e.a)&&I.includes(e.b))z+=`<path d="M${n1(P[e.a].x)} ${n1(P[e.a].y)}L${n1(P[e.b].x)} ${n1(P[e.b].y)}" stroke="${c}" stroke-width="${24+w*2}" stroke-linecap="round"/>`;for(const i of I){const p=P[i],b=p.box;z+=b.length>1?`<rect x="${n1(Math.min(b[0][0],b[1][0])-4-w)}" y="${n1(Math.min(b[0][1],b[1][1])-6-w)}" width="${n1(Math.max(b[0][2],b[1][2])-Math.min(b[0][0],b[1][0])+8+w*2)}" height="${n1(Math.max(b[0][3],b[1][3])-Math.min(b[0][1],b[1][1])+11+w*2)}" rx="12" fill="${c}"/>`:`<circle cx="${n1(p.x)}" cy="${n1(p.y)}" r="${12+w}" fill="${c}"/>`;grow(p.x-14,p.y-14,p.x+14,p.y+14)}return z};
  GR.forEach(([I],q)=>{bg+=blob(I,GS[q],1.3)+blob(I,GC[q],0);if(q%2)bg+=`<defs><pattern id="hs${q}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V5" stroke="${GS[q]}" stroke-width="1.6"/></pattern></defs><g opacity=".45">${blob(I,`url(#hs${q})`,0)}</g>`});
  P.forEach((p,i)=>{if(on.has(i)){const b=p.box;if(b.length>1){const x=Math.min(b[0][0],b[1][0])-4,X=Math.max(b[0][2],b[1][2])+4,y=Math.min(b[0][1],b[1][1])-5,Y=Math.max(b[0][3],b[1][3])+5;bg+=`<rect x="${n1(x)}" y="${n1(y)}" width="${n1(X-x)}" height="${n1(Y-y)}" rx="${n1(Math.min(X-x,Y-y)/2)}" fill="var(--mark)" stroke="var(--g2s)" stroke-width="1.3"/>`;grow(x,y,X,Y)}else{bg+=`<circle cx="${n1(p.x)}" cy="${n1(p.y)}" r="12" fill="var(--mark)" stroke="var(--g2s)" stroke-width="1.3"/>`;grow(p.x-12,p.y-12,p.x+12,p.y+12)}}
    // 5. 글자, 전하, 전자쌍
    if(p.t){top+=`<text x="${n1(p.x)}" y="${n1(p.y+5.4)}" text-anchor="middle" font-size="${F}" font-weight="600" fill="${p.col}">${/^[A-Z][a-z]?$/.test(p.t)?p.t:''}</text>`;
      if(p.H)top+=`<text x="${n1(p.hx)}" y="${n1(p.hy+5.4)}" font-size="${F}" font-weight="600" fill="${o.hid&&p.e==='C'?'var(--link)':p.col}">H${p.H>1?`<tspan font-size="10.5" dy="3.4">${p.H}</tspan>`:''}</text>`;
      if(p.c){const bx=p.box[1]&&p.side==='R'?p.box[1]:p.box[0],cand=[[bx[2]+5.5,p.y-6.5]],bad=([x,y])=>segs.some(s=>dist(x,y,s)<7)||R.some(b=>rd(x,y,b)<3.4);let[x,y]=cand[0];if(bad(cand[0])){const l=p.box[1]&&p.side==='L'?p.box[1]:p.box[0],alt=[l[0]-5.5,p.y-6.5];if(!bad(alt))[x,y]=alt;else{const s=spot(p,5,13.5,-Math.PI/4);x=s[1];y=s[2]}}
        top+=`<path d="M${n1(x-3.4)} ${n1(y)}H${n1(x+3.4)}${p.c>0?`M${n1(x)} ${n1(y-3.4)}V${n1(y+3.4)}`:''}" stroke="${p.col}" stroke-width="1.7" fill="none"/>`;R.push([x-3.6,y-3.6,x+3.6,y+3.6]);grow(x-5,y-5,x+5,y+5)}
      if(p.rad){const s=spot(p,3,11.5,dirs[i].length?Math.atan2(-dirs[i].reduce((z,d)=>z+Math.sin(d),0),-dirs[i].reduce((z,d)=>z+Math.cos(d),0)):-Math.PI/2);top+=`<circle cx="${n1(s[1])}" cy="${n1(s[2])}" r="2.6" fill="var(--no)"/>`;R.push([s[1]-4,s[2]-4,s[1]+4,s[2]+4]);grow(s[1]-5,s[2]-5,s[1]+5,s[2]+5)}
      if(o.lp&&('NOSFIBrCl'.includes(p.e)||p.e==='C'&&real[i]<0)){const v={N:5,O:6,C:4,S:6,F:7,Cl:7,Br:7,I:7}[p.e]||0,m=Math.max(0,Math.floor((v-real[i]-p.n-(p.h||0))/2)),D=[...dirs[i]];if(p.H)D.push({R:0,L:Math.PI,D:Math.PI/2,U:-Math.PI/2}[p.side]);
        const opp=D.length?Math.atan2(-D.reduce((z,d)=>z+Math.sin(d),0),-D.reduce((z,d)=>z+Math.cos(d),0)):-Math.PI/2,OF=D.length&&Math.hypot(D.reduce((z,d)=>z+Math.sin(d),0),D.reduce((z,d)=>z+Math.cos(d),0))>.2?[[],[0],[-1,1].map(x=>x*(D.length===1?1.05:.8)),[0,1.57,-1.57]][m]||[]:[];for(let j=0;j<m;j++){const s=spot(p,4,13,OF.length?opp+OF[j]:-Math.PI/2+j*Math.PI),a=s[3];for(const z of[-3,3])top+=`<circle cx="${n1(s[1]-Math.sin(a)*z)}" cy="${n1(s[2]+Math.cos(a)*z)}" r="1.8" fill="${p.col}"/>`;R.push([s[1]-4.5,s[2]-4.5,s[1]+4.5,s[2]+4.5]);grow(s[1]-5,s[2]-5,s[1]+5,s[2]+5)}}}
    if(o.num&&(o.nums?o.nums[i]:p.e==='C')){const s=spot(p,6,13,dirs[i].length?Math.atan2(-dirs[i].reduce((z,d)=>z+Math.sin(d),0),-dirs[i].reduce((z,d)=>z+Math.cos(d),0)):null),no=P.slice(0,i+1).filter(q=>q.e==='C').length;if(p.e==='C')top+=`<circle cx="${n1(p.x)}" cy="${n1(p.y)}" r="2.8" fill="var(--link)"/>`;top+=`<text x="${n1(s[1])}" y="${n1(s[2]+4.6)}" text-anchor="middle" font-size="13" font-weight="700" fill="var(--link)">${o.nums?o.nums[i]:no}</text>`;grow(s[1]-6,s[2]-7,s[1]+6,s[2]+7)}});
  if(o.qs)P.forEach((p,i)=>{const c=o.qs[i]||0,w=o.ans?.[i]||0;if(!c&&!w)return;const s=spot(p,8,19,-Math.PI/4),x=s[1],y=s[2],v=o.ans?w:c,ok=!o.ans||c===w;top+=(v||!ok)?`<circle cx="${n1(x)}" cy="${n1(y)}" r="8" fill="${o.ans?(ok?'var(--ok)':'var(--no)'):v>0?'var(--no)':'var(--link)'}"/><text x="${n1(x)}" y="${n1(y+4.8)}" text-anchor="middle" font-size="14" font-weight="700" fill="var(--bg)">${v>0?'+':v<0?'−':'0'}</text>`:'';R.push([x-8,y-8,x+8,y+8]);grow(x-9,y-9,x+9,y+9)});
  if(o.tap)P.forEach((p,i)=>{top+=`<g class="hit" data-i="${i}" data-e="${p.e}" tabindex="0" role="button" aria-label="${p.e==='C'?'탄소 자리':p.e+' 글자'}"><circle cx="${n1(p.x)}" cy="${n1(p.y)}" r="14" fill="transparent"/></g>`;grow(p.x-15,p.y-15,p.x+15,p.y+15)});
  if(GR.some(([,t])=>t)){const z=GR.map(([,t])=>[...t].reduce((a,c)=>a+(/[가-힣]/.test(c)?12:7),24)),wid=z.reduce((a,b)=>a+b,0),row=wid<=Math.max(200,box[2]-box[0]+20),cx=(box[0]+box[2])/2;let x=row?cx-wid/2:cx-Math.max(...z)/2,y=box[3]+15;GR.forEach(([,t],q)=>{top+=`<circle cx="${n1(x+6)}" cy="${n1(y)}" r="5" fill="${GC[q].replace(')','s)')}"/><text x="${n1(x+15)}" y="${n1(y+4.4)}" font-size="13" font-weight="600" fill="currentColor">${t}</text>`;grow(x,y-8,x+z[q],y+8);if(row)x+=z[q];else y+=18})}
  return{html:bg+h+top,box:[box[0]-1.5,box[1]-1.5,box[2]-box[0]+3,box[3]-box[1]+3]}}
function svgOf(c,z,o={}){const v=document.createElementNS('http://www.w3.org/2000/svg','svg'),b=c.box;v.setAttribute('viewBox',b.map(x=>+x.toFixed(1)).join(' '));v.setAttribute('width',(b[2]*z).toFixed(1));v.setAttribute('height',(b[3]*z).toFixed(1));v.setAttribute('role',o.tap?'group':'img');v.setAttribute('aria-label','분자 구조 그림');v.innerHTML=c.html;return v}
// 여러 분자는 . 으로 이어 한 줄에. 모두 같은 배율
function put2d(el,L,max,cap,o){const G=[];for(const s of L){const g=graph(s);if(!g){el.replaceChildren();el.hidden=true;return false}G.push(compose(g,o))}const W=(el.clientWidth||o.w||300)-26*(L.length-1),z0=Math.min(cap,W/G.reduce((a,c)=>a+c.box[2],0),max/Math.max(...G.map(c=>c.box[3]))),
    // 긴 분자 둘을 나란히 두면 읽을 수 없이 작아지므로, 위아래로 둘 때 훨씬 커지면 쌓음
    zc=L.length===2?Math.min(cap,(el.clientWidth||o.w||300)/Math.max(...G.map(c=>c.box[2])),(max*1.5-18)/G.reduce((a,c)=>a+c.box[3],0)):0,col=zc>z0*1.3,z=col?zc:z0;el.classList.toggle('mcol',col);
  el.replaceChildren(...G.flatMap((c,i)=>[...(i?[Object.assign(document.createElement('i'),{textContent:'+'})]:[]),svgOf(c,z,o)]));if(L.length>1)el.classList.add('mset');el.hidden=false;return true}
const known2d=s=>s.split('.').every(x=>Object.hasOwn(XY,x));
function drawXY(el,s,max,o={}){return known2d(s)&&put2d(el,s.split('.'),max,o.z||(o.big?1.3:1.15),o)}
function drawSet(el,s,max,o={}){return drawXY(el,s,max,{z:1.15,...o})}
// 그림 둘레의 빈 곳을 잘라 내용이 한가운데에 오게 함
function tight(v,b){let q;try{v.setAttribute('width',b[2]);v.setAttribute('height',b[3]);q=v.getBBox()}catch{return}if(!q.width||!q.height)return;v.setAttribute('viewBox',[q.x-5,q.y-5,q.width+10,q.height+10].map(x=>+x.toFixed(1)).join(' '))}
function mol(el,s,max,bare){s=String(s??'').trim();
  if(s[0]==='~'){s=s.slice(1);bare=true}
  if(s[0]==='@'){const v=special(s.slice(1)),b=v.getAttribute('viewBox').split(' ').map(Number);el.replaceChildren(v);el.hidden=false;tight(v,b);const c=v.viewBox.baseVal,W=el.clientWidth||300,wide=v.dataset.wide,mh=wide&&innerHeight>=740&&!window.figFit?Math.max(max,176):max,k=Math.min(mh/c.height,W/c.width,c.width>220?1.15:1.35);v.setAttribute('width',(c.width*k).toFixed(1));v.setAttribute('height',(c.height*k).toFixed(1));v.style.width=v.style.maxHeight='';return}
  if(!s){el.replaceChildren();el.hidden=true;return}fig(el,(bare?'~':'')+s+(s.includes('!')?'':'!'),max)}
// 그림을 종이처럼 돌리고 뒤집음. t.m 뒤집힘, t.r 도. 글자는 늘 바로 섬. 뒤집을 때 쐐기와 점선을 서로 바꾸므로 같은 분자로 남음
function turnG({P,E},t){const a=t.r*Math.PI/180,c=Math.cos(a),s=Math.sin(a);for(const p of P){const x=t.m?-p.x:p.x,y=p.y;p.x=x*c-y*s;p.y=x*s+y*c}if(t.m)for(const e of E)e.w=e.w==='^'?'v':e.w==='v'?'^':e.w}
// 어느 쪽으로 돌려도 크기가 그대로이게 가장 먼 두 원자의 거리로 배율을 정함
const spanG=({P})=>{let d=0;for(const p of P)for(const q of P)d=Math.max(d,Math.hypot(p.x-q.x,p.y-q.y));return d};
function fig(el,code,max,o={}){code=String(code).trim();
  if(code[0]==='@')return mol(el,code,max);if(!code.includes('!')&&!o.tap&&code[0]!=='+')code+='!';
  let[s,fl='',lab3='']=code.split('!');let bare=s[0]==='~';const full=s[0]==='+';if(bare||full)s=s.slice(1);if(fl.includes('n'))bare=true;if(full)s=chem(s).full;
  const exp=full||s.includes('[H]');if(!exp&&s.includes('.')&&!fl&&!lab3)return put2d(el,s.split('.'),max,o.big?1.3:1.15,{bare});
  let g=null;try{g=graph(s)}catch{}if(!g){el.replaceChildren();el.hidden=true;return}const{P,E}=g;if(exp){line(P,E)}if(o.turn)turnG(g,o.turn);const hid=/h/.test(fl),star=(fl.match(/\*([\d,]+)/)||[])[1],heavy=P.map((_,i)=>i).filter(i=>P[i].e!=='H');
  const on=new Set([...(star?star.split(',').map(i=>heavy[+i]):[]),...(/H/.test(fl)?P.map((_,i)=>i).filter(i=>P[i].e==='H'):[])]),GR=lab3?lab3.split(';').map(x=>{const[a,b]=x.split('=');return[a?a.split(',').map(i=>heavy[+i]):[],b]}):[];
  const c=compose(g,{bare,hid,exp,num:/n/.test(fl),nums:/n[\d,]*\d/.test(fl)?fl.match(/n([\d,]+)/)[1].split(','):null,lp:/l/.test(fl),on,GR,tap:o.tap,qs:o.qs,ans:o.ans}),dg=o.turn&&spanG(g)+34,z=o.turn?Math.min(1.3,max/dg,(el.clientWidth||300)/dg):Math.min(o.tap?1.7:o.big?1.3:1.15,max/c.box[3],(el.clientWidth||300)/c.box[2]);el.replaceChildren(svgOf(c,z,o));el.hidden=false}
