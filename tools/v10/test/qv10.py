from h8 import *
# qv10.py out W H [dark] 단원:번호[:1맞힘|2틀림] …
async def main():
  async with async_playwright() as p:
    o,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);R=[x for x in sys.argv[4:] if x!='dark'];b,pg=await open_(p,W,H,'dark' in sys.argv,dpr=2);f=[];await pg.evaluate("__.G.topic=46;__.G.ob=1;__.G.tip=9")
    for i,x in enumerate(R):
      a=x.split(':');t=int(a[0]);g=int(a[2]) if len(a)>2 else 0
      sel=f"L.find(o=>o.id==='{a[1]}')" if '-' in a[1] else f"L.filter(o=>{a[1]})[0]"
      await pg.evaluate(f"""async()=>{{const L=await __.getQb({t-1}),o={sel};if(!o){{console.error('없음');return}}const q=__.mix(__.toQ({t-1},o)),s=__.fresh('review',{{kind:'drill',title:'x',queue:[{{topic:{t-1},q}},{{}},{{}}]}});s.q=q;s.qt={t-1};s.slot=s.queue[0];s.graded=null;__.S=s;__.render();const g={g};
      if(g){{if(q.options)__.grade(q.options.findIndex(x=>g===1?x.ok:!x.ok));else if(q.type==='number')__.grade(g===1?q.answer:99);else if(q.type==='tap'){{(q.w??={{}}).on=[...q.want];__.grade([],1)}}else if(q.type==='rank'){{q.w={{on:g===1?[...q.want]:[...q.want].reverse(),L:[...q.want]}};__.grade([],g===1?1:0)}}else if(q.type==='match'){{q.w={{at:0,a:g===1?[...q.want]:q.want.map(x=>(x+1)%4)}};__.grade([],g===1?1:0)}}}}}}""")
      await pg.wait_for_timeout(250);await pg.screenshot(path=f'/tmp/s/q{i}.png');f.append(f'/tmp/s/q{i}.png')
    print(pg.errs[:3]);await b.close();import os;os.system(f'python3 /home/claude/test/sheet.py {o} '+' '.join(f))
asyncio.run(main())
