# 버전 42 전공책 문제: 장 목록, 주제 목록, 바로 시작, 비슷한 문제 더, 계속하기, 찾기. 쓰기: python3 tools/v42.py 너비 높이 [dark]
import re,sys,os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);W,H=int(sys.argv[1]),int(sys.argv[2]);DK=len(sys.argv)>3;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
    IM=[];BAD=[];b,pg=await open_(p,W,H,DK,dpr=1);ev=pg.evaluate;pg.set_default_timeout(4000)
    async def s(n,w=350):
      await pg.wait_for_timeout(w);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await ev(CHK)
      if c:BAD.append((n,c))
    go=lambda v:ev("(()=>{__.S=null;__.V={%s};__.render()})()"%v);qs=lambda:ev("__.S&&__.S.queue.map(u=>u.q.bk||'')");tap=lambda x:pg.locator(f'#app button:has-text("{x}")').first.click()
    solve=lambda:ev("(()=>{while(__.S?.stage==='quiz'){__.grade(typeof __.S.q.answer==='number'?__.S.q.answer:null,1);__.step()}})()")
    await ev("(()=>{__.G.ob=1;__.startAt(27,[]);for(let u=0;u<27;u++)__.G.done[u]=1;__.G.bkc=8})()")
    await go("tab:'ex'");await s('문제');await tap('전공책 문제');await s('장 목록');await tap('alkene의 반응과 합성');await pg.wait_for_selector('.stkb');await s('주제 목록');L=await pg.locator('.list .item').all_inner_texts();print([x.replace('\n',' ') for x in L])
    await tap('거꾸로 붙이기');await pg.wait_for_timeout(500);q=await qs();print('주제',q);assert len(q)==10 and all(x.startswith('8-') for x in q);N1=[int(re.match(r'8-(\d+)',x)[1]) for x in q];assert N1==sorted(N1)
    await ev("__.grade(null,1)");await s('답');await tap('비슷한 문제 더');await pg.wait_for_timeout(900);assert await ev("__.S.kind")=='var';await s('비슷한 문제');await solve();await pg.wait_for_timeout(300);await s('비슷한 문제 결과')
    await ev("(()=>{__.goBack()})()");await pg.wait_for_timeout(400);print('돌아옴',await ev("[__.S?.kd,__.S?.i]"));assert await ev("__.S.kd")=='bk'
    await solve();await s('결과',600);await tap('계속하기');await pg.wait_for_timeout(500);q2=await qs();print('계속',await ev("__.S.title"),q2);assert q2 and not set(q)&set(q2)
    await solve();await pg.wait_for_timeout(300);await tap('계속하기');await pg.wait_for_timeout(500);t=await ev("__.S.title");print('다음 주제',t);assert '거꾸로' not in t
    await pg.locator('.srcb').click();await s('출처');await tap('8장의 다른 주제') if 0 else await pg.locator('.sheet .item').last.click();await pg.wait_for_timeout(400);assert await ev("[__.V.p,__.V.ch,!!__.S]")==['book',8,False];await s('푼 뒤 목록')
    await tap('이 장 전체 풀기');await pg.wait_for_timeout(400);assert len(await qs())==10
    await go("tab:'ex',p:'book',ch:22");await pg.wait_for_selector('.stkb');await s('덜 배운 장')
    await go("tab:'ex',p:'book'");await pg.locator('button.ib,[aria-label="번호, 쪽수, 개념으로 찾기"]').first.click();await s('찾기')
    for x in('8-25','8장 25번','225쪽','8','epoxide','이성질체','30-1','99-1'):
      await pg.locator('#find').fill(x);await pg.wait_for_timeout(80);r=await ev("[...document.querySelectorAll('.fnd .item')].map(e=>e.innerText.replace(/\\n+/g,' / '))");print(x,'→',r[:4]);assert r or x=='99-1'
      if x=='epoxide':await s('찾기 '+x)
    await pg.locator('#find').fill('30-1');await pg.locator('#find').press('Enter');await pg.wait_for_timeout(700);m=await pg.locator('.fnd').inner_text();print(m[:60]);assert '배우면' in m
    await pg.locator('#find').fill('8-25');await pg.locator('#find').press('Enter');await pg.wait_for_timeout(700);q=await qs();print('8-25',q);assert q[0].startswith('8-25')
    await go("tab:'ex',p:'find',q:'epoxide'");await pg.locator('.fnd .item:not([disabled])').last.click();await pg.wait_for_timeout(900);print('개념',await ev("[__.S?.title,__.S?.queue.length]"));assert await ev("!!__.S")
    for v in("tab:'ex',p:'kind'","tab:'ex',p:'hand'","tab:'ex',p:'var'","tab:'unit',t:21,sg:1"):await go(v);await s(v)
    await ev("(()=>{for(let u=0;u<55;u++)__.G.done[u]=1})()");tot=[];many=0
    for ch in range(1,32):
      await go(f"tab:'ex',p:'book',ch:{ch}");await pg.wait_for_selector('.stkb');n=await ev("__.bkGrp?0:document.querySelectorAll('.list .item').length");r=await ev("[...document.querySelectorAll('.list .item .nw')].map(e=>+(e.textContent.match(/(\\d+)문제$/)||e.textContent.match(/\\/ (\\d+)/)||[0,0])[1]).reduce((a,b)=>a+b,0)");tot.append((n,r));await tap('이 장 전체');await pg.wait_for_timeout(120);assert len(await qs()),ch
    print('장마다 (주제, 문제)',tot,sum(x[1] for x in tot));print('어긋남',BAD);print('오류',pg.errs);n=10
    for r in range(-(-len(IM)//n)):
      Z=Image.new('RGB',(n*(W+8),H),'#888');[Z.paste(x,(i*(W+8),0)) for i,x in enumerate(IM[r*n:r*n+n])];Z.save(f'/tmp/w{W}{"d" if DK else ""}_{r}.png')
    sys.exit(bool(pg.errs))
asyncio.run(main())
