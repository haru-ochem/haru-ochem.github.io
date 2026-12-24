from h8 import *
# one.py out W H kind idx...
async def main():
  out,W,H,k=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);await pg.evaluate("__.devOn();__.DEV.nobar=1;__.G.tip=9")
    for i in sys.argv[5:]:
      await pg.evaluate(f"__.devGo('{k}',{i})");await pg.wait_for_timeout(500);await pg.screenshot(path=f'{out}_{i}.png')
    await b.close()
asyncio.run(main())
