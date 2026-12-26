# 버전 43 검사: 눌러 보는 주기율표(수업, 표 모음, 가리기, 순서 맞히기)와 pKa 사다리. 쓰기: python3 tools/v43.py 너비 높이 [dark]
import sys,os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);W,H=int(sys.argv[1]),int(sys.argv[2]);DK=len(sys.argv)>3;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
    IM=[];BAD=[];b,pg=await open_(p,W,H,DK,dpr=1);ev=pg.evaluate;pg.set_default_timeout(4000)
    async def s(n):
      await pg.wait_for_timeout(250);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await ev(CHK)
      if c:BAD.append((n,c))
    tap0=lambda x:pg.locator(f'#app button:has-text("{x}")').first.click()
    cell=lambda x:pg.locator(f'.elg button:has(b:text-is("{x}"))').first
    val=lambda x:ev("x=>[...document.querySelectorAll('.elg button')].find(b=>b.querySelector('b').textContent===x)?.querySelector('span')?.textContent??null",x)
    say=lambda:pg.locator('.els').inner_text()
    await ev("(()=>{__.G.ob=1;__.startAt(54,[])})()")
    # 수업 쪽 찾기
    L=await ev("""()=>{const o=[];for(let t=0;t<55;t++)for(let i=0;i<LES[t].length;i++)__.pagesFor(t,i).forEach((p,k)=>{for(const z of p.g||[p]){if(z.c==null)continue;const c=C[t][z.c],f=JSON.stringify((c.st||c.s)?.[z.k]?.f||'');if(/@(eneg|ladder)/.test(f))o.push([t,i,k,/@ladder/.test(f),!!p.g])}});return o}""");print('수업 쪽',L);assert len(L)==3 and not any(x[4] for x in L)
    for t,i,k,lad,_ in L:
      await ev("([t,i])=>{__.G.cur=null;__.S=null;__.lesson(t,i)}",[t,i])
      for _ in range(k):await pg.locator('.nav .go,.nav .alt:not(.pv0)').last.click();await pg.wait_for_timeout(60)
      await s(f'{t+1}단원')
      if lad:
        await pg.locator('.ladg button').nth(0).click();r=await pg.locator('.lads b').inner_text();assert '잘 가요' in r,r;await s('사다리');continue
      assert await val('O') is None;await cell('O').click();assert await val('O')=='3.5';await cell('O').click();assert await val('O') is None
      await cell('O').click();await cell('H').click();x=await say();assert '차이 1.4' in x,x;await s('두 원소')
    await ev("(()=>{__.S=null;__.V={tab:'ref',tool:'tab',seg:0,k:TABLES.findIndex(x=>x.n==='전기음성도')};__.render()})()")
    assert await val('F') is None, '표 모음도 처음에는 가려져 있어야 해요'
    await cell('F').click();assert await val('F')=='4.0';await cell('F').click();assert await val('F') is None;await s('표, 눌러 보기')
    await tap0('모두 보이기');assert await val('F')=='4.0' and await val('Na')=='0.9';await cell('Li').click();await cell('F').click();assert 'ionic' in await say();await s('표, 모두 보이기')
    await tap0('모두 가리기');assert await val('F') is None
    tap=lambda x:pg.locator(f'#app button:has-text("{x}")').first.click()
    await tap('원자 크기');await s('크기');await tap('원자가 전자');await cell('Ne').click();assert '안정' in await say();await s('원자가 전자');await tap('전기음성도') if 0 else await pg.locator('.segc button').first.click()
    await tap('전이 금속 보기');await cell('Pd').click();assert '2.2' in await say();await s('전이 금속');await tap('주요 원소 보기')
    for n in range(40):
      await tap('순서 맞히기' if n==0 else '다음 문제');A=await ev("[...document.querySelectorAll('.elg button:not(:disabled)')].map(b=>b.querySelector('b').textContent)");assert len(A)==4,A
      if n==0:await s('순서')
      for _ in range(4):
        for x in A:
          if await cell(x).count() and not await ev("[...document.querySelectorAll('.elc button')].some(b=>b.textContent==='다음 문제'&&!b.disabled)"):await cell(x).click()
      V=[float(await val(x)) for x in (await say()).split('\n')[0].split(' > ')];assert V==sorted(V,reverse=True) and len(set(V))==4,V
    await s('순서 끝');await tap('그만하기')
    assert await val('F') is None and await val('Ga')=='1.6', '순서 맞히기에서 나온 뒤에도 가려져 있어야 해요'
    await cell('F').click();assert await val('F')=='4.0';await cell('F').click();assert await val('F') is None;await s('가리기')
    n=await ev("(()=>{const x=TABLES.find(x=>x.n==='전기음성도');return __.factsOf(x).map(f=>f.id)})()");print('외울 칸',len(n));assert len(n)==19
    await tap('외우기');await s('외우기')
    await ev("(()=>{__.S=null;__.V={tab:'ref',tool:'tab',seg:0,k:TABLES.findIndex(x=>x.n==='pKa')};__.render()})()");await s('pKa 표')
    # 모든 산과 염기 짝: 말과 화살표가 pKa와 맞는지
    r=await ev("""()=>{const B=()=>[...document.querySelectorAll('.ladg button')],n=B().length/2,bad=[],num=t=>{const a=t.replace(/−/g,'-').split('~').map(Number);return a.reduce((x,y)=>x+y,0)/a.length},v=[...document.querySelectorAll('.ladg i')].map(e=>num(e.textContent));for(let i=0;i<n;i++)for(let j=0;j<n;j++){B()[2*i].click();B()[2*j+1].click();const t=document.querySelector('.lads b').textContent,d=v[j]-v[i],w=i===j?'같은 짝':Math.round(d)===0?'거의 같아요':d>0?'잘 가요':'안 가요';if(!t.includes(w))bad.push([i,j,t])}return[n,bad]}""");print('산과 염기',r);assert r[0]==11 and not r[1]
    await ev("document.querySelector('.mid').querySelector('.sc')?.scrollTo(0,9999)");await s('pKa 아래');await tap('가리고 보기');await s('pKa 가리기')
    print('어긋남',BAD);print('오류',pg.errs);n=12
    for r in range(-(-len(IM)//n)):
      Z=Image.new('RGB',(n*(W+8),H),'#888');[Z.paste(x,(i*(W+8),0)) for i,x in enumerate(IM[r*n:r*n+n])];Z.save(f'/tmp/v43_{W}{"d" if DK else ""}_{r}.png')
    sys.exit(bool(pg.errs or BAD))
asyncio.run(main())
