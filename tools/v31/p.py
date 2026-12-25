# 버전 30 → 31: 전공책 쪽수와 번호, 변형의 바탕 문제, 자판이 올라와도 그림이 제자리, 이름 쓰기 먼저
import json,re
A='/home/claude/app_v30_backup/';B='/home/claude/app/'
s=open(A+'app.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ── 출처
r("const bkNo=b=>","""// 출처 글: 문제는 번호와 쪽수, 번호가 없는 내용은 절과 쪽수. 쪽수는 책에 인쇄된 것
const bkRef=(b,v)=>{if(!b)return'';if(b[0]==='§')return`전공책 ${b.slice(1)}절 내용, ${BKS[b]}쪽`;const m=/^(\\d+)-(\\d+)([a-j]?)/.exec(b);return m?`전공책 ${m[1]}장 ${m[2]}번${m[3]?` (${m[3]})`:''}${v?'의 변형':''}, ${BKP[m[1]][m[2]-1]}쪽`:''};
// 변형 하나의 바탕 문제: 유형의 것, 또는 그 차례 번호에 따로 적힌 것
const vsOf=(k,i)=>{const x=VSR[k];if(!Array.isArray(x))return x||'';for(const b in x[1])if(x[1][b].split(',').some(p=>{const[a,z=a]=p.split('-');return i>=+a&&i<=+z}))return b;return x[0]},vsNo=k=>{const x=VSR[k];return Array.isArray(x)?x[0]:x||''},vsLike=(k,b)=>{const n=b?.match(/^\\d+-\\d+/)?.[0],x=VSR[k];return n&&(Array.isArray(x)?x[0]===n||n in x[1]:x===n)?1:0};
const bkNo=b=>""")
r("bkSum=()=>bkAll()+Object.values(VF).reduce((a,x)=>a+x[3],0)","bkSum=()=>bkAll()+Object.keys(VCH).reduce((a,c)=>a+bkV(c),0)")
r(";u.q.bv=b.q.bk}return u});","}return u});")
r("const F=fams[i].sort((x,y)=>likeF(b.q,y)-likeF(b.q,x)),u=varPick","const F=fams[i].sort((x,y)=>vsLike(y,b.q.bk)-vsLike(x,b.q.bk)||likeF(b.q,y)-likeF(b.q,x)),u=varPick")
i=s.index("u.q.bv=ch+'-';");s=s.replace("u.q.bv=ch+'-';","")
r("  if(q.bk||q.bv){const[c,n]=(q.bk||q.bv).split('-');box.append(h('p.small.tagv.bkt',null,`${q.bk?'':'변형, '}전공책 ${c}장${n?` ${n}번`:''}${q.bk?'':n?'과 같은 개념':''}`))}box.append(qt,hint);",
  "  const src=q.bk?bkRef(q.bk):q.vk?bkRef(vsOf(q.vk,q.vi),1):'';if(src&&!ex)box.append(h('p.small.tagv.bkt',null,src));box.append(qt,hint);")
r("ts,o=>o.s===6&&/-[TB]/.test(o.id)","ts,o=>o.s>4&&!!o.bk")
r("L=varPick(q,t,[...F].sort((a,b)=>likeF(q,b)-likeF(q,a)))","L=varPick(q,t,[...F].sort((a,b)=>vsLike(b,q.bk)-vsLike(a,q.bk)||likeF(q,b)-likeF(q,a)))")
# 유형 줄: 전공책 화면에서는 바탕 문제의 번호와 쪽수를 함께
r("const famRow=(L,t)=>{","const famRow=(L,t)=>{const at=t==null&&vsNo(L[0])?bkRef(vsNo(L[0])).replace(/^전공책 (\\d+장 )?/,'').replace(' 내용','')+'. ':'';")
r("h('span.small',null,W.length?`약한 유형, ","h('span.small',null,at+(W.length?`약한 유형, ")
r("${sm(k=>VF[k][3])}문제`)),r>=3?","${sm(k=>VF[k][3])}문제`))),r>=3?")
r("const F=q.vk?[q.vk]:q.v||[];if(F.length)return F.slice(0,3)","const F=q.vk?[q.vk]:[...new Set([...(q.bk?Object.keys(VSR).filter(k=>vsLike(k,q.bk)):[]),...(q.v||[])])];if(F.length)return F.slice(0,3)")
r("장 끝 문제를 바탕으로 만들었어요. 숫자는 문제와 변형을 더한 거예요.","문제를 바탕으로 만들었어요. 문제마다 번호와 쪽수가 나와요. PDF로 볼 때는 쪽수에 18을 더하세요.")
# ── 이름 쓰기를 먼저, 그리기는 그 뒤에. 화면의 칸(seg) 1은 이름 쓰기, 2는 그리기
r("for(const b of[1,2])if(!nmFull(k,b,r))return[k,b,r];return[0,1,0]","for(const b of[2,1])if(!nmFull(k,b,r))return[k,b,r];return[0,2,0]")
r("단계마다 첫 묶음의 그리기와 이름 쓰기를","단계마다 첫 묶음의 이름 쓰기와 그리기를")
r("if(b===1&&!nmFull(k,2,j))return['이름 쓰기로',()=>nmRun(k,2,j)];if(j<NMS[k].length-1)return[`${j+2}묶음으로`,()=>nmRun(k,1,j+1)]","if(b===2&&!nmFull(k,1,j))return[NMI(k)[0][6]?'그림 고르기로':'그리기로',()=>nmRun(k,1,j)];if(j<NMS[k].length-1)return[`${j+2}묶음으로`,()=>nmRun(k,2,j+1)]")
r("btn(x[5]||x[6]?'그림 고르기':'그려 보기',cl(()=>nmOne(k,i,1)),'alt eq'),btn('이름 써 보기',cl(()=>nmOne(k,i,2)),'alt eq')","btn('이름 써 보기',cl(()=>nmOne(k,i,2)),'alt eq'),btn(x[5]||x[6]?'그림 고르기':'그려 보기',cl(()=>nmOne(k,i,1)),'alt eq')")
r("p?(nmDone(k,1)<D[7].length?1:2):0","p?(nmDone(k,2)<D[7].length?1:2):0")
r("const D=NMD[k],g=V.seg||0,","const D=NMD[k],g=V.seg?3-V.seg:0,")
r("STRIP(['규칙',pick0?'그림 고르기':'그리기','이름 쓰기'],g,","STRIP(['규칙','이름 쓰기',pick0?'그림 고르기':'그리기'],V.seg||0,")
r("btn(pick0?'그림 고르기 시작':'그리기 시작',nmView(k,1),'go')","btn('이름 쓰기 시작',nmView(k,1),'go')")
r("'이름 보고 그리고, 그림 보고 이름 쓰기'","'그림 보고 이름 쓰고, 이름 보고 그리기'")
r("flatMap((x,i)=>[1,2].filter(","flatMap((x,i)=>[2,1].filter(")
# ── 자판: 답을 적는 문제는 처음부터 위로 붙여, 자판이 올라와도 그림이 움직이지 않음
r("  if(!g&&!ex)sec.append(h('button.link.dk'","  if(!g&&(q.type==='name'||q.type==='number'&&!act)){sec.classList.add('kb');const f=sec.querySelector('form.num'),n=sec.querySelector('.nmp'),b=h('div.kbx');f.replaceWith(b);b.append(f);if(n)b.append(n)}\n  if(!g&&!ex)sec.append(h('button.link.dk'")
# 적은 이름의 분자는 문제 그림 옆에 나란히
r("oth.replaceChildren();oth.hidden=!q.oth;if(q.oth){const m=h('div.mol');oth.append(m);fig(m,'~'+q.oth+'!',72)}","const qm=sec.querySelector('.qm');sec.querySelector('.nmtw')?.replaceWith(qm);if(q.oth&&qm){const w=h('div.nmtw'),m=h('div.mol');qm.replaceWith(w);w.append(h('figure',null,qm,h('figcaption',null,'문제')),h('figure',null,m,h('figcaption',null,'적은 이름')));const z=innerHeight<700?46:96;fig(m,'~'+q.oth+'!',z);fig(qm,'~'+q.smiles+'!',z)}")
r(",oth=h('div.fig.nmo',{hidden:!q.oth})","");r("sec.append(tell,oth,h('form","sec.append(tell,h('form")
r("show();inp.select();fit();sec.querySelector('.nmp')?.scrollIntoView({block:'nearest'});return}","show();inp.select();kbSync();return}")
r("addEventListener('resize',fit);","""addEventListener('resize',fit);
// 자판이 올라오면 앱의 높이를 보이는 만큼으로 줄이고, 브라우저가 화면을 밀어 올린 만큼 되돌려 놓음
let KB=false;function kbSync(){const a=$('#app'),w=window.visualViewport,e=document.activeElement,s=e?.closest?.('.quiz.kb');if(!w||!a)return;const on=!!s&&(innerHeight-w.height>120||innerHeight<460);
  if(on){KB=true;a.classList.add('kbon');a.style.height=Math.round(w.height)+'px';if(scrollY)scrollTo(0,0);a.style.transform=w.offsetTop>1?`translateY(${Math.round(w.offsetTop)}px)`:'';const m=a.querySelector('.mid');if(m)m.scrollTop=0}
  else if(KB){KB=false;a.classList.remove('kbon');a.style.height=a.style.transform='';if(!s)fit()}}
window.visualViewport?.addEventListener('resize',kbSync);window.visualViewport?.addEventListener('scroll',kbSync);addEventListener('focusin',()=>requestAnimationFrame(kbSync));addEventListener('focusout',()=>setTimeout(kbSync,60));
""")
# 그림을 키우는 것은 자판이 올라올 자리(아래 300)를 남길 때만
r("for(const v of[1.3,1.2,1.1]){z(v);if(ok())return}","for(const v of[1.3,1.2,1.1]){z(v);if(ok()&&(!s.matches('.kb')||s.querySelector('.kbx').getBoundingClientRect().bottom<=innerHeight-300))return}")
open(B+'app.js','w').write(s)
# ── 장 묶음을 바탕 문제의 장으로
v=open(A+'vbn.js').read();m=re.search(r'const VCH=(\{.*?\});?\n',v+'\n');src=open(B+'vsrc.js').read();VSR=json.loads(re.search(r'const VSR=(\{.*\});',src)[1]);old=json.loads(m[1]);seq=[k for c in old for k in old[c]]+[k for k in VSR]
seq=list(dict.fromkeys(seq));new={c:[] for c in map(str,range(1,32))}
for k in seq:
    x=VSR[k];x=x[0] if isinstance(x,list) else x
    if x:new[re.match(r'§?(\d+)',x)[1]].append(k)
print({c:len(x) for c,x in new.items()},'옮긴 유형',sum(1 for c in old for k in old[c] if k not in new[c]),'빈 장',[c for c in new if not new[c]])
v=v.replace(m[1],json.dumps(new,separators=(',',':')));open(B+'vbn.js','w').write(v)
# ── 화면
t=open(A+'index.html').read()
def q(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
q('<script src="vbn.js"></script>','<script src="vbn.js"></script><script src="vsrc.js"></script>')
i=t.index('@media(max-height:460px){#app:has(.nmf) .ask');j=t.index('.nmm{height:36px')
t=t[:i]+""".quiz.kb{gap:12px;padding-top:8px}.quiz.kb>.stem{flex:none;justify-content:flex-start;gap:8px;padding-top:0}.quiz.kb::before,.quiz.kb::after{content:none!important}.kbx{display:grid;gap:8px;flex:none;background:var(--bg)}.kb>.hintbox{margin:0}.kb>.dk{margin-top:auto}.nmtw{display:grid;grid-template-columns:1fr 1fr;gap:8px}.nmtw figure{margin:0;display:grid;justify-items:center;align-content:end;gap:4px;min-width:0}.nmtw .mol{width:100%}.kbon .ask,.kbon .quiz .dk,.kbon .bar.pbar~.ask{display:none}.kbon .kbx{position:sticky;bottom:0;padding-bottom:8px;margin-bottom:-8px}.kbon .kb>.hintbox{padding-block:8px}.kbon .nmp .alt{min-height:44px}@media(max-height:699px){.quiz.kb{gap:8px}.kb>.hintbox{padding-block:6px!important;line-height:1.4}}"""+t[j:]
open(B+'index.html','w').write(t)
