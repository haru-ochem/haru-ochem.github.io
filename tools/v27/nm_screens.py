import sys;sys.path.insert(0,'/home/claude/haru-ochem.github.io/tools/v15');W,H=int(sys.argv[1]),int(sys.argv[2]);OUT=sys.argv[3];sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);pg.set_default_timeout(6000);ev=pg.evaluate;F=[]
    async def s(n):
      await pg.wait_for_timeout(450);f=f'/tmp/n{len(F)}.png';await pg.screenshot(path=f);F.append(f);c=await ev(CHK);c and print(len(F),n,c)
    async def tap(t):await pg.locator(f'text="{t}"').last.click();await pg.wait_for_timeout(400)
    await ev("(()=>{const G=__.G;G.tip=9;G.ob=1;for(const x of NMD[0][7].slice(0,6))G.nm[x[1]]=3;for(const x of NMD[1][7].slice(0,5))G.nm[x[1]]=1;for(const x of NMD[1][7].slice(4,8))G.nm[x[1]]=2;__.startAt(5,[]);__.S=null;__.V={tab:'ex'};__.render()})()");await s('문제')
    await tap('이름과 구조');await s('목록')
    for k,g in((2,0),(1,1),(1,2),(6,0),(17,2),(18,0)):
      await ev(f"__.V={{tab:'ex',p:'nm',k:{k},seg:{g}}};__.render()");await s(f'{k}-{g}')
    await ev("__.nmRun([2],2,3)");await s('쓰기');await pg.fill('#nmi','3-methylhexane');await s('쓴 뒤');await tap('확인');await s('첫 틀림');
    await pg.fill('#nmi','2-methylbutane');await tap('확인');await s('둘째 틀림');await tap('자세한 풀이');await s('풀이');await ev("__.goBack()")
    await ev("__.step()");await s('결과');await pg.locator('.resu .nav button').last.click();await s('목록으로')
    await ev("__.nmRun([2],2)");await ev("__.S.q.hinted=2;__.render()");await s('힌트');n=await ev("__.S.q.name");await pg.fill('#nmi',n);await tap('확인');await s('맞음')
    await ev("__.nmRun([2],1)");await s('그리기');await ev("(()=>{const q=__.S.q;q.pad=place('CCCCC');__.render()})()");await tap('채점하기');await s('그리기 틀림');await tap('채점하기');await s('그리기 끝')
    await ev("__.nmRun([6],1)");await s('고르기');await ev("__.grade(__.S.q.answer===0?1:0)");await s('고르기 틀림')
    await ev("__.nmRun([18],2)");await ev("__.grade(__.S.q.name,1)");await s('고리')
    await ev("__.S=null;__.V={tab:'ex',p:'miss'};__.render()");await s('틀린 문제')
    print(len(F),pg.errs);J=[Image.open(f) for f in F];n=7;c=Image.new('RGB',((W+8)*n,(H+8)*-(-len(J)//n)),(200,205,220))
    for i,j in enumerate(J):c.paste(j,((W+8)*(i%n),(H+8)*(i//n)))
    c.save(OUT)
asyncio.run(main())
