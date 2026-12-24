import sys;sys.path.insert(0,'/home/claude/haru-ochem.github.io/tools/v15');W,H=int(sys.argv[1]),int(sys.argv[2]);sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate
    print(await ev("""async()=>{const CHK=%s;const out=[];const w=ms=>new Promise(r=>setTimeout(r,ms));__.startAt(54,[]);for(let i=0;i<55;i++)LES[i].forEach((_,j)=>__.G.les[i+'-'+j]='2026-12-20');
      let nq=0,nv=0,bad=0;const sz={};for(let ch=1;ch<=31;ch++)for(const m of[0,1,2]){__.S=null;__.V={tab:'ex',p:'book',ch};__.render();const B=[...document.querySelectorAll('.mid button')].filter(x=>/전공책 문제만|변형만|섞어서 10/.test(x.textContent));const pick=m===0?/섞어서/:m===1?/문제만/:/변형만/;B.find(x=>pick.test(x.textContent)).click();for(let k=0;k<100&&!(__.S&&__.S.queue);k++)await w(30);const s=__.S;if(!s){out.push([ch,m,'안 열림',__.V.qErr]);continue}
        const v=s.queue.filter(x=>x.q.vk).length;nq+=s.queue.length;nv+=v;sz[m+':'+s.queue.length+'/'+v]=(sz[m+':'+s.queue.length+'/'+v]||0)+1;const key=s.queue.map(x=>x.q.vk?x.q.vk+x.q.vi:x.q.qid);if(new Set(key).size<key.length)out.push([ch,m,'겹침']);
        for(let k=0;k<100&&!s.q;k++)await w(20);const tg=[...document.querySelectorAll('.bkt')].map(e=>e.textContent)[0];if(!tg)out.push([ch,m,'표시 없음']);
        for(let i=0;i<s.queue.length;i++){for(let k=0;k<100&&!__.S.q;k++)await w(20);await w(15);let c=CHK();c&&!('stray'in c)&&out.push([ch,m,i,__.S.q.vk||__.S.q.qid,c]);__.S.q.dk=1;__.grade(-1);await w(10);c=CHK();c&&!('stray'in c)&&out.push([ch,m,i,'채점',c]);__.step();await w(10)}
        if(__.S.stage!=='result')out.push([ch,m,'결과 아님',__.S.stage]);else{const h=[...document.querySelectorAll('button')].map(b=>b.textContent);if(ch<2)out.push(h.join('|'))}}
      return[nq,nv,sz,out]}"""%CHK))
    print(pg.errs[:4]);await b.close()
asyncio.run(main())
