# act.js의 모든 손 문제를 열고 채점
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    for W,H in((390,844),(360,640)):
      b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate
      n=await ev("ACT?Object.entries(ACT).reduce((a,[t,A])=>a+A.length,0):0")
      R=await ev("""async()=>{const CHK=%s;const out=[],cn={};__.startAt(54,[]);for(const[t,A]of [...Object.entries(ACT),...Object.entries(BANK),...Object.entries(GEN).flatMap(([t,L])=>(L||[]).flatMap(g=>[0,1,2,3,4,5].flatMap(s=>[0,1].map(()=>[t,[g(s)]]))))])for(const q0 of A||[]){const q=structuredClone(q0);cn[q.type]=(cn[q.type]||0)+1;
        try{__.S=__.fresh('review',{kind:'drill',act:q.type||'x',title:'x',queue:[{topic:+t,q}]});__.load();await new Promise(r=>setTimeout(r,60));const c=()=>{const a=document.querySelector('#app').innerText;if(/undefined|열지 못했|\\[object/.test(a))out.push([t,q.type,q.question,a.slice(0,80)]);const k=CHK();k&&out.push([t,q.type,q.question?.slice(0,40),k])};c();if(!__.S.q){out.push([t,q.type,'q없음']);continue}__.S.q.dk=1;__.grade(-1);c()}catch(e){out.push([t,q.type,q.question,e.message])}}return[cn,out]}"""%CHK)
      print(W,n,json.dumps(R,ensure_ascii=False)[:2500],pg.errs[:3]);await b.close()
asyncio.run(main())
