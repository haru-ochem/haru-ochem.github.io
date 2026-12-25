# 버전 38 화면: 첫 실행, 첫날, 종이에 그려 고르기, 입체 그리기, 기록, 도전, 건너뛰기. python3 ui.py 너비 높이 [dark]
import sys,os;R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W,H=int(sys.argv[1]),int(sys.argv[2]);DK=len(sys.argv)>3;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
    IM=[];BAD=[];b,pg=await open_(p,W,H,DK,dpr=1);ev=pg.evaluate;pg.set_default_timeout(4000)
    async def s(n):
      await pg.wait_for_timeout(260);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await ev(CHK)
      if c:BAD.append((n,c))
    tap=lambda t:pg.locator(f'#app button:has-text("{t}")').first.click()
    ob="__.S=__.fresh('ob',{stage:'ob',pg:%s});__.S.st=%s;__.render()"
    await ev("(()=>{"+ob%(3,-1)+"})()");await s('하루 목표');await ev("(()=>{__.S.ex='2027-06-10';__.render()})()");await s('시험 날짜')
    await ev("(()=>{__.S.ex='2027-04-20';__.render()})()")
    await tap('추천');r=await ev("[__.G.goal,__.G.exs]");print('목표',r);assert r[1]==[['시험','2027-04-20']]
    await ev("(()=>{__.G.exs=[]})()")
    await ev("(()=>{const G=__.G;G.les[__.lesKey(-1,0)]=__.day();__.V={tab:'home'};__.render()})()")
    await ev("(()=>{__.G.les[__.lesKey(0,0)]=__.day();__.V={tab:'home'};__.render()})()");await s('첫날 오늘');t=await ev("[...document.querySelectorAll('.todo')].map(e=>e.textContent)");print(t);assert not any('이름과 구조' in x for x in t)
    await ev("(()=>{__.G.les={};__.V={tab:'me'};__.render()})()");await s('나');await ev("(()=>{__.V={tab:'me',sub:'rec'};__.render()})()");await s('빈 기록')
    await ev("(()=>{__.V={tab:'unit',t:-1};__.render()})()");await s('준비');await tap('건너뛰기');await s('건너뛰기 문제')
    n=0
    while await ev("__.S?.stage==='quiz'"):
      await ev("(()=>{const q=__.S.q;__.grade(__.S.i%4===3?(q.answer+1)%q.options.length:q.answer)})()")
      if n==3:await s('틀린 해설')
      n+=1;await ev("__.step()")
    await s('건너뛰기 결과');k=await ev("[__.S.skN,__.S.queue.length,Object.keys(__.G.les).length]");print('건너뜀',k);assert k[0]==k[2]>0
    # 종이: 맞게 고름, 다르게 고름, 같은 것이 없음
    await ev("(()=>{__.startAt(30,[]);__.G.paper=true})()")
    async def pq(t,f):
      await ev("async([t,f])=>{const L=await __.getQb(t),o=L.find(o=>o.t==='draw'&&(f==='alt'?o.al:!o.al&&(f==='start'?o.f:!o.f)));__.S=__.fresh('review',{title:'그리기',kind:'drill',act:'draw',queue:[{topic:t,q:{...__.toQ(t,o),step:2}},{topic:t,q:{...__.toQ(t,o),step:2}}]});__.load()}",[t,f])
    for f in('none','start','alt'):
      await pq(15,f);await tap('다 그렸어요');await pg.wait_for_timeout(500);await s('종이 '+f)
    await pq(15,'none');await tap('다 그렸어요');await pg.wait_for_timeout(300)
    i=await ev("__.S.q.cl.findIndex(x=>!x[1])");await pg.locator('.thb button').nth((i+1)%3).click();await tap('이 그림이에요');await s('종이 틀림');assert await ev("__.S.graded.ok===false&&Object.keys(__.G.dw).length===1&&(__.G.stats[15]?.n===1)")
    await ev("__.step()");await tap('다 그렸어요');await pg.wait_for_timeout(300);await tap('같은 것이 없어요');await s('까닭 고르기');await tap('결합');assert await ev("__.G.sf[0]===1&&__.G.stats[15].n===1");await s('까닭 뒤')
    await ev("__.G.paper=false");await pq(15,'none')
    # 돌려 보기
    await ev("async()=>{const o=(await __.getQb(13)).find(o=>o.t==='choice'&&o.o.every(x=>x[0][0]==='§'));__.S=__.fresh('review',{title:'x',kind:'drill',kd:'mix',queue:[{topic:13,q:{...__.mix(__.toQ(13,o)),step:2}}]});__.load()}");await tap('더 보기');await pg.wait_for_timeout(200);await tap('그림 돌리고 뒤집기');await pg.wait_for_timeout(700);await s('돌려 보기');await pg.locator('.trb button').first.click()
    # 기록: 늘어난 것
    await ev("(()=>{const G=__.G;for(const t of[3,5,9,12])G.stats[t]={n:40,ok:28},G.gw[t]=['1010010110','1101111011'];G.dw={'자리':6,'결합':2};G.sf=[9,6.5];__.S=null;__.V={tab:'me',sub:'rec'};__.render()})()");await s('기록')
    # 도전
    await ev("async()=>{const L=(await __.getQb(2)).filter(o=>o.t==='choice').slice(0,3).map(o=>[2,o.id]);localStorage.setItem('ochem-ch',JSON.stringify({L,s:2}));__.V={tab:'home'};__.render()}");await s('도전 줄') ;await tap('친구의 도전');await pg.wait_for_timeout(400)
    while await ev("__.S?.stage==='quiz'"):await ev("(()=>{__.grade(__.S.q.answer);__.step()})()")
    await s('도전 결과');assert await ev("document.body.textContent.includes('친구는 3문제 중 2개')&&!localStorage.getItem('ochem-ch')")
    await ev("navigator.share=d=>{window.D=d;return Promise.resolve()}");await tap('친구에게 이 문제 보내기');u=await ev("window.D.url");print(u)
    # 큰 글자에서 아래 단추
    await ev("(()=>{__.G.font=2;__.lesson(6,1)})()");await s('큰 글자');print('큰 글자 단추',await ev("(()=>{const b=[...document.querySelectorAll('.mid .nav')].at(-1).getBoundingClientRect(),m=document.querySelector('.mid').getBoundingClientRect();return[b.bottom<=m.bottom+1,b.height]})()"))
    print('어긋남',BAD);print('오류',pg.errs);n=12
    for r in range(-(-len(IM)//n)):
      Z=Image.new('RGB',(n*(W+8),H),'#888');[Z.paste(x,(i*(W+8),0)) for i,x in enumerate(IM[r*n:r*n+n])];Z.save(f'/tmp/u{W}{"d" if DK else ""}_{r}.png')
    sys.exit(bool(pg.errs))
asyncio.run(main())
