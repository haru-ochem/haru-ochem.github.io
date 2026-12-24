import sys;sys.path.insert(0,'/home/claude/haru-ochem.github.io/tools/v15');OUT=sys.argv[1];W,H=int(sys.argv[2]),int(sys.argv[3]);VS=sys.argv[4:];sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate;F=[]
    await ev("(()=>{const G=__.G;G.tip=9;G.goal=20;__.startAt(20,[9]);__.render()})()")
    for v in VS:
      if v.startswith('js:'):await ev(v[3:])
      else:await ev(f"__.S=null;__.V={v};__.render()")
      await pg.wait_for_timeout(450);f=f'/tmp/ia{len(F)}.png'
      n=await ev("document.querySelectorAll('#app button').length");await pg.screenshot(path=f);F.append(f);c=await ev(CHK);y=await ev("(()=>{const e=[...document.querySelectorAll('.grow')].pop();return e?[e.scrollHeight,e.clientHeight]:0})()");print(len(F),v[:60],'버튼',n,y,c)
    print(pg.errs);J=[Image.open(f) for f in F];n=6;r=-(-len(J)//n);c=Image.new('RGB',((W+8)*min(n,len(J)),(H+8)*r),(200,205,220))
    for i,j in enumerate(J):c.paste(j,((W+8)*(i%n),(H+8)*(i//n)))
    c.save(OUT);await b.close()
asyncio.run(main())
