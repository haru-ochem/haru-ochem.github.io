# 모든 수업 장의 반응식: 화살표가 줄 끝에 남거나 그림이 폭을 넘는 곳. 쓰기: rx.py W H [몇 분의 몇]
import sys,os;A=sys.argv[:];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
      W,H=int(A[1]),int(A[2]);b,pg=await open_(p,W,H,dpr=1)
      await pg.evaluate("(()=>{const G=__.G;G.ob=1;__.startAt(54,[]);window.__o=[];window.__n=0;window.__v=0})()")
      for t in range(55):
        await pg.evaluate("""async t=>{const o=window.__o;for(let i=0;i<LES[t].length;i++){__.S=null;try{__.lesson(t,i)}catch{continue}for(let k=0;k<14;k++){if(!__.S||__.S.stage!=='concept')break;await new Promise(r=>setTimeout(r,8));window.__n++;for(const f of document.querySelectorAll('.mid .rx,.mid .sch')){if(f.matches('.v'))window.__v++;const R=f.getBoundingClientRect(),c=[...f.querySelectorAll('svg,.ra')].map(e=>e.getBoundingClientRect()).filter(r=>r.width),K=[...f.children].map(e=>e.getBoundingClientRect());if(c.some(r=>r.right>innerWidth-4||r.left<4)||!f.matches('.v')&&K.some(r=>Math.abs((r.top+r.bottom)/2-(K[0].top+K[0].bottom)/2)>20))o.push([t,i,k])}const h0=document.querySelector('.mid')?.textContent,g=[...document.querySelectorAll('.nav .go,.nav .alt')].pop();if(!g)break;g.click();if(document.querySelector('.mid')?.textContent===h0)break}}}""",t)
      print(W,H,'장',await pg.evaluate("window.__n"),'세운 것',await pg.evaluate("window.__v"),'어긋남',await pg.evaluate("JSON.stringify([window.__o.length,window.__o.slice(0,10)])"),pg.errs)
      IM=[]
      for t,i,k in((6,0,1),(3,6,1),(6,2,1),(12,6,2),(13,1,1),(38,1,1),(43,0,1),(40,2,1)):
        await pg.evaluate(f"(()=>{{__.S=null;__.lesson({t},{i})}})()")
        for _ in range(8):
          await pg.wait_for_timeout(80)
          if _>=k and await pg.evaluate("!!document.querySelector('.mid .rx')"):break
          await pg.evaluate("[...document.querySelectorAll('.nav .go,.nav .alt')].pop()?.click()")
        await pg.wait_for_timeout(200);IM.append(Image.open(io.BytesIO(await pg.screenshot())))
      Z=Image.new('RGB',(len(IM)*(W+8),H),'#888');[Z.paste(x,(j*(W+8),0)) for j,x in enumerate(IM)];Z.save(f'/tmp/rx{W}.png')
asyncio.run(main())
