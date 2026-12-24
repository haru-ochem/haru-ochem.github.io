from h8 import *
# dev.py 종류(scr les q v) W H 몫/전체 [dark] [step=1] : 개발자 모드 길을 따라 모두 열고 점검
async def main():
  k,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);a,n=map(int,sys.argv[4].split('/'));dark='dark' in sys.argv;st=int(next((x[5:] for x in sys.argv if x.startswith('step=')),1))
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,dark,dpr=1);await pg.evaluate("__.devOn();__.DEV.nobar=1;__.G.tip=9;window.NOS={}")
    N=await pg.evaluate("({scr:()=>__.DEV,les:()=>0})&&0");total=await pg.evaluate(f"__.devN('{k}')");bad=0;seen=0
    for i in range(max(a,int(next((x[5:] for x in sys.argv if x.startswith('from=')),0))+a),total,n*st):
      try:r=await pg.evaluate(f"""async()=>{{const CHK={CHK};await __.devGo('{k}',{i});const out=[];const c=t=>{{const r=CHK();if(r)out.push([t,r])}};c('');
        const need=async L=>{{for(const x of L){{let d=null;try{{d=await getS3(x[0])}}catch{{}}if(!d)NOS[x[0]]='{k}{i}'}}}};
        if('{k}'==='les')await need(__.pageSolids());
        if('{k}'==='q'||'{k}'==='v'){{const q=__.S.q;if(/\\b(this|these|shown)\\b.{{0,24}}(structure|molecule|compound|alkene|product|drawing|figure|conversion|spectr)/i.test(q.question)&&!document.querySelector('.quiz svg,.quiz canvas,.quiz table'))out.push(['그림 없음',q.question.slice(0,70)]);await need(__.solids(q,true));if(q.options)__.grade(q.options.findIndex(o=>!o.ok));else{{q.dk=1;__.grade(-1)}}c('채점');__.solve(q,__.S.qt);const sh=document.querySelector('.sheet');if(/(^|>)(0|false|undefined|null)(<|$)/.test(sh?.querySelector('.ans')?.innerHTML||''))out.push(['군더더기']);if(!sh||!sh.querySelector('.sol li'))out.push(['풀이 없음']);for(const l of sh.querySelectorAll('.sol li'))if(l.textContent.length>150)out.push(['긴 풀이',l.textContent.length]);sh.remove()}}
        return[__.DEV.name,out]}}""")
      except Exception as e:r=[f'#{i}',[['실패',str(e)[:200]]]]
      seen+=1
      if r[1]:bad+=1;print(k,i,r[0],json.dumps(r[1],ensure_ascii=False)[:400],flush=True)
      if pg.errs:print('오류',i,r[0],pg.errs[:2],flush=True);pg.errs.clear()
    print('본 것',seen,'문제',bad);nos=await pg.evaluate("NOS");json.dump(nos,open(f'/tmp/nos_{k}_{a}.json','w'));print('입체 없음',len(nos));await b.close()
asyncio.run(main())
