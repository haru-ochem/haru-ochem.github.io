// ───────── 눌러 보는 주기율표와 pKa 사다리 ─────────
// 원소: 기호 주기 족 전기음성도 공유 반지름(pm). 전기음성도는 McMurry 10판 값
const ELS=`H 1 1 2.1 31/Li 2 1 1.0 128/Be 2 2 1.6 96/B 2 13 2.0 84/C 2 14 2.5 76/N 2 15 3.0 71/O 2 16 3.5 66/F 2 17 4.0 57/Na 3 1 0.9 166/Mg 3 2 1.2 141/Al 3 13 1.5 121/Si 3 14 1.8 111/P 3 15 2.1 107/S 3 16 2.5 105/Cl 3 17 3.0 102/K 4 1 0.8 203/Ca 4 2 1.0 176/Ga 4 13 1.6 122/Ge 4 14 1.8 120/As 4 15 2.0 119/Se 4 16 2.4 120/Br 4 17 2.8 120/Rb 5 1 0.8 220/Sr 5 2 1.0 195/In 5 13 1.7 142/Sn 5 14 1.8 139/Sb 5 15 1.9 139/Te 5 16 2.1 138/I 5 17 2.5 139/Sc 4 3 1.3 170/Ti 4 4 1.5 160/V 4 5 1.6 153/Cr 4 6 1.6 139/Mn 4 7 1.5 139/Fe 4 8 1.8 132/Co 4 9 1.9 126/Ni 4 10 1.9 124/Cu 4 11 1.9 132/Zn 4 12 1.6 122/Y 5 3 1.2 190/Zr 5 4 1.4 175/Nb 5 5 1.6 164/Mo 5 6 1.8 154/Tc 5 7 1.9 147/Ru 5 8 2.2 146/Rh 5 9 2.2 142/Pd 5 10 2.2 139/Ag 5 11 1.9 145/Cd 5 12 1.7 144/La 6 3 1.0 207/Hf 6 4 1.3 175/Ta 6 5 1.5 170/W 6 6 1.7 162/Re 6 7 1.9 151/Os 6 8 2.2 144/Ir 6 9 2.2 141/Pt 6 10 2.2 136/Au 6 11 2.4 136/Hg 6 12 1.9 132/He 1 18 0 0/Ne 2 18 0 0/Ar 3 18 0 0`.split('/').map(x=>x.split(' ')).map(([s,p,g,e,r])=>({s,p:+p,g:+g,e:+e,r:+r}));
const ELX=Object.fromEntries(ELS.map(x=>[x.s,x]));
// 외울 원소: 1~20번과 앱 문제에 아주 자주 나오는 Br, I. 나머지는 참고용이라 값이 늘 보임
const ELM=new Set('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Br I'.split(' ')),elV=x=>x.s==='He'?2:x.g<3?x.g:x.g-10,elMet=x=>x.g>2&&x.g<13||x.g<3&&x.s!=='H'||['Al','Ga','In','Sn'].includes(x.s);
const ELK={e:['전기음성도',x=>x.e.toFixed(1),x=>(x.e-.7)/3.3,'오른쪽 위로 갈수록 커요'],r:['원자 크기',x=>String(x.r),x=>(x.r-31)/190,'왼쪽 아래로 갈수록 커요(반지름, pm)'],v:['원자가 전자',x=>String(elV(x)),x=>elV(x)/9,'같은 족은 수가 같아요']};
// 기호는 글자 이름대로 읽어 조사를 붙임(Cl이, N이, O가)
const elJ=s=>s+(/[lmnr]$/i.test(s)?'이':'가');
// 자리로 까닭을 말함. 자리만으로 정할 수 없으면 빈 글
const elWhy=(a,b,k)=>{const u=k==='e',hi=a[k]>b[k]?a:b,lo=hi===a?b:a;if(a[k]===b[k])return'';
  if(a.p===b.p&&(hi.g>lo.g)===u)return`같은 주기에서 ${elJ(hi.s)} 더 ${u?'오른쪽':'왼쪽'}`;if(a.g===b.g&&(hi.p<lo.p)===u)return`같은 족에서 ${elJ(hi.s)} 더 ${u?'위':'아래'}`;
  return(u?hi.g>lo.g&&hi.p<lo.p:hi.g<lo.g&&hi.p>lo.p)?`${elJ(hi.s)} 더 ${u?'오른쪽 위':'왼쪽 아래'}`:''};
