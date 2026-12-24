from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,390,844);await pg.evaluate("__.devOn();__.DEV.nobar=1")
    r=await pg.evaluate("""async()=>{const miss={},cnt={q:0,qh:0,v:0,vh:0,l:0,lh:0};const have=async(k,w)=>{let d;try{d=await getS3(k)}catch{};if(!d)(miss[k]??=[]).push(w);return !!d};
    for(let t=0;t<46;t++){for(const o of await __.getQb(t)){if(o.t==='essay')continue;const L=__.solids(__.toQ(t,o),true);cnt.q++;if(L.length)cnt.qh++;for(const x of L)await have(x[0],o.id)}}
    await __.famLoad(Object.keys(VF));for(const k in VF)for(let i=0;i<VF[k][3];i++){const L=__.solids(__.toV(k,i,-9).q,true);cnt.v++;if(L.length)cnt.vh++;for(const x of L)await have(x[0],k+i)}
    return{cnt,n:Object.keys(miss).length,miss:Object.entries(miss).map(([k,v])=>k+' '+v.length+' '+v[0])}}""")
    print(r['cnt'],r['n']);print('\n'.join(r['miss'][:60]));json.dump(r,open('/tmp/cov3.json','w'));print(pg.errs[:3]);await b.close()
asyncio.run(main())
