# 버전 38 새 문제와 수업: 전부 열어 보고, 입체 그리기는 맞는 그림(1점), 거울상과 쐐기 없는 그림(반만)을 넣어 채점까지 확인. python3 new.py 너비 높이
import sys,os;R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W,H=int(sys.argv[1]),int(sys.argv[2]);sys.path.insert(0,R+'/tools/v15');ARG=sys.argv[:];sys.argv=['x']
from h8 import *
from PIL import Image
import io
ST='''async()=>{const out=[];let n=0,ok=0;for(let t=0;t<55;t++)for(const o of await __.getQb(t)){if(o.t!=='draw'||!/[@\\/\\\\]/.test(o.g)||o.g.includes('.'))continue;n++;const q={ster:true,alt:o.al||[]},pl=place(o.g);if(!pl){out.push([o.id,'판에 안 들어감']);continue}
 const mk=w=>{const st=JSON.parse(JSON.stringify(pl));st.w=w;return sketch(document.createElement('div'),st,()=>{}).graph()};
 const T=stereoOf(o.g),I=Object.keys(pl.a),nb=i=>Object.keys(pl.b).filter(k=>k.split('-').includes(i)&&pl.b[k]===1);
 const C=/@/.test(o.g)?I.filter(i=>pl.a[i]==='C'&&nb(i).length>2&&Object.keys(pl.b).filter(k=>k.split('-').includes(i)).every(k=>pl.b[k]===1)):[];
 const K=C.map(i=>nb(i).sort((a,b)=>{const f=k=>{const j=k.split('-').find(x=>x!==i);return(C.includes(j)?9:0)+nb(j).length};return f(a)-f(b)})[0]);
 let good=null,half=0;for(let m=0;m<1<<C.length;m++){const w={};C.forEach((i,j)=>{w[K[j]]=[+i,m>>j&1?'^':'v']});const r=judge(mk(w),o.g,q);if(r.s===1)good=w;else if(r.s===.5)half++;else out.push([o.id,'이상',r])}
 const none=judge(mk({}),o.g,q);if(good||/[\\/\\\\]/.test(o.g)&&(half||none.s))ok++;else out.push([o.id,'맞는 그림이 없음',C.length,half]);if(C.length&&none.s!==.5)out.push([o.id,'쐐기 없이',none]);if(o.id.includes('S38')===false)out.push(['옛',o.id,o.q])}return[n,ok,out]}'''
async def main():
  async with async_playwright() as p:
    IM=[];BAD=[];b,pg=await open_(p,W,H,dpr=1);ev=pg.evaluate
    await ev("(()=>{__.G.ob=1;__.startAt(54,[])})()")
    if W>380:
      r=await ev(ST);print('입체 그리기',r[:2]);[print(x) for x in r[2]]
    async def s(n,keep):
      await pg.wait_for_timeout(120);c={k:v for k,v in (await ev(CHK) or {}).items() if k!='y'}
      if c:BAD.append((n,c))
      if keep:IM.append(Image.open(io.BytesIO(await pg.screenshot())))
    k=0
    for t in range(55 if '--les' not in ARG else 0):
      for i in await ev("async t=>(await __.getQb(t)).filter(o=>/-[NSP]38-/.test(o.id)).map(o=>o.id)",t):
        await ev("async([t,i])=>{const o=(await __.getQb(t)).find(o=>o.id===i);__.G.paper=false;__.S=__.fresh('review',{title:'새 문제',kind:'drill',act:'draw',queue:[{topic:t,q:{...__.mix(__.toQ(t,o)),step:o.s-1}}]});await __.load()}",[t,i])
        kd=i.split('-')[1];k+=1;await s(i,(kd=='S38' and k%9==0) or (kd=='P38' and k%5==0) or k%40==0)
        if await ev("typeof __.S.q.answer==='number'&&!!__.S.q.options"):
          await ev("__.grade((__.S.q.answer+1)%__.S.q.options.length)");await s(i+' 해설',k%40==0)
    for t,n in((27,1),(28,2)):
      L=await ev("t=>LES[t].map((l,i)=>[i,C[t][l.c].h]).filter(x=>/수득률|추출|확인하기/.test(x[1]))",t);print(L)
      for i,h in L:
        await ev("([t,i])=>__.lesson(t,i)",[t,i])
        for j in range(14):
          if await ev("__.S?.stage!=='concept'"):break
          await s(h+str(j),True);
          if not await ev("__.S.pg<__.S.pages.length-1"):break
          await ev("(()=>{const a=[...document.querySelectorAll('.opt,.asks button,.mid button')].find(b=>/NaHCO|조금만|81%/.test(b.textContent));a&&a.click()})()")
          await ev("[...document.querySelectorAll('.nav button')].at(-1).click()");await pg.wait_for_timeout(450)
    A=[x for x in pg.errs if 'HTTP' not in x];print('본 문제',k,'어긋남',len(BAD));[print(x) for x in BAD[:40]];print('오류',A[:5]);n=12
    for r in range(-(-len(IM)//n)):
      Z=Image.new('RGB',(n*(W+8),H),'#888');[Z.paste(x,(i*(W+8),0)) for i,x in enumerate(IM[r*n:r*n+n])];Z.save(f'/tmp/n{W}_{r}.png')
    sys.exit(bool(A))
asyncio.run(main())
