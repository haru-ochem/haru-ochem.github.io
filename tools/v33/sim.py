# 틀린 것이 많이 쌓였을 때 며칠 만에, 빠짐없이 도는지 흉내 내기
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,390,844,False,dpr=1)
    print(await pg.evaluate('''()=>{const out={};for(const[N,add,ok]of[[30,2,.8],[120,3,.8],[300,3,.7],[60,10,.5]]){
      const n=9,I=[1,3,7],day=__.day;let id=0,L=[],max=0,left=0;const mk=b=>({id:id++,box:b,ago:-Math.floor(Math.random()*10),key:'k'+Math.floor(Math.random()*40),seen:0,f:0}),dd=x=>day(x);
      for(let i=0;i<N;i++)L.push({...mk(0),old:1});let d=0,hist=[],per=[];
      for(;d<120;d++){const V=L.map(m=>({m,due:day(m.ago),key:m.key,f:m.f,now:0,r:(1+19/81*Math.max(0,I[m.box]-m.ago)/I[m.box])**-.5}));const P=__.missPick(V,L.filter(m=>m.ago<=0).length>n*3?Math.round(n*1.5):n);per.push(P.length);if(new Set(P).size!==P.length)return'겹침';
        for(const{m}of P){m.seen=d+1;if(Math.random()<ok){m.box++;if(m.box>2)L.splice(L.indexOf(m),1);else m.ago=m.box===1?3:7;for(const x of L)if(x!==m&&x.key===m.key&&x.ago<=0){x.box=Math.min(2,x.box+1);x.ago=3}}else{m.box=0;m.ago=1;m.f++}}
        for(const x of L)x.ago--;if(d<20)for(let i=0;i<add;i++)L.push({...mk(0),ago:0});
        if([6,13,29,59,119].includes(d))hist.push([d+1,L.length,L.filter(m=>m.old&&!m.seen).length])}
      out[`처음 ${N}, 하루 ${add}개씩 20일 더, 정답률 ${ok}`]={'[날, 남은 것, 한 번도 못 본 것]':hist,'하루 최대':Math.max(...per)}}return out}'''))
    print(pg.errs)
asyncio.run(main())
