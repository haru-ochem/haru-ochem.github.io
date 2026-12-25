import re,shutil
A='/home/claude/app/';B='/home/claude/app_v27a_backup/'
for f in ['app.js','draw.js','tools.js','index.html']: shutil.copy(B+f,A+f)
def rd(f): return open(A+f).read()
a=rd('app.js')
def r(o,n,c=1):
    global a
    assert a.count(o)==c,(a.count(o),o[:90]); a=a.replace(o,n)
P=open('/home/claude/v27/nm.part.js').read()
P=P.replace("`${v.trim()}는 다른 분자의 이름이에요. 적은 이름의 분자를 그리면 아래 그림이에요.`","'적은 이름은 다른 분자의 이름이에요. 그 분자의 그림과 견줘 보세요.'")
P=P.replace("`맞아요. ${q.name}라고도 해요.`","'정확해요. 위의 이름도 같은 분자를 가리켜요.'").replace("고른 것은 ${y[1]}예요.","고른 것은 ${y[1]}${nmE(y[1])}.")
r("// ───────── 자료 ─────────\n",P+"// ───────── 자료 ─────────\n")
r("var:PVar,book:PBook}[V.p]","var:PVar,book:PBook,nm:PNm}[V.p]")
r("      ROW('M4 6h9M4 12h9M4 18h9M17 5v14M14 16l3 3 3-3','골라 풀기'","      ROW('M9 5l6 3.500v7L9 19l-6-3.500v-7zM15 8.500l5-3','이름과 구조',nmAll()?`${nmAll()} / ${nmSum.toLocaleString()}개`:'이름 보고 그리고, 그림 보고 이름 쓰기',exGo('nm')),\n      ROW('M4 6h9M4 12h9M4 18h9M17 5v14M14 16l3 3 3-3','골라 풀기'")
r("last:{},rev:0}","last:{},nm:{},rev:0}")
r("G[k]={...mine[k],...G[k]};","G[k]={...mine[k],...G[k]};for(const k in mine.nm||{})(G.nm??={})[k]=(G.nm[k]||0)|mine.nm[k];")
# 채점
r("if(!word&&!pl){const st=G.stats","if(q.nm!=null){if(ok)(G.nm??={})[q.name]=(G.nm[q.name]||0)|(q.type==='name'?2:1)}else if(!word&&!pl){const st=G.stats")
r("mm:clone(G.mm)};","mm:clone(G.mm),nm:clone(G.nm||{})};")
r("G.mm=s.undo.mm;","G.mm=s.undo.mm;G.nm=s.undo.nm;")
r("'say','dk','col'])","'say','dk','col','try1','oth'])")
r("delete s.q.say;delete s.q.dk;","delete s.q.say;delete s.q.dk;delete s.q.try1;delete s.q.oth;if(s.q.nm!=null)delete s.q.w;")
# 문제 화면
r("matchUI}[q.type]","matchUI,name:nameUI}[q.type]")
r("if(q.type!=='rank'&&q.type!=='match')sec","if(!['rank','match','name'].includes(q.type))sec")
r("h('p.hintbox',{richc:q.hinted<2&&q.hint","h('p.hintbox',{richc:q.nm!=null?'힌트: '+q.st.slice(0,q.hinted).join(' '):q.hinted<2&&q.hint")
r("const hintOff=(!q.hint","const hintOff=q.nm!=null?(q.hinted||0)>=q.st.length:(!q.hint")
r("if(!q.hint)q.hinted=2;if(q.hinted===2&&q.options)","if(!q.hint)q.hinted=2;if(q.hinted===2&&q.options&&q.nm==null)")
r("dr=()=>{fig(m,(q.open?'':s.qt===1?'~':'')+q.smiles+(q.open?'!h':'!'),96)","dr=()=>{fig(m,(q.open?'':s.qt===1||q.nm!=null?'~':'')+q.smiles+(q.open?'!h':g&&q.nf?'!n'+q.nf:'!'),q.nm!=null?120:96)")
r("else later.push(()=>mol(m,q.smiles,96,s.qt===1))","else if(q.nm!=null)later.push(()=>fig(m,nmFig([q.smiles,0,0,0,g&&q.nf]),120));else later.push(()=>mol(m,q.smiles,96,s.qt===1))")
r("const G0=pen.graph(),j=judge(G0,q.target,q);","const G0=pen.graph(),j=judge(G0,q.target,q);if(q.nm!=null&&j.s<1&&!q.try1){q.try1=j.m.replace(' 구조 이성질체를 그린 셈이라 절반 점수예요.','')+' 고쳐서 한 번 더 해 볼까요?';tell.textContent=q.try1;tell.hidden=false;fit();return}")
r("  box.append(h('div.vr.tipr',null,h('p.small',null,q.start?'점을","  const tell=h('p.hintbox',{role:'status',hidden:!q.try1},q.try1||'');if(q.nm!=null)box.append(tell);box.append(h('div.vr.tipr',null,h('p.small',null,q.start?'점을")
r("fig(right,'~'+q.target+'!',96)","fig(right,'~'+q.target+'!'+(q.nf?'n'+q.nf:''),96)")
r("if(G.pic!==false&&!q.smiles&&","if(G.pic!==false&&q.nm==null&&!q.smiles&&")
# 풀이
r("function solve(q,t,alt){const l0=later;later=[];const fig0=q.type==='draw'","function solve(q,t,alt){const l0=later;later=[];const fig0=q.nm!=null?h('div.nma.mid2',null,h('div.mol',{draw:[nmFig([q.target||q.smiles||q.options?.[q.answer]?.s,0,0,0,q.nf]),110]}),h('b.en',{lang:'en'},q.name)):q.type==='draw'")
r("howTo=q=>HOWS","howTo=q=>q.nm!=null?NMD[q.nm][4]:HOWS")
r("function ansOf(q){const L=q.options;","function ansOf(q){if(q.type==='name')return{t:q.name};const L=q.options;")
r("if(q.type==='number')return Number.isFinite(+p)","if(q.type==='name')return{t:p===-1?'모르겠어요':String(p)};if(q.type==='number')return Number.isFinite(+p)")
# 결과
r("S=null;V=V.tab==='home'?{tab:'home'}:","S=null;V=s.kd==='nm'?V.p==='nm'?V:{tab:'ex',p:'nm'}:V.tab==='home'?{tab:'home'}:")
r("s.kd==='mix'?mixUp():","s.kd==='mix'?mixUp():s.kd==='nm'?s.nr[2]?(S=null,render()):nmRun(s.nr[0],s.nr[1]):")
r("s.kd?['계속하기',()=>s.kd==='bk'","s.kd?[s.nr?.[2]?'목록으로':'계속하기',()=>s.kd==='bk'")
# 틀린 문제 목록
r("h('b.cut',{rich:m.q.ko}),h('span.small',{rich:`${T[m.topic][0]}","m.q.type==='name'?h('div.mol.nmm',{draw:['~'+m.q.smiles,36]}):h('b.cut',{rich:m.q.ko}),h('span.small',{rich:`${m.q.type==='name'?'이름 쓰기':m.q.nm!=null?'이름과 구조':T[m.topic][0]}")
r("...TABLES.map((x,k)=>['표'","...NMD.map((x,k)=>['연습',x[1],x[2],()=>{dir=1;V={tab:'ex',p:'nm',k,seg:0};render()}]),...TABLES.map((x,k)=>['표'")
open(A+'app.js','w').write(a)
d=rd('draw.js')
d=d.replace("-(?=\\d)/g,'$1−')","-(?=\\d)(?!\\d(?:,\\d)*-[a-z])/g,'$1−')",1);assert '-[a-z])/g' in d
def rr(s,o,n): assert s.count(o)==1,(s.count(o),o); return s.replace(o,n)
d=rr(d,"num:/n/.test(fl),","num:/n/.test(fl),nums:/n[\\d,]*\\d/.test(fl)?fl.match(/n([\\d,]+)/)[1].split(','):null,")
d=rr(d,"if(o.num&&p.e==='C'){","if(o.num&&(o.nums?o.nums[i]:p.e==='C')){")
d=rr(d,"filter(q=>q.e==='C').length;top+=`<circle","filter(q=>q.e==='C').length;if(p.e==='C')top+=`<circle")
d=rr(d,'r="2.8" fill="var(--link)"/><text','r="2.8" fill="var(--link)"/>`;top+=`<text')
d=rr(d,'fill="var(--link)">${no}</text>`;grow(s[1]-6','fill="var(--link)">${o.nums?o.nums[i]:no}</text>`;grow(s[1]-6')
open(A+'draw.js','w').write(d)
t=rd('tools.js')
t=rr(t,"${iso?` 그린 것은 ${iso[1]}예요.`:''}","${iso?` 그린 것은 ${iso[1]}${nmE(iso[1])}.`:''}")
t=rr(t,"same(g,molG(m[0])));return{s:.5","same(g,molG(m[0])))||nmFind(g);return{s:.5")
t=rr(t,"function judge(","// 영어 이름 뒤에 붙는 말. butane은 '이에요', acid는 '예요'\nconst nmE=n=>/(acid|ide|ate|ether|ose|er|a|y)$/.test(n)?'예요':'이에요';\n// 그린 분자의 이름 찾기\nconst nmFind=g=>{const k=[...g.e].sort().join('');for(const D of window.NMDL||NMD)for(const x of D[7])if(!/[\\/\\\\]/.test(x[0])){const y=molG(x[0]);if([...y.e].sort().join('')===k&&same(g,y))return x}};\nfunction judge(")
t=t.replace('window.NMDL||NMD','NMD')
open(A+'tools.js','w').write(t)
x=rd('index.html')
x=rr(x,'<script src="figs.js"></script>','<script src="nm.js"></script><script src="figs.js"></script>')
css=""".stkb{box-shadow:0 4px 0 var(--bg)}.nmr li{margin-bottom:4px}.nmx{border-top:1px solid var(--line);padding:16px 0;display:grid;gap:8px;flex:none}.nmx .mol{min-height:72px;display:flex;align-items:center}.nmx b.en,.nma b.en{font-size:var(--f1);overflow-wrap:anywhere}.nmx ul{display:grid;gap:8px;margin:0;padding:0;list-style:none}.nmx li{display:grid;grid-template-columns:minmax(80px,auto) 1fr;gap:16px;line-height:1.5}.nmx li b{color:var(--link);font-weight:600}.nmx li>span:only-child{grid-column:1/-1}
.nmi{min-height:48px}.nmi b{overflow-wrap:anywhere}.nmk{display:grid;color:var(--ok);flex:none}.nmk svg{width:20px;height:20px}.nmg{flex:none}.nmg>*{min-height:80px;align-content:center}.nmg .mol{height:56px}.nmg .d{border-color:var(--ok);background:var(--okbg)}.nmg .cut{max-width:100%}
.nmp{display:grid;grid-template-columns:repeat(8,1fr);gap:4px;flex:none}.nmp .alt{padding:0;min-width:0;min-height:48px;font-size:var(--f2)}.nmf input{min-width:0}.nma{display:grid;gap:4px;flex:none}.nma.mid2{justify-items:center;gap:8px;padding-bottom:8px;text-align:center}.nma.mid2 .mol{width:100%;display:flex;justify-content:center}.nmo .mol{display:flex;justify-content:center}@media(max-height:460px){#app:has(.nmf) .ask,.quiz:has(.nmf) .dk{display:none}.quiz:has(.nmf) .qm svg,.nmo svg{max-height:64px}.quiz:has(.nmf){gap:8px;padding-block:8px}.nmo{margin:0;padding:0}}.nmm{height:36px;display:flex;justify-content:flex-start}
"""
k=x.rindex('</style>');x=x[:k]+css+x[k:]
open(A+'index.html','w').write(x)
print('ok')
