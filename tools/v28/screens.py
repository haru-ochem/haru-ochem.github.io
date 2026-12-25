import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));W,H=int(sys.argv[1]),int(sys.argv[2]);OUT=sys.argv[3];sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);pg.set_default_timeout(6000);ev=pg.evaluate;F=[]
    async def s(n):
      await pg.wait_for_timeout(450);f=f'/tmp/n{len(F)}.png';await pg.screenshot(path=f);F.append(f);c=await ev(CHK);c and print(len(F),n,c)
    async def tap(t):await pg.locator(f'text="{t}"').last.click();await pg.wait_for_timeout(350)
    await ev("(()=>{const G=__.G;G.tip=9;G.ob=1;__.startAt(5,[]);__.S=null;__.V={tab:'ex',p:'nm'};__.render()})()");await s('처음')
    await ev("(()=>{const G=__.G;for(const x of NMD[0][7])G.nm[x[1]]=3;for(const x of NMD[1][7].slice(0,13))G.nm[x[1]]=1;for(const x of NMD[1][7].slice(0,10))G.nm[x[1]]=3;G.nr={[NMD[1][7][11][1]+'|1']:[0,__.day()],[NMD[1][7][3][1]+'|2']:[0,__.day()],[NMD[0][7][3][1]+'|2']:[1,'2027-01-02']};__.render()})()");await s('목록')
    await pg.fill('#nmq','menth');await s('찾기');await pg.locator('.nmf1').first.click();await s('찾은 분자');await ev("__.goBack()");await ev("__.V={tab:'ex',p:'nm',w:1};__.render()");await s('틀린 것')
    for k,g in((1,0),(1,1),(1,2),(21,0),(22,2),(21,1),(6,1)):
      await ev(f"__.V={{tab:'ex',p:'nm',k:{k},seg:{g}}};__.render()");await s(f'{k}-{g}')
    await ev("__.V={tab:'ex',p:'nm',k:0,seg:1};__.render()");await s('다 푼 단계')
    await ev("__.nmRun(2,2,0)");await s('쓰기')
    n=await ev("__.S.queue.length")
    for i in range(n+4):
      if await ev("__.S.stage")!='quiz':break
      re_=await ev("!!__.S.slot.re");nm=await ev("__.S.q.name");bad=i in(1,4) and not re_
      if bad:
        for _ in range(2):await pg.fill('#nmi','butane');await tap('확인')
      else:await pg.fill('#nmi',nm);await tap('확인')
      if i in(0,1):await s('답')
      if re_:await s('한 번 더')
      await ev("__.step()");await pg.wait_for_timeout(120)
    await s('결과');print('틀린 것',await ev("JSON.stringify(__.G.nr)"));a=await ev("__.S.log.filter(r=>!r.re).map(r=>r.q.name)")
    await tap('순서 섞어 다시 풀기');b2=await ev("__.S.queue.map(u=>u.q.name)");print('섞기',sorted(a)==sorted(b2),a!=b2,await ev("__.S.stage"));await s('섞어 다시')
    for i in range(len(b2)):await ev("__.grade(__.S.q.name,1)");await ev("__.step()");await pg.wait_for_timeout(80)
    await s('다시 푼 결과');print(await pg.locator('.resu .nav button').all_inner_texts());await pg.locator('.resu .nav button').last.click();await s('이어서');print(await ev("[__.S?.q?.type,__.S?.title,__.S?.nr]"))
    await ev("(()=>{const q=__.S.q;q.pad=place('CCCCC');__.render()})()");await tap('채점하기');await tap('채점하기');await s('그리기 끝');await tap('자세한 풀이');await s('풀이')
    print(len(F),pg.errs);J=[Image.open(f) for f in F];n=9;c=Image.new('RGB',((W+8)*n,(H+8)*-(-len(J)//n)),(200,205,220))
    for i,j in enumerate(J):c.paste(j,((W+8)*(i%n),(H+8)*(i//n)))
    c.save(OUT)
asyncio.run(main())
