# 설치한 앱에서만 나오는 것과 새 복습 흐름
import sys,os;R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));os.environ['OCHEM_APP']=R;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
    W,H=360,640;IM=[];b,pg=await open_(p,W,H,dpr=1);ev=pg.evaluate;pg.set_default_timeout(4000)
    async def s():await pg.wait_for_timeout(300);IM.append(Image.open(io.BytesIO(await pg.screenshot())))
    V=lambda v:ev("(()=>{__.S=null;__.V={%s};__.render()})()"%v)
    await ev("(()=>{const G=__.G;G.ob=1;G.tip=9;__.startAt(12,[])})()")
    await ev("(()=>{const G=__.G;for(let t=0;t<12;t++)for(let i=0;i<LES[t].length;i++)G.les[t+'-'+i]=__.day(-9);for(const i of[1,2,3,4])G.days[__.day(-i)]={q:12,l:1,s:900};G.nf={r0:1,r1:1,ipr:1};for(let i=0;i<6;i++)G.nr[__.NMD[0][7][i][1]+'|2']=[0,__.day(-1)]})()")
    await V("tab:'home'");await s();print('백업 권유',await ev("document.body.textContent.includes('기록 백업')"))
    await ev("__.daily()");await pg.wait_for_timeout(1500);print('오늘의 복습',await ev("JSON.stringify(__.S&&__.S.queue.map(u=>u.q?.type||u.miss?.q?.type))"))
    n0=await ev("Object.keys(__.G.nr).length")
    for _ in range(14):
      if await ev("!__.S||__.S.stage!=='quiz'"):break
      await ev("(()=>{const q=__.S.q;__.grade(q.answer??q.name,1);__.step()})()");await pg.wait_for_timeout(60)
    print('끝',await ev("__.S?.stage"),'하루 기록',await ev("JSON.stringify(__.G.days[__.day()])"));await s()
    print('기억 배율',await ev("(()=>{const G=__.G,a=[];G.fz=[60,54,57];a.push(__.memFit());G.fz=[60,54,40];a.push(__.memFit());G.fz=[10,9,9];a.push(__.memFit());return a})()"))
    await V("tab:'me'");await s();print('개발자 모드 보임',await ev("document.body.textContent.includes('개발자 모드')"))
    await V("tab:'me',sub:'set-data'");await s()
    for _ in range(7):await pg.locator('.about').click(delay=5)
    await V("tab:'me'");print('일곱 번 누른 뒤',await ev("document.body.textContent.includes('개발자 모드')"))
    await ev("setTimeout(()=>{throw Error('시험 오류')},0)");await pg.wait_for_timeout(100);print('적힌 오류',await ev("__.errs()"));await V("tab:'me',sub:'set-data'");await s();await V("tab:'me',sub:'move'");await s()
    # 긴 시험을 풀다 나가고 이어 풀기
    await ev("(()=>{__.G.exL=true;__.newExam('mid')})()");await pg.locator('button:has-text("시험 시작")').click();await pg.wait_for_timeout(1500)
    for _ in range(26):await ev("(()=>{const q=__.S.q;__.grade(q.answer??0,1)})()");await pg.wait_for_timeout(15)
    k=await ev("JSON.stringify([__.S.i,__.S.q.type,!!__.holdOf('mid')])");await ev("__.setS(null)");await ev("__.resume('mid')");await pg.wait_for_timeout(300);print('이어 풀기',k,await ev("JSON.stringify([__.S&&__.S.i,__.S?.q?.type,__.S?.queue.length])"))
    await pg.locator('button:has-text("정답과 맞춰 보기")').click();[await pg.locator('.srow').nth(i).click() for i in range(await pg.locator('.srow').count())];await pg.locator('button:has-text("채점하기")').click();await pg.wait_for_timeout(300);print('결과',await ev("JSON.stringify([__.S.stage,__.G.exams.mid])"));await s()
    print([e for e in pg.errs if '시험 오류' not in e]);Z=Image.new('RGB',(len(IM)*(W+8),H),'#888');[Z.paste(x,(i*(W+8),0)) for i,x in enumerate(IM)];Z.save('/tmp/own.png')
asyncio.run(main())
