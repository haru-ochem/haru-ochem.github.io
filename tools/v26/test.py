# 시험을 풀다 나가고, 껐다 켜고, 이어 풀고, 결과를 다시 보는 길
import sys;sys.path.insert(0,'/home/claude/haru-ochem.github.io/tools/v15');W,H=int(sys.argv[1]),int(sys.argv[2]);OUT=sys.argv[3];sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);pg.set_default_timeout(6000);ev=pg.evaluate;F=[]
    async def s():
      await pg.wait_for_timeout(500);f=f'/tmp/t{len(F)}.png';await pg.screenshot(path=f);F.append(f);c=await ev(CHK);c and print(len(F),c)
    ans="ok=>{const q=__.S.q,o=q.options;__.grade(o?(ok?q.answer:(q.answer+1)%o.length):q.type==='number'?(ok?q.answer:q.answer+1):ok?q.answer:-1,ok?1:0)}"
    async def an(ok):
      await pg.wait_for_function("__.S&&__.S.q");await ev(ans,ok);await pg.wait_for_timeout(120)
    async def tap(t):await pg.locator(f'text="{t}"').last.click();await pg.wait_for_timeout(500)
    await ev("(()=>{const G=__.G;G.tip=9;G.goal=20;__.startAt(20,[]);for(let j=0;j<LES[20].length;j++)G.les['20-'+j]='2026-12-20';G.wd={20:2};G.lv[20]=4;__.S=null;__.V={tab:'unit',t:20};__.render()})()")
    await tap('단원 시험');await pg.wait_for_function("__.S&&__.S.q");ids=await ev("__.S.queue.map(u=>u.q.qid)")
    await an(True);await an(False);await an(True);print('나가기 전',await ev("[__.S.i,__.S.log.length]"));await ev("__.goBack()");print('알림',await pg.inner_text('#note'));await s()
    # 껐다 켠 것과 같게: 기록을 글자로 바꿨다가 되돌림
    await ev("(()=>{const x=JSON.parse(JSON.stringify(__.G));__.G=x;__.S=null;__.V={tab:'home'};__.render()})()");await s()
    print('크기',await ev("JSON.stringify(__.G.hold).length"))
    await ev("__.V={tab:'unit',t:20};__.render()");await tap('단원 시험');await s();await tap('이어서 풀기')
    print('이어서',await ev("[__.S.i,__.S.log.length,__.S.log.map(r=>r.ok)]"),'같은 문제',ids==await ev("__.S.queue.map(u=>u.q.qid)"))
    for k in range(5):await an(k%2==0)
    print('끝',await ev("[__.S.stage,__.S.pass,Object.keys(__.G.hold),Object.keys(__.G.last)]"));await s()
    await pg.locator('.wrl button').first.click();await s();await ev("__.goBack()");await pg.wait_for_timeout(200);print('풀이에서 뒤로',await ev("__.S.stage"))
    m=pg.locator('.resu .nav button').last;print('단추',await m.inner_text());await m.click();await pg.wait_for_timeout(400);await s();n=await ev("__.S.queue.length");print('다시 풀기',n)
    for k in range(n):await an(True);await ev("__.S.stage==='quiz'&&__.step()");await pg.wait_for_timeout(150)
    await s();print('다시 푼 뒤',await pg.locator('.resu .nav button').all_inner_texts())
    await ev("__.S=null;__.V={tab:'unit',t:20};__.render()");await tap('단원 시험');await s();await tap('지난 결과 보기');await s()
    for nm,f,k in(('모의','__.newExam("mon")','mon'),('주간','__.weekly(0)','w'),('총정리','__.partReview(1)','p1')):
      await ev("__.S=null;__.V={tab:'ex',p:'exam'};__.render()");await ev(f"void({f})");await pg.wait_for_timeout(600)
      if await ev("__.S&&__.S.stage") in('ready','recap'):await pg.locator('.nav button').last.click();await pg.wait_for_timeout(900)
      for q in range(2):await an(q>0);await ev("__.S.stage==='quiz'&&__.S.graded&&__.step()");await pg.wait_for_timeout(150)
      a=await ev("[__.S.i,__.S.log.length,__.S.queue.length]");await ev("__.goBack()");await pg.wait_for_timeout(200);K=await ev("Object.keys(__.G.hold)");key=[x for x in K if x.startswith(k)][0]
      await ev("(()=>{__.G=JSON.parse(JSON.stringify(__.G))})()");await ev(f"__.resume('{key}')");await pg.wait_for_timeout(300);print(nm,a,await ev("[__.S.i,__.S.log.length,__.S.queue.length]"),end=' ')
      while await ev("__.S.stage")=='quiz':
        await an(False);await ev("__.S.stage==='quiz'&&__.S.graded&&__.step()");await pg.wait_for_timeout(100)
      await pg.wait_for_timeout(200);print(await ev("[__.S.stage,Object.keys(__.G.hold)]"));await s()
    await ev("void(__.newTest(20))");await pg.wait_for_timeout(600);await ev("__.openInk()");await s()
    print(pg.errs);J=[Image.open(f) for f in F];n=7;c=Image.new('RGB',((W+8)*n,(H+8)*-(-len(J)//n)),(200,205,220))
    for i,j in enumerate(J):c.paste(j,((W+8)*(i%n),(H+8)*(i//n)))
    c.save(OUT);await b.close()
asyncio.run(main())
