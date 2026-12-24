# 반응 화살표 그림을 모두 한 장에: mechs.py out
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,1500,1300,False,dpr=1)
    n=await pg.evaluate("""()=>{document.body.innerHTML='<div id=z style="display:grid;grid-template-columns:repeat(6,1fr);gap:8px;padding:8px;background:var(--bg)"></div>';let n=0;ARW.forEach((M,i)=>{const R=(M.st.R||[]).length;const e=document.createElement('div');e.style.cssText='border:1px solid #ddd;font-size:11px;height:180px;overflow:hidden';e.append(i+' '+(M.n||M.k||''));const m=document.createElement('div');e.append(m);z.append(e);try{fig(m,'@m:'+i+':'+R,150)}catch(x){m.textContent=x.message}n++});return n}""")
    print(n);await pg.wait_for_timeout(800);await pg.screenshot(path=sys.argv[1],full_page=True);await b.close()
asyncio.run(main())
