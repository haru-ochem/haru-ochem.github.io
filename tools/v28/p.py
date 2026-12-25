import re
A='/home/claude/app/';B='/home/claude/app_v27_backup/'
a=open(B+'app.js').read()
def r(o,n,c=1):
    global a
    assert a.count(o)==c,(a.count(o),o[:100]); a=a.replace(o,n)
ui=open('/home/claude/v28/nm_ui.js').read()
i=a.index('// ───────── 이름과 구조: 이름을 보고');j=a.index('// 적은 이름 채점: 띄어쓰기')
a=a[:i]+ui+a[j:]
r("(k)nmE" if False else "for(const n of[x[1],...x[2],...(x[6]?[]:[])]){","for(const n of[x[1],...x[2]]){")
# 방향을 적지 않은 문제에 E, Z를 적었으면 뼈대만 봄
r("  const o=nmX().get(z);","  if(!/^\\(?[EZ]\\)?-|^(cis|trans)-/i.test(q.name)&&/^\\(?[EZ]\\)?-|^(cis|trans)-/i.test(v.trim())&&A.some(n=>nmN(n)===nmZ(v)))return{s:1,m:'맞아요. 이 단계에서는 방향(E, Z)을 빼고 적어도 돼요.'};\n  const o=nmX().get(z);")
# 기록
r("nm:{},rev:0}","nm:{},nr:{},rev:0}")
r("(G.nm??={})[k]=(G.nm[k]||0)|mine.nm[k];","(G.nm??={})[k]=(G.nm[k]||0)|mine.nm[k];G.nr={...mine.nr,...G.nr};")
r("if(q.nm!=null){if(ok)(G.nm??={})[q.name]=(G.nm[q.name]||0)|(q.type==='name'?2:1)}else","if(q.nm!=null)nmMark(q,ok,s.slot?.re);else")
r("nm:clone(G.nm||{})};","nm:clone(G.nm||{}),nr:clone(G.nr||{})};")
r("G.nm=s.undo.nm;","G.nm=s.undo.nm;G.nr=s.undo.nr;")
r("if(word||pl||s.slot?.re);else if(!ok)","if(word||pl||s.slot?.re||q.nm!=null&&!k);else if(!ok)")
r("if(s.kd==='rev'&&g&&!g.ok&&s.slot&&!s.slot.re){const x=varNow(s.q,s.qt);","if((s.kd==='rev'||s.kd==='nm'&&!s.nr?.one)&&g&&!g.ok&&s.slot&&!s.slot.re){const x=s.kd==='nm'?null:varNow(s.q,s.qt);")
r("!((s.mode==='les'||s.kd==='rev')&&!g.ok&&!s.slot?.re)","!((s.mode==='les'||s.kd==='rev'||s.kd==='nm'&&!s.nr?.one)&&!g.ok&&!s.slot?.re)")
r("s.slot?.ag?'틀린 유형을 한 번 더'","s.slot?.re&&s.kd==='nm'?'방금 틀린 문제를 한 번 더':s.slot?.ag?'틀린 유형을 한 번 더'")
# 결과
r("s.kd==='nm'?s.nr[2]?(S=null,render()):nmRun(s.nr[0],s.nr[1]):","")
r("s.kd?[s.nr?.[2]?'목록으로':'계속하기',()=>s.kd==='bk'","s.kd==='nm'?nmMore(s.nr):s.kd?['계속하기',()=>s.kd==='bk'")
r("bad.length?'틀린 문제는 내일 다시 나와요':'모두 맞혔어요'","s.kd==='nm'?wrongN?`틀린 ${wrongN}개를 모아 두었어요. 내일 다시 볼 차례예요`:'모두 맞혔어요':bad.length?'틀린 문제는 내일 다시 나와요':'모두 맞혔어요'")
r("  const title=bz?`${ok}개 맞혔어요`","  const wrongN=L1.filter(x=>!x.ok).length,canS=s.kind==='drill'&&!bz&&!rev&&!s.vp&&s.mode==='review'&&L1.length>1&&L1.every(x=>x.q.g!=='w');\n  const title=bz?`${ok}개 맞혔어요`")
r("!s.vp&&!up&&!unit&&!bz&&!rev&&bad.length>0","!s.vp&&!up&&!unit&&!bz&&!rev&&s.kd!=='nm'&&bad.length>0")
r("home,more?'alt':'go'),more&&btn(...more)))}","home,more?'alt':'go'),more&&btn(...more)))}")
r("    h('div.nav.same',null,btn(s.kind==='var'&&s.from?","    h('div.nav.same',null,canS?btn('순서 섞어 다시 풀기',()=>again(s),more?'alt':'go'):btn(s.kind==='var'&&s.from?")
r("function Result(){","// 방금 푼 문제를 그대로, 순서만 섞어서\nconst again=s=>{const L=s.log.filter(r=>!r.re);dir=1;let Q=shuffle(L);if(Q.length>1&&Q[0]===L[0])Q.push(Q.shift());S=fresh('review',{title:s.title,kind:'drill',kd:s.kd,act:s.act,part:null,nr:s.nr,rd:s.rd,ut:s.ut,ch:s.ch,bm:s.bm,vf:s.vf,from2:s.from2,ag2:1,queue:Q.map(r=>({topic:r.t,q:{...mix(pure(r.q)),step:r.q.step}}))});load()};\nfunction Result(){")
# 틀린 문제 다시: 이름과 구조에서 온 것은 그 자리로 돌아감
r("kind:'drill',rd:1,ut:s.kind==='unit'?s.ct:s.ut,","kind:'drill',rd:1,kd:s.kd==='nm'?'nm':undefined,nr:s.kd==='nm'?s.nr:undefined,ut:s.kind==='unit'?s.ct:s.ut,")
r("([r])=>!r.ok&&!r.re)","([r])=>!r.ok&&!r.re)",a.count("([r])=>!r.ok&&!r.re)"))
# 색을 입힌 그림과 조각 풀이
r("(q.open?'!h':g&&q.nf?'!n'+q.nf:'!')","(q.open?'!h':g&&q.nm!=null?nmFig([0,0,0,0,q.nf,0,0,q.nc],1).slice(2):'!')")
r("fig(m,nmFig([q.smiles,0,0,0,g&&q.nf]),120)","fig(m,nmFig([q.smiles,0,0,0,g&&q.nf,0,0,g&&q.nc],1),120)")
r("fig(right,'~'+q.target+'!'+(q.nf?'n'+q.nf:''),96)","fig(right,q.nm!=null?nmFig([q.target,0,0,0,q.nf,0,0,q.nc],1):'~'+q.target+'!',96)")
r("[nmFig([q.target||q.smiles||q.options?.[q.answer]?.s,0,0,0,q.nf]),110]","[nmFig([q.target||q.smiles||q.options?.[q.answer]?.s,0,0,0,q.nf,0,0,q.nc],1),110]")
r("inl&&h('ol.sol',null,st.map(x=>h('li',{richc:x})))","inl&&(q.nm!=null?nmParts([0,0,0,st,0,0,0,q.nc,q.nk]):h('ol.sol',null,st.map(x=>h('li',{richc:x}))))")
r("h('h2.sec.s1',null,'풀이'),fig0,h('ol.sol',null,st.map(x=>h('li',{richc:x})))","h('h2.sec.s1',null,'풀이'),fig0,q.nm!=null?nmParts([0,0,0,st,0,0,0,q.nc,q.nk]):h('ol.sol',null,st.map(x=>h('li',{richc:x})))")
r("'이름 보고 그리고, 그림 보고 이름 쓰기',exGo('nm'))","'이름 보고 그리고, 그림 보고 이름 쓰기',exGo('nm'),nmWrong().length?`틀린 것 ${nmWrong().length}`:null)")
open(A+'app.js','w').write(a)
d=open(B+'draw.js').read()
def rr(s,o,n): assert s.count(o)==1,(s.count(o),o); return s.replace(o,n)
d=rr(d,"return[a.split(',').map(i=>heavy[+i]),b]","return[a?a.split(',').map(i=>heavy[+i]):[],b]")
d=rr(d,"if(GR.length){const z=","if(GR.some(([,t])=>t)){const z=")
open(A+'draw.js','w').write(d)
t=open(B+'tools.js').read()
t=rr(t,"const nmFind=g=>{const k=[...g.e].sort().join('');","const nmFind=g=>{const k=[...g.e].sort().join(''),nh=g.e.length;")
t=rr(t,"if(!/[\\/\\\\]/.test(x[0])){","if(!/[\\/\\\\]/.test(x[0])&&(x[0].match(/[A-Z]/g)||[]).length===nh){")
open(A+'tools.js','w').write(t)
x=open(B+'index.html').read()
css=""".nmi b.en,.nmf1 b.en{color:inherit}.nmc p{margin:0}.nm2{margin-block:-8px}.nm2 .item{min-height:48px}.nmh input[type=search]{min-height:48px;border-radius:12px;flex:none}.nmf1 .mol{width:88px;flex:none;height:44px;display:flex;align-items:center;justify-content:center}.nmf1 b.en{overflow-wrap:anywhere}.nmd{width:88px;flex:none;display:grid;place-items:center;color:var(--soft)}.nmd svg{width:22px;height:22px}
.nmr{display:grid;gap:12px;margin:0;padding:0;list-style:none}.nmr li{display:grid;grid-template-columns:32px 1fr;gap:12px;margin:0;line-height:1.55}.nmr li b{color:var(--link)}
.nmu{display:grid;gap:8px;margin:0;padding:0;list-style:none}.nmu li{display:grid;grid-template-columns:minmax(96px,38%) 1fr;gap:12px;line-height:1.5}.nmu li.w{grid-template-columns:1fr}.nmu b{font-weight:600;overflow-wrap:anywhere}.nd{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:8px;vertical-align:1px;background:var(--link)}.nd.f{background:var(--g1s)}.nd.s{background:var(--g2s)}.nd.m{background:none;box-shadow:inset 0 0 0 2px var(--link)}
.nmx.sh{border:0;padding:0}.nmx.sh .nav{padding-top:8px}.nms .tcs .nav{padding:12px 0 8px}.nms .tcs .list .item:first-child{border-top:0}.nms .tcp{min-height:52px}.nmg .w{border-color:var(--no)}.late{color:var(--no)!important}.res .nmu{padding-top:4px}
"""
k=x.rindex('</style>');x=x[:k]+css+x[k:]
x=rr(x,'.nmx li{display:grid;grid-template-columns:minmax(80px,auto) 1fr;gap:16px;line-height:1.5}.nmx li b{color:var(--link);font-weight:600}.nmx li>span:only-child{grid-column:1/-1}','')
x=rr(x,'.nmx ul{display:grid;gap:8px;margin:0;padding:0;list-style:none}','')
open(A+'index.html','w').write(x)
print('ok')