// 빈칸에 적을 두 줄: [굵게, 작게]
function elSay(st){const[a,b]=st.sel.map(s=>ELX[s]),K=ELK[st.k],k=st.k;if(!a)return[st.all?'칸 둘을 누르면 비교해요':'누르면 값이 나오고, 다시 누르면 가려져요',K[3]];
  if(!b){const d=a.e-2.5;return k==='e'?[`${a.s} ${K[1](a)}`,a.s==='C'?'비교의 기준. 하나 더 눌러 보세요':Math.abs(d)<.45?'C와 비슷해서 거의 치우치지 않아요':d>0?'C와 붙으면 C가 δ+':'C와 붙으면 C가 δ−']:k==='r'?[`${a.s} ${a.r} pm`,`C의 ${(a.r/76).toFixed(1)}배`]:[`${a.s} ${elV(a)}개`,a.g===18?'바깥 껍질이 다 차서 안정해요':a.s==='H'?'결합 1개':elV(a)<4?`전자 ${elV(a)}개를 내놓거나 나눠요`:`결합 ${8-elV(a)}개, lone pair ${elV(a)-4}쌍`]}
  if(k==='v')return[`${a.s} ${elV(a)}개, ${b.s} ${elV(b)}개`,a.g===b.g?'같은 족이라 반응도 닮았어요':K[3]];if(k==='r')return[`${a.s} ${a.r}, ${b.s} ${b.r} pm`,elWhy(a,b,k)||'크기가 비슷해요'];
  const[lo,hi]=a.e<=b.e?[a,b]:[b,a],d=Math.round((hi.e-lo.e)*10)/10,m=elMet(a)&&elMet(b);return[d<.5||m?`${lo.s}–${hi.s}  차이 ${d.toFixed(1)}`:`${lo.s} δ+ → ${hi.s} δ−  차이 ${d.toFixed(1)}`,m?'둘 다 금속이라 공유결합이 아니에요':d<.5?'nonpolar covalent. 거의 안 치우쳐요':d<=2?`polar covalent. 전자가 ${hi.s} 쪽으로`:'2보다 커서 ionic']}
