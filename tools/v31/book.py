# 출처가 모든 문제와 변형에 바르게 나오는지, 장별 연습과 이름 쓰기 먼저 순서
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));W,H=int(sys.argv[1]),int(sys.argv[2]);sys.argv=['x']
from h8 import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate;F=[]
    await pg.evaluate(NOL)
    async def s(n):
      await pg.wait_for_timeout(400);f=f'/tmp/u{len(F)}.png';await pg.screenshot(path=f);F.append(f);c=await ev(CHK);c and print(len(F),n,c)
    # 자료 전체
    print(await ev("""async()=>{const{getVb,VBL,VF,vsOf,bkRef,VCH}=__;let n=0,bad=[],none=0,sec=0;for(const k in VF){const t=VF[k][1]-1;await getVb(t);const L=VBL[t][k];for(let i=0;i<L.length;i++){n++;const r=vsOf(k,i),x=bkRef(r,1);if(!r){none++;continue}if(r[0]==='§')sec++;if(!/^전공책 (\\d+장 \\d+번의 변형|\\d+\\.\\d+절 내용), \\d+쪽$/.test(x))bad.push([k,i,x])}}return{n,none,sec,bad:bad.slice(0,5),장:Object.values(VCH).flat().length}}"""))
    print(await ev("""async()=>{let n=0,bad=[];for(let t=0;t<55;t++){await new Promise(r=>{const e=document.createElement('script');e.src=`qb/${t+1}.js`;e.onload=r;document.head.append(e)});for(const o of window.QBD[t])if(o.bk){n++;const x=__.bkRef(o.bk);if(!/^전공책 \\d+장 \\d+번( \\([a-j]\\))?, \\d+쪽$/.test(x))bad.push([o.id,x])}}return{n,bad:bad.slice(0,5)}}"""))
    await ev("(()=>{const G=__.G;G.tip=9;G.ob=1;__.startAt(54,[]);for(let t=0;t<55;t++)for(let j=0;j<LES[t].length;j++)G.les[t+'-'+j]='2026-12-20';__.S=null;__.V={tab:'ex',p:'book'};__.render()})()");await s('전공책')
    await ev("__.V={tab:'ex',p:'book',ch:16};__.render()");await s('16장')
    for ch in range(1,32):
      for m in(0,1,2):
        await ev("__.S=null;__.V={tab:'ex',p:'book',ch:%d};__.render()"%ch);await ev(f"__.bookCh({ch},{m})");await pg.wait_for_timeout(60)
        r=await ev("[__.S?.queue.length,__.S?.queue.filter(u=>u.q.bk).length,__.S?.queue.map(u=>u.q.bk?__.bkRef(u.q.bk):__.bkRef(__.vsOf(u.q.vk,u.q.vi),1)).filter(x=>!x).length,__.S?.queue.filter((u,i,A)=>u.q.vk&&A.some(b=>b.q.bk&&__.vsOf(u.q.vk,u.q.vi)===b.q.bk.match(/\\d+-\\d+/)[0])).length]")
        if not r[0] or r[2]:print('장',ch,m,r)
        if ch in(7,16) and m<1:
          print(ch,r);await s(f'{ch}장 문제')
          for i in range(3):
            await ev("__.grade(-1)");await pg.wait_for_timeout(100)
            if i==0:await s('답')
            await ev("__.step()");await pg.wait_for_timeout(150);await s('다음')
    await ev("(()=>{__.S=null;__.G.nm={};__.V={tab:'ex',p:'nm'};__.render()})()");await pg.evaluate(NOL);await s('이름과 구조');print('다음 할 것',await ev("__.nmNext()"))
    await ev("__.V={tab:'ex',p:'nm',k:0,seg:0};__.render()");await s('규칙');await pg.locator('text="이름 쓰기 시작"').click();await s('이름 쓰기 칸')
    await ev("__.nmRun(0,2,0)")
    for i in range(14):
      if await ev("__.S.stage")!='quiz':break
      await ev("__.grade(__.S.q.name,1)");await ev("__.step()");await pg.wait_for_timeout(60)
    await s('이름 결과');t=await pg.locator('.resu .nav button').all_inner_texts();print(t);await pg.locator('.resu .nav button').last.click();await s('이어서 그리기');print(await ev("JSON.stringify(__.S?__.S.nr:__.V)"))
    print(pg.errs);J=[Image.open(f) for f in F];n=8;c=Image.new('RGB',((W+8)*n,(H+8)*-(-len(J)//n)),(200,205,220))
    for i,j in enumerate(J):c.paste(j,((W+8)*(i%n),(H+8)*(i//n)))
    c.save(f'/tmp/u{W}.png')
asyncio.run(main())
