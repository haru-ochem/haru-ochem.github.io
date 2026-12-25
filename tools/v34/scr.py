# 펼친 묶음이 구분되는지 밝은 화면과 어두운 화면으로 봄
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
    for W,H,dk in((360,640,False),(390,844,False),(390,844,True)):
      IM=[];b,pg=await open_(p,W,H,dk,dpr=1);ev=pg.evaluate
      async def s():
        await pg.wait_for_timeout(250);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await ev(CHK);print(W,len(IM),{k:v for k,v in(c or{}).items() if k not in('y','over')})
      await ev("(()=>{const G=__.G;G.tip=9;G.ob=1;__.startAt(3,[]);__.S=null;for(let i=0;i<9;i++)__.G.nm[__.NMD[0][7][i][1]]=2;for(let i=3;i<7;i++)__.G.nr[__.NMD[0][7][i][1]+'|2']=[0,__.day()];for(let i=0;i<10;i++)__.G.nm[__.NMD[1][7][i][1]]=2;for(const x of __.NMD[2][7])__.G.nm[x[1]]=3})()")
      for v in("u:0","u:0/","u:2","k:0,seg:1,st:0","k:0,seg:1,st:0/","k:1,seg:1,st:1","k:1,seg:0,cd:1"):
        await ev("(()=>{__.V={tab:'ex',p:'nm',%s};__.render()})()"%v.strip('/'))
        if v[-1]=='/':await ev("(()=>{let e=document.querySelector('.acg.on');while(e&&!(e.scrollHeight>e.clientHeight+4&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;if(e)e.scrollTop=e.scrollHeight*.45})()")
        await s()
      Z=Image.new('RGB',(len(IM)*(W+8),H),'#888')
      for i,x in enumerate(IM):Z.paste(x,(i*(W+8),0))
      Z.save(f'/tmp/g{W}{int(dk)}.png');print(pg.errs)
asyncio.run(main())
