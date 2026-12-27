# 버전 47 검사: 모든 수업의 모든 쪽을 열어 넘침, 겹침, 못 그린 그림을 보고, 새 쪽은 사진으로 남김. '예시 하나 더'도 눌러 봄
# 쓰기: python3 tools/v47.py 너비 높이 [사진 폴더]
import sys,os,io;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);W,H=int(sys.argv[1]),int(sys.argv[2]);OUT=sys.argv[3] if len(sys.argv)>3 else None;sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,dpr=1);ev=pg.evaluate;BAD=[];N=0;IM=[]
    miss=await ev('L47');assert not miss,miss
    await ev("(async()=>{for(let i=0;i<100&&!window.XYON;i++)await new Promise(r=>setTimeout(r,100))})()")
    if os.environ.get('WIDE'):await pg.add_style_tag(content='#app *{letter-spacing:'+os.environ['WIDE']+'}')
    L=await ev("LES.map((l,t)=>l.map((_,i)=>[t,i,__.lesKey(t,i)])).flat()");assert len({x[2] for x in L})==len(L),'수업 이름이 겹침'
    for t,i,k in L:
      n=await ev(f"(()=>{{__.lesson({t},{i});return __.S.pages.length}})()")
      q=-1
      while q+1<await ev('__.S.pages.length'):
        q+=1;n=await ev('__.S.pages.length')
        await ev(f"(()=>{{const s=__.S;s.pg={q};__.setPg();__.render()}})()");N+=1
        c=await ev(CHK) or {}
        for x in('small','stray'):c.pop(x,None)
        new=await ev(f"(()=>{{const p=__.S.pages[{q}],t={t},f=z=>z.c!=null&&(C[t][z.c].st||C[t][z.c].s)?.[z.k]?.n47;return (p.g||[p]).some(f)}})()")
        c2=await ev("(()=>{const m=document.querySelector('#app .mid');return[...m.querySelectorAll('.mol')].filter(x=>!x.querySelector('svg')&&!x.textContent.trim()).length})()")
        if c2:c['nomol']=c2
        c3=await ev("[...document.querySelectorAll('#app .mid .tb')].map(x=>x.scrollWidth-x.clientWidth).filter(x=>x>1)")
        if c3:c['wide']=c3
        c5=await ev("(()=>{const m=document.querySelector('#app .mid'),y=m.querySelector('.nav')?.getBoundingClientRect().top??innerHeight;return[...m.querySelectorAll('.opts button,td')].filter(b=>b.offsetParent&&!b.closest('.nav')&&b.getBoundingClientRect().bottom>y+2).length})()")
        if c5:c['hide']=c5
        c4=await ev("(document.querySelector('#app .mid').innerText.match(/~[A-Za-z(\\[]\\S*/g))||[]")
        if c4:c['raw']=c4
        if c:BAD.append((k,q,n,c))
        if new and OUT:await pg.wait_for_timeout(420)
        if new and OUT:IM.append((k,q,Image.open(io.BytesIO(await pg.screenshot()))))
    print('연 쪽',N,'어긋남',len(BAD));[print(x) for x in BAD[:80]]
    # 예시 하나 더: 불포화도 수업에서 셋
    await ev("__.lesson(2,LES[2].findIndex(l=>l.c===7))");q=await ev("__.S.pages.findIndex(p=>p.c!=null&&C[2][7].st[p.k]?.E)");await ev(f"(()=>{{__.S.pg={q};__.setPg();__.render()}})()");seen=[]
    for _ in range(4):
      seen.append(await pg.locator('.exq').inner_text())
      for _ in range(8):
        z=pg.locator('.nav button:has-text("풀이 보기"),.nav button:has-text("다음 줄 보기")')
        if not await z.count():break
        await z.first.click();await pg.wait_for_timeout(60)
      z=pg.locator('.nav button:has-text("예시 하나 더")');await z.wait_for(timeout=5000);c=await ev(CHK);assert not c,c
      if OUT:await pg.wait_for_timeout(420)
      if OUT:IM.append(('ex',_,Image.open(io.BytesIO(await pg.screenshot()))))
      await z.click();await pg.wait_for_timeout(120)
    assert len(set(seen))==4,seen;ids=await ev("Object.values(__.S.xE).flat().map(e=>e.i)")
    await ev("__.toChecks()");await pg.wait_for_timeout(900);qs=await ev("__.S.queue.map(u=>u.q.qid)");assert not set(ids)&set(qs),(ids,qs)
    if OUT:
      os.makedirs(OUT,exist_ok=True)
      for a in range(0,len(IM),10):
        Z=Image.new('RGB',(5*(W+8),2*(H+8)),'#888')
        for j,(k,q,im) in enumerate(IM[a:a+10]):Z.paste(im,((j%5)*(W+8),(j//5)*(H+8)))
        Z.save(f'{OUT}/{a//10:02d}.png')
      print('사진',len(IM),[f'{a//10:02d}:'+' '.join(k for k,_,_ in IM[a:a+10]) for a in range(0,len(IM),10)])
    print('예시',seen,'오류',pg.errs);await b.close()
    if BAD or pg.errs:sys.exit(1)
asyncio.run(main())
