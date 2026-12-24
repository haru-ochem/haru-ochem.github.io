from h8 import *
# see.py out.png w h [dark] t,c,k ...
async def main():
  async with async_playwright() as p:
    o,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);R=sys.argv[4:];D='dark' in R;R=[x for x in R if x!='dark']
    b,pg=await open_(p,W,H,D,dpr=1.6);await pg.evaluate("__.G.topic=20");f=[]
    for i,x in enumerate(R):
      if ',' in x and x[0].isdigit():
        t,c,k=map(int,x.split(','));await pg.evaluate(f"(()=>{{const s=__.fresh('lesson',{{topic:{t-1},title:'x'}});s.stage='concept';s.card=ORD[{t-1}][Math.min({c},ORD[{t-1}].length-1)];s.step=Math.min({k},__.steps(C[{t-1}][s.card])-1);__.S=s;__.render()}})()")
      else:
        try:await pg.evaluate(x)
        except Exception as e:print("실패",x[:50],str(e)[:160])
      await pg.wait_for_timeout(200);await pg.screenshot(path=f'/tmp/s/_{i}.png');f.append(f'/tmp/s/_{i}.png')
    print(pg.errs[:4]) if pg.errs else 0;await b.close()
    import os;os.system(f'python3 /home/claude/test/sheet.py {o} '+' '.join(f))
asyncio.run(main())
