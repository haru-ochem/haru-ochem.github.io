# 버전 46 검사: 시험만 건너뛰기(오늘, 단원, 떨어진 시험 결과)와 되돌리기. 쓰기: python3 tools/v46.py 너비 높이 [dark]
import sys,os,io;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);W,H=int(sys.argv[1]),int(sys.argv[2]);DK=len(sys.argv)>3;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    IM=[];BAD=[];b,pg=await open_(p,W,H,DK,dpr=1);ev=pg.evaluate;pg.set_default_timeout(5000)
    # 붙어 있는 아래 단추 밑으로 목록이 지나가는 것과, 건너뛰기 단추가 없어도 똑같이 넘치는 것은 세지 않음
    async def chk():
      c=await ev(CHK) or {}
      if 'over' in c and await pg.locator('.resu.sc').count():c.pop('over')
      if 'y' in c and await pg.locator('.hsk').count():
        await ev("document.querySelector('.hsk').remove()")
        if (await ev(CHK) or {}).get('y')==c['y']:c.pop('y')
      return c
    async def s(n):
      await pg.wait_for_timeout(250);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await chk()
      if c:BAD.append((n,c))
      if n.startswith('오늘'):await ev('__.render()')
    tap=lambda x:pg.locator(f'#app button:has-text("{x}")').first.click();ttl=lambda:pg.locator('.chp').inner_text();has=lambda x:pg.locator(f'#app button:has-text("{x}")').count()
    async def till(x):
      for _ in range(100):
        if await ev(x):return
        await pg.wait_for_timeout(50)
      raise Exception('기다리다 끝남 '+x)
    # t단원까지 수업을 모두 들은 기록. lv 3이면 단원 시험, 0이면 실력 올리기 차례
    prep=lambda t,lv:ev("""([t,lv])=>{Object.assign(__.G,{ob:1,done:{},les:{},mm:{},gap:[],back:null,topic:0,skipPre:1,goal:20,qb:{},lv:{},hold:{},last:{},wd:{}});__.startAt(t,[]);__.G.wd[t]=2;__.lessons(t).forEach((_,i)=>{__.G.les[__.lesKey(t,i)]=__.day()});__.G.lv[t]=lv;__.S=null;__.V={tab:'home'};__.render()}""",[t,lv])
    snap=lambda:ev("JSON.stringify([__.G.les,__.G.topic,__.G.done,__.G.mm,__.G.gap])")
    for lv in(0,3):
      await prep(0,lv);await s(f'오늘 {lv}');k=await snap();assert await has('시험 건너뛰기')==1
      await tap('시험 건너뛰기');assert (await ttl()).startswith('2.') and '1단원 시험을 건너뛰었어요' in await pg.locator('.skn').inner_text();await s('다음 단원')
      assert await ev("Object.keys(__.G.mm).length")==0,'들은 수업의 복습 날짜는 그대로여야 해요'
      await tap('되돌리기');assert (await ttl()).startswith('1.') and await snap()==k;await s('단원, 시험 차례')
      assert await has('이 단원 건너뛰기')==0 and await has('시험 건너뛰고')==1
      await tap('시험 건너뛰고');assert (await ttl()).startswith('2.') and await ev('__.G.topic')==1
      await ev("(()=>{__.V={tab:'unit',toc:1,u:null};__.render()})()");assert await pg.locator('.ladn:text-is("시험 건너뜀")').count()==1;await s('목차')
      await pg.locator('.tcs button').nth(0).click();assert '시험 건너뜀' in await pg.locator('.bar').inner_text();await tap('건너뛰기 취소');assert await snap()==k
    # 수업이 남아 있으면 시험만 건너뛰는 자리는 없음
    await prep(0,3);await ev("delete __.G.les[__.lesKey(0,2)];__.render()");assert await has('시험 건너뛰기')==0;await ev("__.openCh(0)");assert await has('이 단원 건너뛰기')==1 and await has('시험 건너뛰고')==0
    # 떨어진 시험 결과에서
    await prep(1,3);await ev("__.newTest(1)");await till("__.S?.stage==='quiz'&&__.S.queue?.length");n=await ev('__.S.queue.length')
    for i in range(n):
      await till(f"__.S?.stage==='quiz'&&__.S.i==={i}&&!!__.S.q&&!__.S.graded");await ev("__.grade(-1)");await pg.wait_for_timeout(100)
      if await ev(f"__.S.stage==='quiz'&&__.S.i==={i}"):await ev("__.step()")
    await till("__.S?.stage==='result'");await s('시험 결과');assert await has('시험 건너뛰고')==1;await tap('시험 건너뛰고');assert (await ttl()).startswith('3.')
    # 통과한 단원과 마지막 단원
    await prep(54,3);assert await has('시험 건너뛰기')==1;await tap('시험 건너뛰기');assert '시험 건너뜀' in await pg.locator('.bar').inner_text();await s('마지막 단원')
    # 모든 단원에서 오늘과 단원 화면
    for t in range(55):
      await prep(t,3);r=await has('시험 건너뛰기');c=await chk()
      if c or not r:BAD.append(('오늘',t+1,c))
      await ev('t=>__.openCh(t)',t);c=await ev(CHK)
      if c or not await has('시험 건너뛰'):BAD.append(('단원',t+1,c))
    print('어긋남',BAD,'오류',pg.errs);n=7
    Z=Image.new('RGB',(n*(W+8),-(-len(IM)//n)*(H+8)),'#888');[Z.paste(x,(i%n*(W+8),i//n*(H+8))) for i,x in enumerate(IM)];Z.save(f'/tmp/v46_{W}{"d" if DK else ""}.png');sys.exit(bool(BAD or pg.errs))
asyncio.run(main())
