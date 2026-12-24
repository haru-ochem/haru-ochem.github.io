# 표정이 있는 기록을 넣고 여러 화면을 한 장에: shots.py out W H cols [dark] [new] 이름=식 ...
from h8 import *
from PIL import Image,ImageDraw
SEED="""(()=>{__.G.ob=1;__.G.tip=9;__.G.at=13;__.G.topic=13;for(let i=0;i<13;i++)__.G.done[i]=new Date(Date.now()-(15-i)*864e5).toISOString().slice(0,10);for(let i=0;i<3;i++)__.G.les[__.lesKey(13,i)]='2026-12-23';const d=new Date();for(let i=0;i<5;i++){const x=new Date(d-i*864e5).toISOString().slice(0,10);__.G.days[x]={q:18-i,ok:15-i,s:i?1300:700,g:0}}[[0,40,38],[5,33,26],[8,52,31],[11,60,44],[12,30,27],[13,18,10]].forEach(([t,n,ok])=>{__.G.stats[t]={n,ok}});
window.Q=async id=>{const t=+id.match(/\\d+/)[0]-1,o=(await __.getQb(t)).find(o=>o.id===id);__.S=__.fresh('review',{title:'x',kind:'drill',queue:[{topic:t,q:{...__.mix(__.toQ(t,o)),step:o.s-1}},{},{},{}]});__.load()};
window.FV=async(k,i)=>{await __.famLoad([k]);__.S=__.fresh('review',{title:'x',kind:'drill',queue:[__.toV(k,i,-9),{},{},{}]});__.load()};window.WR=()=>{const q=__.S.q;q.options?__.grade(q.options.findIndex(o=>!o.ok)):(q.dk=1,__.grade(-1))};window.RT=()=>__.grade(__.S.q.options.findIndex(o=>o.ok));
window.MISS=async(n)=>{for(const t of [3,8,11,12]){const L=(await __.getQb(t)).filter(o=>o.t==='choice').slice(0,n);for(const o of L)__.G.miss.push({topic:t,q:__.toQ(t,o),due:'2026-12-2'+(3+(n%3)),lv:0})}}})()"""
async def main():
  out,W,H,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);R=sys.argv[5:];D='dark' in R;N='new' in R;R=[x for x in R if x not in('dark','new')]
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,D,dpr=1);I=[]
    if not N:await pg.evaluate(SEED)
    for x in R:
      n,_,e=x.partition('=')
      for s in e.split(';;'):
        try:await pg.evaluate(s)
        except Exception as er:print(n,str(er)[:200])
        await pg.wait_for_timeout(450)
      await pg.wait_for_timeout(350);r=await pg.evaluate(CHK)
      if r:print(n,r)
      await pg.screenshot(path='/tmp/s/p.png');I.append((n,Image.open('/tmp/s/p.png').convert('RGB').copy()))
    if pg.errs:print(pg.errs[:4])
    await b.close();k=len(I);rows=-(-k//cols);S=Image.new('RGB',(cols*(W+10),rows*(H+10)),(140,146,158))
    for i,(n,im) in enumerate(I):S.paste(im,(i%cols*(W+10),i//cols*(H+10)))
    S.save(out)
asyncio.run(main())
