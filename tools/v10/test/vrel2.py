# 고친 문제마다 변형 4개를 실제로 뽑아 유형과 물음을 봄
from h8 import *
import json,random
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,390,844);ids=json.load(open('/tmp/fixed.json'))
    r=await pg.evaluate("""async ids=>{const R=[];await __.famLoad(Object.keys(VF));for(let t=0;t<46;t++)for(const o of await __.getQb(t)){if(!ids.includes(o.id))continue;__.S={kind:'x'};await __.startVar({...__.toQ(t,o),step:o.s-1},t);const s=__.S;R.push([o.id,o.q,s.queue?.length,s.queue?.map(x=>x.q.vk+': '+x.q.question)])}return R}""",ids)
    bad=[x for x in r if x[2]!=4];print(len(r),'4개 아님',len(bad),bad[:3])
    random.seed(3)
    for x in random.sample(r,14):print(x[0],x[1][:90]);[print('     ',y[:100]) for y in x[3]]
    print(pg.errs[:3]);await b.close()
asyncio.run(main())
