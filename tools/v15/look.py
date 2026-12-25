import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));W,H=int(sys.argv[1]),int(sys.argv[2]);Z=sys.argv[3];sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate;F=[]
    async def s():
      await pg.wait_for_timeout(400);f=f'/tmp/w{len(F)}.png';await pg.screenshot(path=f);F.append(f);c=await ev(CHK);c and print(len(F),c)
    await ev("(()=>{const G=__.G;G.tip=9;G.goal=20;__.startAt(20,[]);__.render()})()")
    if Z=='1':await ev("(()=>{__.S=null;__.V={tab:'me',sub:'set-view'};__.render()})()");await s();await pg.click('text=크게')if await pg.locator('text=크게').count() else print('no big')
    if Z=='1':await s()
    for v in ["{tab:'home'}","{tab:'unit',t:20}","{tab:'ref'}","{tab:'me'}","{tab:'ex',p:'var'}"]:
      await ev(f"__.S=null;__.V={v};__.render()");await s()
    await ev("__.lesson(35,1)");await s();await ev("__.toChecks()");await pg.wait_for_function("__.S.q");await s()
    await ev("__.grade(__.S.q.options?__.S.q.options.findIndex(o=>!o.ok):-1)");await s();await ev("__.solve(__.S.q,35)");await s()
    print(pg.errs);J=[Image.open(f) for f in F];n=6;r=-(-len(J)//n);c=Image.new('RGB',((W+8)*n,(H+8)*r),(200,205,220))
    for i,j in enumerate(J):c.paste(j,((W+8)*(i%n),(H+8)*(i//n)))
    c.save('/tmp/wl.png');await b.close()
asyncio.run(main())
