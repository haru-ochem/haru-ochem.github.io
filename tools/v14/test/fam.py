from h8 import *
# fam.py out W H : 유형과 종류마다 변형 하나씩 찍어 한 장에 모음(물음만 보고 풀 수 있는지 눈으로 확인)
from PIL import Image
import io
async def main():
  out,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);await pg.evaluate("__.devOn();__.DEV.nobar=1;__.G.tip=9");N=await pg.evaluate("__.devN('v')");seen=set();T=[]
    for i in range(N):
      k=await pg.evaluate("async i=>{await __.devGo('v',i);const q=__.S.q;return [q.vk,q.type,q.question.replace(/[A-Z0-9(][^ ]*/g,'#').slice(0,24)].join('|')}",i)
      if k in seen:continue
      seen.add(k);await pg.wait_for_timeout(25);im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop((0,50,W,int(H*.92)));T.append(im)
    print(len(T),flush=True);n=24;c=8
    for s in range(0,len(T),n):
      L=T[s:s+n];w,h=T[0].size;S=Image.new('RGB',(c*(w+6),((len(L)+c-1)//c)*(h+6)),'#889')
      for j,im in enumerate(L):S.paste(im,((j%c)*(w+6),(j//c)*(h+6)))
      S.resize((S.width*2//3,S.height*2//3)).save(f'{out}{s//n:02d}.png')
    await b.close()
asyncio.run(main())
