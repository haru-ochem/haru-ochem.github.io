# 버전 45 검사: 단원 건너뛰기와 되돌리기. 쓰기: python3 tools/v45.py 너비 높이 [dark]
import sys,os,io;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);W,H=int(sys.argv[1]),int(sys.argv[2]);DK=len(sys.argv)>3;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    IM=[];BAD=[];b,pg=await open_(p,W,H,DK,dpr=1);ev=pg.evaluate;pg.set_default_timeout(4000)
    async def s(n):
      await pg.wait_for_timeout(250);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await ev(CHK)
      if c:BAD.append((n,c))
    tap=lambda x:pg.locator(f'#app button:has-text("{x}")').first.click()
    ttl=lambda:pg.locator('.chp').inner_text();G=lambda x:ev('__.G.'+x);SK=lambda:pg.locator('.whr .link').inner_text()
    start=lambda t:ev("t=>{Object.assign(__.G,{done:{},les:{},mm:{},gap:[],back:null,topic:0,skipPre:0,goal:20,qb:{},lv:{},hold:{}});__.startAt(t,[]);__.openCh(t)}",t)
    # 처음부터: 1단원을 건너뛰면 2단원이 열리고, 되돌리면 그대로 돌아옴
    await start(0);await ev("__.G.les[__.lesKey(0,0)]=__.day()");k0=await ev("JSON.stringify([__.G.les,__.G.topic,__.G.done,__.G.mm,__.G.gap])");await ev("__.openCh(0)");await s('건너뛰기 전')
    r=await pg.locator('.whr .link').bounding_box();assert r['height']>=48,r
    await tap('이 단원 건너뛰기');assert (await ttl()).startswith('2.') and await G('topic')==1 and await G('at')==1;await s('건너뛴 뒤')
    assert await pg.locator('.skn').count()==1
    # 건너뛴 개념이 오늘 복습에 한꺼번에 쏟아지지 않음
    n=await ev("[Object.keys(__.G.mm).filter(k=>k.startsWith('0-')).length,__.memDue().filter(x=>x.t===0&&!__.G.les[__.lesKey(0,0)]).length]");assert n[0]>0 and n[1]==0,n
    await tap('되돌리기');assert (await ttl()).startswith('1.');k1=await ev("JSON.stringify([__.G.les,__.G.topic,__.G.done,__.G.mm,__.G.gap])");assert k0==k1 or [x for x in json.loads(k1)[3]]==['0-'+str(await ev('LES[0][0].c'))],(k0,k1);assert json.loads(k0)[:3]==json.loads(k1)[:3]
    await s('되돌린 뒤');assert await SK()=='이 단원 건너뛰기'
    # 연달아 셋 건너뛰고, 목차와 오늘 화면
    for i in range(3):await tap('이 단원 건너뛰기')
    assert (await ttl()).startswith('4.') and await G('topic')==3
    await ev("(()=>{__.V={tab:'home'};__.render()})()");await s('오늘');assert await ev("__.nowCh()")==3
    await ev("(()=>{__.V={tab:'unit',toc:1,u:null};__.render()})()");await s('목차');assert await pg.locator('.ladn:text-is("건너뜀")').count()==3
    await pg.locator('.tcs button').nth(0).click();assert await SK()=='건너뛰기 취소' and '건너뛴 단원' in await pg.locator('.bar').inner_text();await s('건너뛴 단원')
    # 뒤로 나간 다음 되돌리면 빈틈으로 남아 오늘 화면에서 권함. 다시 건너뛰면 원래 자리로 감
    await tap('건너뛰기 취소');assert await G('topic')==3 and await G('gap')==[0] and await SK()=='이 단원 건너뛰기' and not await ev("__.learned(0)")
    await ev("(()=>{__.G.at=3;__.V={tab:'home'};__.render()})()");await tap('빈틈 채우기') if await pg.locator('button:has-text("빈틈 채우기")').count() else await ev("__.gapGo(0)");await ev("__.leave()") if await ev("!!__.S") else None
    await ev("__.openCh(0)");await tap('이 단원 건너뛰기');assert (await ttl()).startswith('4.'),await ttl()
    # 새로 열어도 남음, 모든 단원을 차례로 건너뛰어도 막히지 않음
    await start(0);n=0
    while await pg.locator('.whr .link:has-text("이 단원")').count():await tap('이 단원 건너뛰기');n+=1
    N=await ev('LES.length');assert n==N,(n,N);assert await SK()=='건너뛰기 취소';await s('모두 건너뜀')
    await ev("(()=>{__.V={tab:'home'};__.render()})()");await s('오늘, 모두 건너뜀')
    # 단원마다 화면 넘침과 겹침
    await start(0)
    for t in range(N):
      await ev("t=>__.openCh(t)",t);c=await ev(CHK)
      if c:BAD.append((t+1,c))
    # 준비 과정의 확인 문제식 건너뛰기는 그대로
    await ev("(()=>{__.G.skipPre=0;__.openCh(-1)})()");assert await pg.locator('.presk').count()==1 and await pg.locator('.whr').count()==0
    print('건너뛴 단원',n,'어긋남',BAD,'오류',pg.errs)
    Z=Image.new('RGB',(5*(W+8),2*(H+8)),'#888');[Z.paste(x,(i%5*(W+8),i//5*(H+8))) for i,x in enumerate(IM)];Z.save(f'/tmp/v45_{W}{"d" if DK else ""}.png');sys.exit(bool(BAD or pg.errs))
asyncio.run(main())
