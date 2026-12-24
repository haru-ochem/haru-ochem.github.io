# 버전 20 길 시험: 새 사용자와 배우던 사용자가 단어 → 개념 → 확인 문제 → 다음으로 끝까지 가는지
from h8 import *
async def main():
  async with async_playwright() as p:
    for W,H in((360,640),(390,844)):
      b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate
      await ev("__.G.ob=1;__.G.tip=9;for(let i=-1;i<0;i++);__.G.skipPre=1;__.G.at=0;__.S=null;__.V={tab:'home'};__.render()")
      print(W,'처음 할 일',(await pg.inner_text('.herob')).replace('\n',' | ')[:120])
      await pg.click('.herob button');n=0
      while await ev("__.S&&__.S.stage==='words'&&!__.S.done") and n<80:
        n+=1
        if not await ev("__.S.ph"):
          r=await ev(CHK);print('  단어쪽',r) if r else None
          await pg.click('.nav .go');continue
        # 첫 판에서 일부러 한 번 틀림
        await ev("""n=>{const s=__.S,c=[...document.querySelectorAll('.pairg button')],r=s.r,i=r.L.findIndex(x=>!r.done.includes(x[0]));if(i<0)return;const j=r.R.indexOf(n===2&&r.L.length>2?r.L[(i+1)%r.L.length]:r.L[i]);c[i*2].click();[...document.querySelectorAll('.pairg button')][j*2+1].click()}""",n)
        await pg.wait_for_timeout(60 if await ev("__.S.r&&__.S.r.done.length<__.S.r.L.length") else 1000)
      print('  단어 끝',await ev("[__.S.done,JSON.stringify(__.G.wd),__.S.P.length]"),'누른 횟수',n)
      await pg.click('.nav .go');k=0;pages=await ev("__.S.pages.length");print('  첫 수업',await ev("__.S.title"),pages,'쪽')
      while await ev("__.S&&__.S.stage==='concept'") and k<30:
        k+=1;r=await ev(CHK);print('  수업쪽',k,r) if r else None
        q=await pg.query_selector('.opts button')
        if q and await ev("!!document.querySelector('.nav .alt:not(.pv0)')"):
          for o in await pg.query_selector_all('.opts button'):
            try:await o.click(timeout=500)
            except Exception:pass
        g=await pg.query_selector('.nav .go') or (await pg.query_selector_all('.nav button'))[-1];await g.click();await pg.wait_for_timeout(120)
      await pg.wait_for_timeout(1200);z=0
      while await ev("__.S&&__.S.stage==='quiz'") and z<12:
        z+=1
        await ev("()=>{const q=__.S.q;if(!q)return;if(!__.S.graded)__.grade(q.options?q.options.findIndex(o=>o.ok):q.answer??0,q.options||q.type==='number'?undefined:1)}");await pg.wait_for_timeout(80)
        r=await ev(CHK);print('  채점',r) if r else None
        await ev("__.step()");await pg.wait_for_timeout(150)
      print('  끝난 화면',await ev("__.S?.stage"),(await pg.inner_text('.mid'))[:90].replace('\n',' | '),await ev(CHK))
      # 단원의 수업을 모두 마치면 숨은 '문제에 나오는 말'도 끝난 것이 되어야 함
      print('  모두 마친 뒤',await ev("(()=>{for(const i of __.road(0))__.G.les[__.lesKey(0,i)]='2026-12-24';__.S=null;__.V={tab:'unit',t:0};__.render();return[__.learned(0),document.querySelector('.ls.c')?.textContent]})()"))
      # 배우던 사람: 단어 칸을 안 했어도 막히지 않음
      print('  배우던 사람',await ev("(()=>{__.G.wd=null;__.G.les[__.lesKey(1,0)]='2026-12-20';__.V={tab:'unit',t:1};__.render();return document.querySelector('.ls.c')?.textContent})()"))
      print('  오류',pg.errs[:3]);await b.close()
asyncio.run(main())
