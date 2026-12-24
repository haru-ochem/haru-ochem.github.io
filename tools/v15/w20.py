# 단어 화면, 설정 화면, 단원 화면을 모두 열어 겹침과 넘침을 봄
from h8 import *
async def main():
  async with async_playwright() as p:
    for W,H,d in((360,640,0),(390,844,1)):
      b,pg=await open_(p,W,H,bool(d),dpr=1);ev=pg.evaluate;bad=n=0;await ev("__.G.ob=1;__.G.tip=9;__.G.skipPre=1")
      for t in range(46):
        for k in range(await ev(f"__.wordParts({t}).P.length")):
          await ev(f"__.words({t},{k})")
          for i in range(await ev("__.S.P.length")):
            for ph in(0,1):
              await ev(f"__.S.w={i};__.S.ph={ph};__.S.r=null;__.render()");r=await ev(CHK);n+=1
              if r:bad+=1;print(W,'단어',t+1,k,i,ph,r) if bad<12 else 0
        for sg in(0,1,2):
          await ev(f"__.S=null;__.V={{tab:'unit',t:{t},sg:{sg}}};__.render()");r=await ev(CHK);n+=1
          if r and set(r)-{'y'}:bad+=1;print(W,'단원',t+1,sg,r)
      for x in['','sub:"set"','sub:"set-study"','sub:"set-view"','sub:"set-quiz"','sub:"set-snd"','sub:"set-data"','sub:"date"']:
        await ev(f"__.S=null;__.V={{tab:'me',{x}}};__.render()");r=await ev(CHK);n+=1
        if r:print(W,'나',x,r)
      print(W,H,'본 화면',n,'이상',bad,'오류',pg.errs[:3]);await b.close()
asyncio.run(main())