// o.all: 처음부터 모두 보임(표 모음). o.full: 값 바꾸기, 전이 금속, 순서 맞히기까지. o.hot: 수업에서 볼 원소
function elTab(o={}){const st=o.st||{};if(!st.on)Object.assign(st,{k:'e',on:new Set(),sel:[],tm:0,q:null});st.all=!!o.all;const box=h('div.elt');
  const cell=x=>{const q=st.q,rf=!ELM.has(x.s),vis=q?q.end&&q.L.includes(x.s)||q.done.includes(x.s)||q.bad.includes(x.s):rf||st.all||st.on.has(x.s),K=ELK[st.k],n=q?q.done.indexOf(x.s):-1,off=q&&!q.L.includes(x.s);
    return h('button'+(rf?'.rf':'')+(vis?'.vs':'')+(st.sel.includes(x.s)&&!q?'.elp':'')+(off?'.eld':'')+(q&&!off&&!vis?'.elq':'')+(q?.bad.includes(x.s)&&n<0?'.elx':'')+(!q&&!vis&&o.hot?.includes(x.s)?'.hot':''),{'aria-label':x.s+(vis?' '+K[1](x):', 가려짐'),'aria-pressed':String(vis),disabled:!!off,css:vis&&!rf?`--p:${Math.round(8+Math.max(0,K[2](x))*50)}%`:null,on:()=>tap(x.s)},n>=0&&h('em',null,String(n+1)),h('b',null,x.s),vis&&h('span',null,K[1](x)))};
  const deal=()=>{const u=st.k==='e',P=ELS.filter(x=>ELM.has(x.s)&&x.g<18);for(let i=0;i<400;i++){const L=shuffle([...P]).slice(0,4).sort((a,b)=>b[st.k]-a[st.k]);if(L.every((x,j)=>!j||L[j-1][st.k]-x[st.k]>(u?.25:8))){const W=L.map(x=>x.s);if(W.join()===st.was)continue;st.was=W.join();st.q={L:W,done:[],bad:[],end:0,one:null};return}}};
  const tap=s=>{const q=st.q;if(q){if(q.end||q.done.includes(s))return;const w=q.L[q.done.length],ok=s===w;q.no=ok?null:s;if(ok){q.done.push(s);if(q.done.length===3){q.done=[...q.L];q.end=1}}else if(!q.bad.includes(s)){q.bad.push(s);q.one??=[s,w]}SOUND.play(ok?'right':'wrong');buzz(ok);return draw()}
    const rf=!ELM.has(s),own=!rf&&!st.all,shown=own?st.on.has(s):st.sel.includes(s);if(shown){if(own)st.on.delete(s);st.sel=st.sel.filter(x=>x!==s)}else{if(own)st.on.add(s);st.sel=[...st.sel.filter(x=>x!==s).slice(-1),s]}SOUND.play('click',0);draw()};
  const say2=()=>{const q=st.q;if(!q)return elSay(st);const K=ELK[st.k];if(q.end){const[a,b]=(q.one||[]).map(s=>ELX[s]);return[q.L.join(' > '),a?elWhy(a,b,st.k)||`${a.s}와 ${b.s}는 자리만으로 몰라요. 값을 외워요`:'한 번에 맞혔어요']}
    return[st.k==='e'?'Most to least electronegative':'Largest to smallest',q.no?`${q.no} ${K[1](ELX[q.no])}보다 큰 것이 남았어요`:'큰 것부터 차례로 누르세요']};
  const draw=()=>{const v=st.k==='v',tm=st.tm&&!v&&!st.q,G0=tm?[3,4,5,6,7,8,9,10,11,12]:v?[1,2,13,14,15,16,17,18]:[1,2,13,14,15,16,17],R0=tm?[4,5,6]:[1,2,3,4,5],[a,b]=say2(),note=h('p.els',{role:'status'},h('b',{lang:st.q&&!st.q.end?'en':null},a),h('span',null,b)),K=[];
    if(tm)K.push(note);for(const p of R0)for(const g of G0){if(!tm&&p===1&&g===2){K.push(note);continue}if(!tm&&p===1&&g>2&&g<18)continue;const x=ELS.find(x=>x.p===p&&x.g===g);K.push(x&&(x.g<18||v)?cell(x):h('i'))}
    box.replaceChildren(...[o.full&&h('div.segc',{role:'group','aria-label':'볼 값'},Object.entries(ELK).map(([k,x])=>h('button'+(k===st.k?'.on':''),{'aria-pressed':String(k===st.k),on:()=>{if(k===st.k)return;st.k=k;st.on=new Set();st.sel=[];st.q=null;draw()}},x[0]))),
      h('div.elg'+(tm?'.tm':v?'.v':''),null,K),
      o.full&&!v&&h('div.chips.elc',null,st.q?[h('button',{on:()=>{st.q=null;draw()}},'그만하기'),h('button.on',{disabled:!st.q.end,on:()=>{deal();draw()}},'다음 문제')]:[h('button',{on:()=>{st.tm=st.tm?0:1;st.sel=[];draw()}},st.tm?'주요 원소 보기':'전이 금속 보기'),h('button',{on:()=>{st.sel=[];deal();draw()}},'순서 맞히기')]),
      o.full&&h('p.small',null,tm?'전이 금속은 참고용이에요. 외우지 않아도 돼요.':'흐린 원소는 참고용이에요. 외우지 않아도 돼요.')].filter(Boolean))};
  draw();return box}
