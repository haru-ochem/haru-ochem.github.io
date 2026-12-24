p='/home/claude/app/app.js';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
# 부별 총정리: 잠긴 부는 자물쇠만. 이름이 글자 가운데서 끊기지 않게
R("sub:on?`${c} / ${m}`:`${u[2]+1}단원 뒤에`","sub:on?`${c} / ${m}`:null")
R("h('span.small.nw',null,o.sub),o.on?","o.sub&&h('span.small.nw',null,o.sub),o.on?")
# 헷갈리는 짝: 한 줄에 한 쌍
R("h('div.list.fl.duo.parts',null,PAIRS","h('div.list.duo',null,PAIRS")
R("'유형별','생성물, 조건, 순서',exGo('kind')","'물음별','생성물, 조건, 순서',exGo('kind')")
R("subBar('ex','유형별')","subBar('ex','물음별')");R("['kind','유형별']","['kind','물음별']")
open(p,'w').write(s)
