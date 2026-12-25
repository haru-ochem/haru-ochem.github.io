# 틀린 것 모음 흐름: 틀림 → 내일 → 맞히면 3일 뒤 → 또 맞히면 빠짐
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,390,844,False,dpr=1);ev=pg.evaluate;nr=lambda:ev("JSON.stringify(__.G.nr)")
    await pg.evaluate(NOL)
    await ev("(()=>{const G=__.G;G.tip=9;G.ob=1;__.startAt(5,[]);__.S=null;__.V={tab:'ex',p:'nm'};__.render();__.nmRun(1,2,0)})()")
    n=await ev("__.S.queue.length");i=0
    while await ev("__.S.stage")=='quiz' and i<30:
      if i==0:await pg.fill('#nmi','butane');await pg.locator('text="확인"').last.click();await pg.wait_for_timeout(150) # 첫 오답은 한 번 더 기회
      await pg.fill('#nmi','butane' if i==0 else await ev("__.S.q.name"));await pg.locator('text="확인"').last.click();await pg.wait_for_timeout(150);await ev("__.step()");await pg.wait_for_timeout(100);i+=1
    print('문제',n,'푼 횟수',i,await nr())
    for r in(1,2):
      await ev("(()=>{for(const k in __.G.nr)__.G.nr[k][1]=__.day();__.S=null;__.V={tab:'ex',p:'nm',w:1};__.render()})()")
      await pg.locator('text=/오늘 1개 풀기/').click();await pg.wait_for_timeout(300)
      await pg.fill('#nmi',await ev("__.S.q.name"));await pg.locator('text="확인"').last.click();await pg.wait_for_timeout(150);await ev("__.step()");print(r,'번 맞힘',await nr())
    print(pg.errs)
asyncio.run(main())
