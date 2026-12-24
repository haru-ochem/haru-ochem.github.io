p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
R("if(q.spec)box.append(specOf(q.spec,g));","if(q.spec){const e=specOf(q.spec,g);if(q.type==='draw'&&!g&&innerHeight<700)e.querySelector('svg')?.remove();box.append(e)}")
R("const right=h('div.mol'),L=h('div.row2.cmp',null,h('figure',null,pad,h('figcaption',null,'내가 그린 것')),h('figure'","const right=h('div.mol'),own=Object.keys(st.b||{}).length>0,L=h('div'+(own?'.row2.cmp':'.fig.cmp'),null,own&&h('figure',null,pad,h('figcaption',null,'내가 그린 것')),h('figure'")
R("later.push(()=>{sketch(pad,st,()=>{},true);fig(right","later.push(()=>{if(own)sketch(pad,st,()=>{},true);fig(right")
R("toolBar('노트'","toolBar('내 노트'")
open(p,'w').write(s)
p='/home/claude/app/index.html';s=open(p).read()
R("@media(max-height:699px){","@media(max-height:699px){.pad:has(>.duo){padding-block:0}.duo .item{min-height:44px;padding-block:4px}")
open(p,'w').write(s)
