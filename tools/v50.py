# 버전 50 검사: 옛 이름으로 써도 맞는지, 옛 이름의 기록이 새 이름으로 옮겨지는지
import sys,os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,360,640);ev=pg.evaluate
    r=await ev("""()=>{const bad=[];let n=0;for(const D of NMD)for(const x of D[7])for(const v of[x[1],...x[2]]){n++;const r=__.nmChk(v,{name:x[1],al:x[2]});if(r?.s!==1)bad.push([x[1],v,JSON.stringify(r)])}return[n,bad.length,bad.slice(0,5),Object.keys(NMREN).length,Object.entries(NMREN).filter(([o,k])=>{const x=NMD.flatMap(D=>D[7]).find(x=>x[1]===k);return!x||!x[2].includes(o)}).slice(0,9)]}""")
    print('이름',r)
    m=await ev("""()=>{const G=__.G;G.nm={'2-methylpropene':3,'ethene':1};G.nf={'w1-methylcyclohexene':1};G.nr={'p-xylene|1':[1,'2026-12-28']};__.mig10();return JSON.stringify([G.nm,G.nf,G.nr])}""");print('기록',m);assert '2-methylprop-1-ene":3' in m and '1,4-xylene|1' in m and 'w1-methylcyclohex-1-ene' in m
    # 이름이 바뀐 분자의 문제 화면: 이름 쓰기, 구조 고르기와 풀이
    k=await ev("(()=>{const N=new Set(Object.values(NMREN)),o=[];NMD.forEach((D,k)=>D[7].forEach((x,i)=>N.has(x[1])&&o.push([k,i])));return o})()");B=[]
    for a,i in k:
      for g in(1,2):
        await ev(f"(()=>{{__.S=__.fresh('review',{{title:'x',kind:'drill',queue:[__.nmQ({a},{i},{g})]}});__.load()}})()")
        c=await ev(CHK) or {}
        for z in('small','stray'):c.pop(z,None)
        if c:B.append((a,i,g,c))
    print('문제 화면',2*len(k),'어긋남',len(B),B[:12]);assert not B
    assert r[1]==0,r;assert not pg.errs,pg.errs;await b.close()
asyncio.run(main())
