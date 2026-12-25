# 올리기 전 빠른 검사: 모든 큰 화면, 단원마다 수업 하나와 문제 하나, 새 기능이 오류 없이 열리는지. 쓰기: python3 tools/smoke.py
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'v15'));sys.argv=['x']
from h8 import *
VS="tab:'home'|tab:'unit'|tab:'unit',toc:1|tab:'ex'|tab:'ex',p:'book'|tab:'ex',p:'book',ch:7|tab:'ex',p:'kind'|tab:'ex',p:'hand'|tab:'ex',p:'var'|tab:'ex',p:'not'|tab:'ex',p:'nm'|tab:'ex',p:'nm',u:0|tab:'ex',p:'nm',k:1,seg:0|tab:'ex',p:'nm',k:1,seg:1|tab:'ex',p:'nm',k:5,seg:2|tab:'ex',p:'nm',w:1|tab:'ex',p:'miss'|tab:'ex',p:'mem'|tab:'ex',p:'mem',seg:4|tab:'ex',p:'exam'|tab:'ex',p:'part'|tab:'ref'|tab:'ref',tool:'tab'|tab:'ref',tool:'road'|tab:'ref',tool:'model'|tab:'ref',tool:'pairs'|tab:'ref',tool:'list'|tab:'me'|tab:'me',sub:'rec'|tab:'me',sub:'set-study'|tab:'me',sub:'set-view'|tab:'me',sub:'set-quiz'|tab:'me',sub:'set-data'|tab:'me',sub:'move'|tab:'me',sub:'tgt'|tab:'me',sub:'date'".split('|')
async def main():
  bad=[]
  async with async_playwright() as p:
    for W,H in((360,640),(390,844)):
      b,pg=await open_(p,W,H,dpr=1);ev=pg.evaluate
      for lv in(-1,30,54):
        await ev(f"(()=>{{__.G.ob=1;__.startAt({lv},[])}})()")
        for v in VS:
          await ev("(()=>{__.S=null;__.V={%s};__.render()})()"%v);await pg.wait_for_timeout(25)
          if await ev("document.body.textContent.includes('이 화면을 열지 못했어요')"):bad.append((W,lv,v))
      for t in range(55):
        r=await ev("""async t=>{const o=[];const er=()=>document.body.textContent.includes('이 화면을 열지 못했어요');__.S=null;__.lesson(t,0);if(er())o.push('수업');await new Promise(r=>{if(window.QBD?.[t])return r();const e=document.createElement('script');e.src=`qb/${t+1}.js`;e.onload=r;document.head.append(e)});const L=window.QBD[t];for(const i of[0,L.length>>1,L.length-1]){const q=L[i];if(!q.q||!q.id)o.push('문제 '+i)}return o}""",t)
        if r:bad.append((W,t+1,r))
      bad+=[(W,x) for x in pg.errs if 'HTTP response code' not in x];await b.close()
  print('문제 없음' if not bad else bad);sys.exit(bool(bad))
asyncio.run(main())
