# 모든 표의 모든 칸을 앞뒤로 물어 보고 화면이 넘치거나 답이 둘인 곳을 찾음
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));W,H=int(sys.argv[1]),int(sys.argv[2]);sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate;await ev("(()=>{__.G.goal=20;__.startAt(54,[])})()")
    print(W,await ev("""()=>{const CHK=%s,out=[];let n=0;for(const x of TABLES){const F=__.factsOf(x);if(!F.length)out.push([x.n,'없음']);for(const f of F)for(const bk of[0,1]){const o=__.tabOpts(f,bk);if(!o)continue;if(bk&&o.length<3)continue;n++;__.tabQuiz([x],1,[f]);const s=__.S,u=s.L[0];u.bk=!!bk;u.o=o;u.a=bk?f.k:f.v;u.p=null;__.render();if(new Set(o).size<o.length||!o.includes(u.a))out.push([f.id,o]);let c=CHK();c&&out.push([f.id,bk,c]);u.p=o.find(z=>z!==u.a);__.render();c=CHK();c&&out.push([f.id,bk,'채점',c])}}return JSON.stringify([n,out.length,out.slice(0,12)])}"""%CHK));print(pg.errs[:3])
asyncio.run(main())