// pKa 사다리. 위로 갈수록 강산. 왼쪽에서 산, 오른쪽에서 염기를 하나씩 고르면 반응이 어느 쪽으로 가는지 보여 줌
const LADL=[['HCl','−7','Cl⁻'],['CH3COOH','5','CH3COO⁻'],['NH4⁺','9','NH3'],['H2O','16','OH⁻'],['HC≡CH','25','HC≡C⁻'],['NH3','36','NH2⁻']],SUPN=n=>[...String(Math.abs(n))].map(c=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[c]).join('');
const pkN=v=>{const n=String(v).replace(/−/g,'-').split('~').map(Number);return n.reduce((a,b)=>a+b,0)/n.length};
function pkaLad(R,o={}){const st=o.st||{},find=(k,v)=>Math.max(0,R.findIndex(r=>r[k]===v));if(st.a==null){st.a=find(0,'HC≡CH');st.b=find(2,'OH⁻')}const box=h('div.lad');
  const draw=()=>{const A=R[st.a],B=R[st.b],d=pkN(B[1])-pkN(A[1]),n=Math.round(d),same=st.a===st.b,go=d>0,nb=x=>h('b',{rich:x}),lo=Math.min(st.a,st.b),hi=Math.max(st.a,st.b);
    const pick=(k,i)=>()=>{if(st[k]===i)return;st[k]=i;SOUND.play('click',0);draw()};
    box.replaceChildren(h('div.ladr'+(o.stick?'.stk1':''),{role:'status'},same?h('p.lads',null,h('b',null,'같은 짝이에요'),h('span',null,'H⁺가 오가도 달라지는 것이 없어요.')):[h('div.mol',{html:PICS.eq(`${A[0]} + ${B[2]}|${A[2]} + ${B[0]}|${n===0?'m':go?'r':'l'}`).outerHTML}),h('p.lads',null,h('b.'+(n===0?'eq':go?'ok':'no'),{rich:n===0?'세기가 거의 같아요':go?`산이 더 위에 있어서 잘 가요`:'산이 더 아래에 있어서 거의 안 가요'}),h('span',{rich:`${B[0]}의 pKa에서 ${A[0]}의 pKa를 빼면 ${n<0?'−':''}${Math.abs(n)}, K는 약 10${n<0?'⁻':''}${SUPN(n)}`}))]),
      h('div.ladh',{'aria-hidden':'true'},h('span',null,'산, H⁺를 줘요'),h('span',{rich:'pKa'}),h('span',null,'염기, H⁺를 받아요')),
      h('div.ladg',null,R.map((r,i)=>[h('button'+(i===st.a?'.on':''),{'aria-pressed':String(i===st.a),'aria-label':`산 ${r[0]}, pKa ${r[1]}`,on:pick('a',i)},nb(r[0])),h('i'+(!same&&i>=lo&&i<=hi?go?'.g':'.b':''),{'aria-hidden':'true'},r[1]),h('button'+(i===st.b?'.on':''),{'aria-pressed':String(i===st.b),'aria-label':`염기 ${r[2]}, 짝산 ${r[0]}`,on:pick('b',i)},nb(r[2]))])))};
  draw();return box}
// 수업 그림 자리에 넣음: @eneg:원소들, @ladder. 고른 칸은 그 화면을 떠날 때까지 남음
const tapFig=code=>{if(code.startsWith('@iso:')){const[,id,t]=code.split(':');return isoTry(id,t)}const own=S||V,k=(S?.card??'')+'.'+(S?.step??'')+code,M=own.tf??={},st=M[k]??={};if(code.startsWith('@eneg'))return elTab({st,hot:code.slice(6).split(',')});if(code==='@ladder')return pkaLad(innerHeight<700?LADL.filter(r=>!['HCl','NH4⁺'].includes(r[0])):LADL,{st});return null};
