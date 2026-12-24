p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    if s.count(a)!=n:print('!!',s.count(a),a[:100])
    s=s.replace(a,b)
R("h('span.small.cut2',{rich:L.map(x=>x[3]).slice(0,3).join(', ')})","h('span.small.cut2',null,h('span',{rich:L.map(x=>x[3]).slice(0,3).join(', ')}))")
R("cur=sl?curve3(x[2],W,64):''","cur=x[5]==='rot'||x[5]==='flip'?curve3(x[2],W,64):''")
R("[subBar('ref','표 모음'),h('section.pad.grow',null,h('div.hub.two2.g3',null,TABLES.map((x,i)=>h('button',{on:()=>{dir=1;V.k=i;render()}},h('span',null,h('b',null,x.n),h('span.small.cut2',null,x.d))))))]","[subBar('ref','표 모음'),h('div.tabs4.t3c',{role:'tablist'},['기초','반응','분석과 입체'].map((x,k)=>h('button',{role:'tab','aria-selected':String(k===(V.seg||0)),on:()=>{dir=Math.sign(k-(V.seg||0));V.seg=k;render()}},x))),h('section.pad.grow',null,h('div.hub.two2.g3',null,TABLES.map((x,i)=>x.g===(V.seg||0)&&h('button',{on:()=>{dir=1;V.k=i;render()}},h('span',null,h('b',{rich:x.n}),h('span.small.cut2',null,x.d))))))]")
R("on:()=>{dir=-1;V={tab:'ref',tool:'tab'};render()}},chev(),h('span',null,x.n))","on:()=>{dir=-1;V={tab:'ref',tool:'tab',seg:x.g};render()}},chev(),h('span',{rich:x.n}))")
R("h('section.pad.grow',null,...tableOf(x))]}","h('section.pad.grow.tabp',null,...tableOf(x))]}")
R(":up?sc+' 맞혔어요':unit?`${sc} 맞혔어요${",":up?sc+'를 맞혔어요':unit?`${sc}를 맞혔어요${")
open(p,'w').write(s)
