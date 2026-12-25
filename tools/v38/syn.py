# 합성 길 쓰기 전부: 시약 글자가 칸에서 잘리지 않는지
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    bad=[];n=0
    for W,H in((360,640),(390,844)):
      b,pg=await open_(p,W,H,dpr=1);ev=pg.evaluate;await ev("(()=>{__.G.ob=1;__.startAt(54,[])})()")
      L=await ev("Object.entries(ACT).flatMap(([t,A])=>A.map((a,i)=>[+t,i]).filter(([,i])=>/^syn/.test(A[i].key||'')))")
      for t,i in L:
        n+=1
        r=await ev("""async([t,i])=>{__.S=__.fresh('review',{title:'합성',kind:'drill',act:'self',queue:[{topic:t,q:JSON.parse(JSON.stringify(ACT[t][i]))}]});await __.load();const b=[...document.querySelectorAll('.nav button')].at(-1);b&&b.click();await new Promise(r=>setTimeout(r,120));const o=[...document.querySelectorAll('.synr .ra>b,.synr .ra>small')];return[o.length,o.filter(c=>{const g=document.createRange();g.selectNodeContents(c);const r=g.getBoundingClientRect(),q=c.parentNode.getBoundingClientRect(),v=c.closest('.rx').getBoundingClientRect();return r.width>q.width+1.5||r.left<v.left-1||r.right>v.right+1}).map(c=>c.textContent),document.querySelector('.synr')?.scrollWidth-document.querySelector('.synr')?.clientWidth]}""",[t,i])
        if not r[0] or r[1] or r[2]>1:bad.append((W,t,i,r))
    print('합성',n,'잘림',bad[:12],len(bad));sys.exit(bool(bad))
asyncio.run(main())
