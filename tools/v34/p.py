# 버전 33 → 34: 이름과 구조에서 펼친 묶음을 한 판으로 묶어 다른 것과 구분
A='/home/claude/app_v33_backup/';B='/home/claude/app/'
s=open(A+'app.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("      return[h('button.item.tcp'+(u===gi?'.now':''),","      return h('div.acg'+(u===op?'.on':''),null,h('button.item.tcp',")
r("h('span',null,h('b',{rich:g})),","h('span',null,h('b',{rich:g})),u===gi&&u!==op&&h('span.small.nw.tdy',null,'지금'),")
r("`${p} / ${q}`:`${D[7].length}개`))}))]})),","`${p} / ${q}`:`${D[7].length}개`))})))})),")
r("m=z-a;return[h('button.item.tcp'","m=z-a;return h('div.acg'+(j===op?'.on':''),null,h('button.item.tcp'")
r("()=>nmRun(k,g,j,1),'alt eq')))]})),","()=>nmRun(k,g,j,1),'alt eq'))))})),")
r("h('div.list.tcl.cdl',null,","h('div.list.tcl.cdl.acg'+(o?'.on':''),null,")
# 번호 둘레의 고리는 어디서나 진도 하나만 뜻함. 다 하면 체크. 지금 할 단계는 글자로 알려 줌
r("function PNm(){","""const RNG=(n,a,m)=>{const R=2*Math.PI*13,p=a?Math.max(.05,a/m):0;return h('i.ngr'+(a>=m?'.d':''),{'aria-hidden':'true',html:a>=m?ICO('m6 12.500 4 4 8-9'):`<svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13" fill="none" stroke="var(--rt)" stroke-width="3"/>${p?`<circle cx="15" cy="15" r="13" fill="none" stroke="var(--main)" stroke-width="3" stroke-linecap="round" stroke-dasharray="${(R*p).toFixed(1)} ${R.toFixed(1)}" transform="rotate(-90 15 15)"/>`:''}</svg><span>${n}</span>`})};
function PNm(){""")
r("a?`${a<m?Math.min(99,Math.max(1,Math.round(a/m*100))):100}%`:`${L.length}단계`","`${!a?0:a<m?Math.min(99,Math.max(1,Math.round(a/m*100))):100}%`")
r("h('i.num'+(p===q?'.d':k===nk?'.c':''),null,String(k+1)),h('span',null,h('b',{rich:D[1]}),h('span.small',{rich:D[2]})),h('span.small.nw',null,p?`${p} / ${q}`:`${D[7].length}개`)","RNG(k+1,p,q),h('span',null,h('b',{rich:D[1]}),h('span.small',null,`이름 쓰기 ${nmDone(k,2)} / ${q/2}, ${D[7][0][6]?'그림 고르기':'그리기'} ${nmDone(k,1)} / ${q/2}`)),p===q?h('span.small.nw',null,'완료'):k===nk?h('span.small.nw.tdy',null,'지금'):GOI()")
r("h('i.num'+(c===m?'.d':j===at&&!doneAll?'.c':''),null,String(j+1)),h('span',null,h('b',null,`${j+1}묶음`))","RNG(j+1,c,m),h('span',null,h('b',null,`${j+1}묶음`))")
open(B+'app.js','w').write(s)
t=open(A+'index.html').read();a='.nmm{height:36px';assert t.count(a)==1
t=t.replace(a,""".acg+.acg{border-top:1px solid var(--line)}.acg.on{background:var(--tint);border-radius:16px;margin:8px -8px;border-top:0;flex:none}.acg.on+.acg{border-top:0}.acg.on>.tcp{position:sticky;top:0;z-index:1;width:100%;padding-inline:8px;background:var(--hero);border-radius:16px 16px 0 0}.acg.on>.tcp b,.acg.on>.tcp .dn,.acg.on>.tcp .small{color:var(--link)}.acg.on>.tcs{border-top:0;padding:0 8px 8px}.acg.on .alt,.acg.on .tcs .num:not(.d,.c),.acg.on>.tcp .num:not(.d),.acg.on .mgrid>*:not(.d){background:var(--bg)}.acg.on .mgrid{padding-top:8px}.nms>.stkb{margin-inline:-8px;padding-inline:8px;box-shadow:0 16px 0 var(--bg);z-index:2}.acg.on .nmgx{padding-top:16px;border-bottom:1px solid var(--line)}.ngr{--rt:var(--line);position:relative;width:32px;height:32px;flex:none;display:grid;place-items:center;font-style:normal;font-size:var(--f4);font-weight:700}.ngr>*{grid-area:1/1}.ngr>svg{width:32px;height:32px}.ngr.d{border-radius:50%;background:var(--ok);color:var(--bg)}.ngr.d>svg{width:20px;height:20px;stroke-width:3}.acg.on .ngr{--rt:light-dark(#d9deeb,#363b47)}"""+a)
open(B+'index.html','w').write(t)
