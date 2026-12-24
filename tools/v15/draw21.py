# 그리기 문제 전부: 정답을 판에 놓고 채점하면 맞다고 하는지, 필요한 글자가 단추에 있는지, 출발 물질이 판에 놓이는지
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,360,640,False,dpr=1)
    r=await pg.evaluate("""async()=>{const out={n:0,bad:[]};
      const gr=o=>{const I=Object.keys(o.a).map(Number);return{e:I.map(i=>o.a[i]),c:I.map(i=>o.c[i]||0),b:Object.entries(o.b).map(([k,v])=>{const[a,b]=k.split('-').map(Number);return[I.indexOf(a),I.indexOf(b),v]}),I}};
      const L=[];for(let t=0;t<46;t++)for(const o of await __.getQb(t))if(o.t==='draw')L.push([o.id,o.g,o.f,o]);
      for(let t=1;t<=46;t++){await new Promise((y,n)=>{const s=document.createElement('script');s.src=`vb/${t}.js`;s.onload=y;s.onerror=y;document.head.append(s)})}
      for(const t in VBD)for(const k in VBD[t])VBD[t][k].forEach((o,i)=>{if(o.t==='draw')L.push([k+i,o.g,o.f,o])});
      for(const[id,g,f,o]of L){out.n++;try{const x=molG(g);let b=null;try{b=place(g)}catch(e){out.bad.push([id,'놓기 '+e.message]);continue}
        const j=judge(b?gr(b):x,g,{start:f&&f!==g?f:'',traps:o.p||[],alt:o.al||[]});if(j.s!==1)out.bad.push([id,g,j.m.slice(0,60)]);if(!b)out.bad.push([id,g,'답이 판에 안 들어감']);
        for(const a of o.al||[]){if(judge(molG(a),g,{alt:o.al}).s!==1)out.bad.push([id,'다른 답'])}
        for(const[s]of o.p||[]){const z=judge(molG(s),g,{traps:o.p,alt:o.al||[]});if(z.s===1)out.bad.push([id,'함정이 정답 처리',s])}
        if(f&&!place(f))out.bad.push([id,f,'출발 물질이 판에 안 들어감'])}catch(e){out.bad.push([id,g,e.message])}}return out}""")
    print(r['n'],len(r['bad']));[print(x) for x in r['bad'][:60]];print(pg.errs[:3]);await b.close()
asyncio.run(main())
