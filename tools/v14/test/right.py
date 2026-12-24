from h8 import *
# right.py q|v 몫/전체 : 모든 문제에 정답을 실제로 넣고 눌러, 맞음으로 채점되는지와 그림이 보이는지 봄
JS=r"""async(a)=>{const[k,i]=a;await __.devGo(k,i);const bad=[],$=s=>[...document.querySelectorAll('#app '+s)],w8=()=>new Promise(r=>setTimeout(r,0));await w8();
let q=__.S.q;const name=__.DEV.name,vis=()=>$('svg').filter(x=>{const b=x.getBoundingClientRect();return b.width>30&&b.height>14&&!x.closest('.tb,nav,.bar')}).length;
if(!q)return[name,'?',['문제 없음']];
if((q.smiles||q.code||q.from||q.scheme||q.pair||q.spec||(q.options||[]).some(o=>o.s)||q.type==='draw')&&!vis())bad.push('그림 안 보임');
if(q.type==='tap'||q.type==='charge'){if(!$('.tapq .hit').length)bad.push('누를 자리 없음')}
const press=t=>{const b=$('button').find(b=>b.textContent.trim()===t);if(!b)bad.push(t+' 단추 없음');else if(b.disabled)bad.push(t+' 눌리지 않음');else b.click()};
if(q.type==='choice'){const O=q.options,n=O.findIndex(o=>o.ok);if(O.filter(o=>o.ok).length!==1)bad.push('정답 수 '+O.filter(o=>o.ok).length);if(q.answer!==n)bad.push('정답 번호');const B=$('.opts button');if(B.length!==O.length)bad.push('보기 수 '+B.length);B[n]?.click();await w8();if(!__.S.graded){const g=$('button').find(b=>/^(확인|채점하기|정답 확인)$/.test(b.textContent.trim()));g?.click()}}
else if(q.type==='number'){const I=$('input')[0];if(!I)bad.push('칸 없음');else{I.value=String(q.answer);I.dispatchEvent(new Event('input',{bubbles:true}));press('확인')}}
else if(q.type==='tap'){q.w.on=[...q.want];if(q.need!=='all')q.w.on=[q.want[0]];__.render();await w8();press('채점하기')}
else if(q.type==='charge'){q.w.on={...q.want};__.render();await w8();press('채점하기')}
else if(q.type==='order'||q.type==='rank'){q.w.on=[...q.want];__.render();await w8();press('채점하기')}
else if(q.type==='match'){q.w.a=[...q.want];__.render();await w8();press('채점하기')}
else if(q.type==='draw'){const P=__.place(q.target);q.pad=P;__.render();await w8();press('채점하기')}
else return[name,q.type,['안 본 종류']];
await w8();const g=__.S.graded;if(!g)bad.push('채점 안 됨');else if(!g.ok)bad.push('정답인데 틀림: '+(q.say||''));
if(g&&!q.solution&&!(q.st||[]).length)bad.push('풀이 없음');
return[name,q.type,bad]}"""
async def main():
  k=sys.argv[1];a,n=map(int,sys.argv[2].split('/'))
  from collections import Counter
  async with async_playwright() as p:
    b,pg=await open_(p,390,844,False,dpr=1);await pg.evaluate("__.devOn();__.DEV.nobar=1;__.DEV.mute=1;__.G.tip=9");N=await pg.evaluate(f"__.devN('{k}')");C=Counter();B=0
    for i in range(a,N,n):
      try:r=await pg.evaluate(JS,[k,i])
      except Exception as e:r=[f'#{i}','?',[str(e)[:200]]]
      C[r[1]]+=1
      if r[2]:B+=1;print(i,r,flush=True)
      if pg.errs:print('오류',i,r[0],pg.errs[:1],flush=True);pg.errs.clear()
    print('끝',dict(C),'문제',B);await b.close()
asyncio.run(main())
