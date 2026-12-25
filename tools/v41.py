# 버전 41 문제 모음: 번호판 누르기·밀기, 원서·섞어서·변형 받기, 이어 받기, 개념 여러 개, 찾기, 출처에서 그 자리로. 쓰기: python3 tools/v41.py 너비 높이 [dark]
import re,sys,os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);W,H=int(sys.argv[1]),int(sys.argv[2]);DK=len(sys.argv)>3;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
    IM=[];BAD=[];b,pg=await open_(p,W,H,DK,dpr=1);ev=pg.evaluate;pg.set_default_timeout(4000)
    async def s(n,w=300):
      await pg.wait_for_timeout(w);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await ev(CHK)
      if c:BAD.append((n,c))
    go=lambda v:ev("(()=>{__.S=null;__.V={%s};__.render()})()"%v);qs=lambda:ev("__.S&&__.S.queue.map(u=>[u.q.bk||'',u.q.vk||'',u.topic])")
    await ev("(()=>{__.G.ob=1;__.startAt(27,[]);for(let u=0;u<27;u++)__.G.done[u]=1;__.G.bkc=8})()")
    await go("tab:'ex',p:'book'");await s('번호판',900);v=await ev("__.V.sel");print('이어서',v);assert v
    c=pg.locator('.bn[data-n="8"]');await c.click();assert await ev("__.V.sel")==[8,8];await s('하나')
    a=await pg.locator('.bn[data-n="9"]').bounding_box();z=await pg.locator('.bn[data-n="17"]').bounding_box();await pg.mouse.move(a['x']+20,a['y']+20);await pg.mouse.down();await pg.mouse.move(z['x']+20,z['y']+20,steps=8);await pg.mouse.up();assert await ev("__.V.sel")==[9,17];await s('밀기')
    T=lambda x:pg.locator(f'.tk3 button:has-text("{x}")').click()
    await T('원서');await pg.wait_for_timeout(500);q=await qs();print('원서',len(q),q[:3]);assert all(x[0].startswith('8-') and 9<=int(re.match(r'8-(\d+)',x[0])[1])<=17 and not x[1] for x in q);await s('푸는 중')
    await pg.locator('.srcb').click();await s('출처');await pg.locator('.sheet .item').last.click();await pg.wait_for_timeout(500);assert (await ev("__.V.p"))=='book' and not await ev("!!__.S")
    for k in('섞어서','변형'):
      await ev("(()=>{__.S=null;__.V.sel=[9,17];__.V.pg=null;__.render()})()");await T(k);await pg.wait_for_timeout(900);q=await qs();print(k,len(q),sum(bool(x[1]) for x in q));assert len(q)==10 and (sum(bool(x[1]) for x in q)==(5 if k=='섞어서' else 10))
      while await ev("__.S?.stage==='quiz'"):await ev("(()=>{__.grade(typeof __.S.q.answer==='number'?__.S.q.answer:null,1);__.step()})()")
      if k=='섞어서':await s('결과',600)
      await pg.locator('.nav button:has-text("계속하기")').click();await pg.wait_for_timeout(1100);print('이어',await ev("[__.V.p,__.V.sel,__.S?.queue.length]"));assert await ev("__.S?.stage==='quiz'")
    await go("tab:'ex',p:'book',ch:8");await pg.locator(".tkn").click();assert await ev("__.G.bkn")==20;await ev("__.G.bkn=10")
    await go("tab:'ex',p:'book',ch:8,pg:99");await ev("(()=>{const b=[...document.querySelectorAll('.bkt button')].at(-1);b.click()})()");await s('변형 유형')
    await go("tab:'ex',p:'book',ch:22");await s('안 배운 장',900);print('잠김',await ev("document.querySelector('.tkb .nav').innerText"))
    await go("tab:'ex',p:'topic',t:20");await s('개념',700);L=pg.locator('.tpl .item');await L.nth(0).click();await L.nth(2).click();await s('개념 둘');assert len(await ev("__.V.sel"))==2;await T('변형');await pg.wait_for_timeout(900);q=await qs();print('개념 변형',len(q),q[:2]);assert q and all(x[1] and x[2]==20 for x in q)
    await go("tab:'ex',p:'find'");await s('찾기')
    for t in('8-25','8장 25번','8-25~30','225쪽','8','epoxide','sn2','이성질체','99-1'):
      await pg.locator('#find').fill(t);await pg.wait_for_timeout(80);r=await ev("[...document.querySelectorAll('.fnd .item')].map(e=>e.innerText.replace(/\\n+/g,' / '))");print(t,'→',r[:5]);assert r or t=='99-1'
      if t in('epoxide','225쪽'):await s('찾기 '+t)
    await pg.locator('#find').fill('8-25~30');await pg.locator('#find').press('Enter');await pg.wait_for_timeout(500);assert await ev("__.V.sel")==[25,30]
    for v in("tab:'ex'","tab:'ex',p:'kind'","tab:'ex',p:'not'","tab:'unit',sg:1"):await go(v);await s(v)
    # 모든 장과 단원이 오류 없이 열리는지
    await ev("(()=>{for(let u=0;u<55;u++)__.G.done[u]=1})()");o=[]
    for ch in range(1,32):
      await go(f"tab:'ex',p:'book',ch:{ch}");await pg.wait_for_selector('.bgr');o.append(await ev("[...document.querySelectorAll('.tk3 button')].map(b=>b.innerText).join('/')"))
      m=await ev("(m=>m.scrollHeight-m.clientHeight)(document.querySelector('.mid'))")
      if m>0:BAD.append((ch,'넘침',m))
    print(o[:4]);assert all('원서 ' in x for x in o)
    for t in range(55):await go(f"tab:'ex',p:'topic',t:{t}");await pg.wait_for_selector('.tpl')
    print('어긋남',BAD);print('오류',pg.errs);n=10
    for r in range(-(-len(IM)//n)):
      Z=Image.new('RGB',(n*(W+8),H),'#888');[Z.paste(x,(i*(W+8),0)) for i,x in enumerate(IM[r*n:r*n+n])];Z.save(f'/tmp/v{W}{"d" if DK else ""}_{r}.png')
    sys.exit(bool(pg.errs))
asyncio.run(main())
