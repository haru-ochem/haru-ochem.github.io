# 문제를 화면에서 실제로 눌러 정답을 내고, 맞다고 채점되는지 봄. python3 solve21.py 몫/전체
from h8 import *
async def main():
  a,n=map(int,sys.argv[1].split('/'))
  async with async_playwright() as p:
    b,pg=await open_(p,360,640,False,dpr=1);await pg.evaluate("__.devOn();__.DEV.nobar=1;__.G.tip=9")
    N=await pg.evaluate("__.devN('q')");bad=0;C={}
    for i in range(a,N,n):
      try:r=await pg.evaluate("""async i=>{await __.devGo('q',i);const q=__.S.q,$$=s=>[...document.querySelectorAll('.quiz '+s+', #app '+s)].filter((x,k,A)=>A.indexOf(x)===k),go=()=>{const b=$$('button').find(b=>b.textContent.trim()==='채점하기');if(!b)return'채점 단추 없음';if(b.disabled)return'채점 단추가 잠김';b.click()};
        const id=q.id||__.DEV.name,t=q.type;let m='';
        if(q.options){const j=q.options.findIndex(o=>o.ok),B=$$('.opts button');if(B.length!==q.options.length)m='보기 수 '+B.length;else{B[j].click();if(!__.S.graded)go()}}
        else if(t==='order'){for(const x of (q.alt&&q.alt.length&&i%2?q.alt[0]:q.want)){const k=__.S.q.w.L.findIndex((y,z)=>y===x&&!$$('.bank button')[z].disabled);if(k<0){m='시약 못 누름 '+x;break}$$('.bank button')[k].click()}m=m||go()}
        else if(t==='rank'){for(const x of q.want){const k=__.S.q.w.L.indexOf(x);$$('.rk button')[k].click()}m=go()}
        else if(t==='match'){for(let k=0;k<q.left.length;k++){$$('.mrow button')[k].click();$$('.opts.mt button')[q.want[k]].click()}m=go()}
        else if(t==='tap'){for(const x of q.need==='all'?q.want:q.want.slice(0,1)){const e=$$('.hit').find(e=>+e.dataset.i===x);if(!e){m='누를 자리 없음 '+x;break}const r=e.getBoundingClientRect();e.ownerSVGElement.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2}))}m=m||go()}
        else if(t==='charge'){for(const k in q.want)for(let z=0;z<(q.want[k]>0?1:2);z++){const e=$$('.hit').find(e=>e.dataset.i===k);if(!e){m='자리 없음';break}e.dispatchEvent(new MouseEvent('click',{bubbles:true}))}m=m||go()}
        else if(t==='number'){const e=$$('input')[0];if(!e)m='입력칸 없음';else{e.value=String(q.answer);e.dispatchEvent(new Event('input',{bubbles:true}));const B=$$('button').find(b=>/채점|확인/.test(b.textContent));if(B)B.click();else m='확인 단추 없음'}}
        else if(t==='draw')return[t,id,''];
        const g=__.S.graded;return[t||'?',id,m||(!g?'채점 안 됨':g.ok?'':'정답인데 틀렸다고 함')]}""",i)
      except Exception as e:r=['실패',str(i),str(e)[:200]]
      C[r[0]]=C.get(r[0],0)+1
      if r[2]:bad+=1;print(i,r,flush=True)
      if pg.errs:print('오류',i,r[1],pg.errs[:1],flush=True);pg.errs.clear()
    print('본 것',C,'문제',bad);await b.close()
asyncio.run(main())
