# 모든 구조 그림의 선과 글자가 그림 상자를 넘는지 잰다
from h8 import *
import json,glob,re
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,390,844)
    r=await pg.evaluate("""async()=>{const S=new Set;for(let t=0;t<46;t++)for(const o of await __.getQb(t)){if(o.t==='order'){S.add('~'+o.f+'!');S.add('~'+o.g+'!')}if(o.m)S.add(o.m);for(const x of o.rx||[])if(x!=='?')S.add('R'+x);for(const x of o.o||[])if(String(x[0])[0]==='§')S.add(x[0].slice(1))}
     const d=document.createElement('div');d.className='mol';d.style.cssText='width:200px';document.body.append(d);const bad={};let n=0;const T=Object.keys(window).filter(k=>/draw/i.test(k));
     for(let s of S){if(s[0]==='R')s=s.slice(1);if(/[^\\w@+\\-\\[\\]()=#\\/\\\\.~!%*:]/.test(s))continue;let e;try{e=document.createElement('div');e.className='mol';e.style.width='300px';document.body.append(e);fig(e,s,72)}catch{continue}const v=e.querySelector('svg');if(!v){e.remove();continue}n++;const B=v.viewBox.baseVal,g=v.getBBox();const o=Math.max(B.x-g.x,B.y-g.y,g.x+g.width-B.x-B.width,g.y+g.height-B.y-B.height);if(o>-.5)bad[s]=+o.toFixed(1);e.remove()}
     return[n,Object.keys(bad).length,Object.entries(bad).sort((a,b)=>b[1]-a[1]).slice(0,12),T]}""")
    print(r,pg.errs[:2]);await b.close()
asyncio.run(main())
