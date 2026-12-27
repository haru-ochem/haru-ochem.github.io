# '예시 하나 더'를 모든 개념에서 끝까지 눌러 화면이 어긋나지 않는지 봄. 쓰기: python3 tools/v47x.py 너비 높이
import sys,os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);W,H=int(sys.argv[1]),int(sys.argv[2]);sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,dpr=1);ev=pg.evaluate;BAD=[];N=0;Z=0;C0=0
    await ev("(async()=>{for(let i=0;i<100&&!window.XYON;i++)await new Promise(r=>setTimeout(r,100))})()")
    for t in range(await ev('LES.length')):
      for i in range(await ev(f'LES[{t}].length')):
        await ev(f'__.lesson({t},{i})');q=await ev(f"(()=>{{return __.S.pages.findIndex(p=>p.c!=null&&(C[{t}][p.c].st||C[{t}][p.c].s)?.[p.k]?.E)}})()")
        if q<0:continue
        await ev(f"(()=>{{const s=__.S;s.pg={q};__.setPg();(s.rv??={{}})[{q}]=99;__.render()}})()")
        try:await pg.wait_for_function("__.S.xL?.[__.S.card]",timeout=8000);await pg.wait_for_timeout(30)
        except Exception as e:BAD.append((t,i,'시간'));continue
        c=await ev("__.S.xL[__.S.card].length");C0+=1;Z+=c==0
        for k in range(min(c,8)):
          z=pg.locator('.nav button:has-text("예시 하나 더")')
          if not await z.count():break
          await z.click();await ev(f"(()=>{{__.S.rv[{q}]=99;__.render()}})()");N+=1
          c=await ev(CHK) or {}
          for x in('small','stray'):c.pop(x,None)
          if c or await ev("/undefined|\\bNaN\\b|§/.test(document.querySelector('#app .mid').innerText)"):BAD.append((t,i,await ev(f"__.S.xE[{q}].at(-1).i"),c))
    print('개념',C0,'예시가 없는 개념',Z,'본 예시',N,'어긋남',len(BAD),pg.errs);[print(x) for x in BAD[:40]];await b.close()
    if BAD or pg.errs:sys.exit(1)
asyncio.run(main())
