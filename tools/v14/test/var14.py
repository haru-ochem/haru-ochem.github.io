# 변형 골라 풀기 엔진 점검: 조건마다 문제가 맞게 나오는지, 난이도가 따라오는지, 틀린 것이 다시 나오는지
from h8 import *
JS="""async()=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),out=[],bad=[];
const play=async(f,rule)=>{await __.vGo({...__.VF0,...f});const S=__.S;if(!S||!S.vp)return null;const seq=[];for(let i=0;i<S.vp.n;i++){const q=__.S.q,sl=__.S.slot;const ok=rule(i,q);seq.push([q.vk,q.vi,q.step+1,q.type,ok?1:0,sl.ag?1:0,S.vp.lv]);const type=q.type;__.grade(ok?(q.answer??-1):-2,ok?1:0);if(!__.S.graded)bad.push('채점 안 됨 '+q.vk+q.vi);__.step()}
 const st=__.S.stage;return{seq,st,n:S.vp.n,log:S.log.length}};
const T=(n,c)=>{if(!c)bad.push(n)};
for(const f of [{u:'all',n:40},{u:'t14',n:20},{u:'p3',n:40,lv:1},{u:'p3',n:20,lv:3},{u:'t13',ty:2,n:10},{u:'all',ty:3,n:20},{u:'all',ty:4,n:20},{u:'t14',F:['e2z'],n:40},{u:null,n:10}]){const pool=new Set(__.vPool({...__.VF0,...f}).map(x=>x[0]+'.'+x[1]));const r=await play(f,()=>Math.random()<.7);if(!r){bad.push('시작 안 됨 '+JSON.stringify(f));continue}
 const ids=r.seq.map(x=>x[0]+'.'+x[1]);T('겹침 '+JSON.stringify(f),new Set(ids).size===ids.length);T('조건 밖 '+JSON.stringify(f),ids.every(x=>pool.has(x)));T('끝 '+r.st,r.st==='result'&&r.log===r.n&&r.n===Math.min(f.n,pool.size));
 r.seq.forEach((x,i)=>{const y=r.seq[i-1];if(x[5])T('한 번 더가 다른 유형',y&&!y[4]&&y[0]===x[0]&&x[2]<=y[2])});
 out.push(JSON.stringify(f)+' '+pool.size+' 유형 '+new Set(r.seq.map(x=>x[0])).size+' 난이도 '+r.seq.map(x=>x[2]+(x[4]?'':'x')+(x[5]?'*':'')).join(' '))}
let r=await play({u:'t14',F:['e2z','e2h'],n:20},()=>true);out.push('모두 맞힘 '+r.seq.map(x=>x[2]).join(' '));r=await play({u:'all',n:20},()=>true);out.push('전체 모두 맞힘 '+r.seq.map(x=>x[2]).join(' '));r=await play({u:'all',n:20},()=>false);out.push('모두 틀림 '+r.seq.map(x=>x[2]+(x[5]?'*':'')).join(' '));
const m=__.vPool({...__.VF0,u:'all',st:2}).length,sum=Object.values(__.G.vr).reduce((a,x)=>a+(x[4]?x[4].split(',').length:0),0);T('틀린 수 '+m+' '+sum,m===sum&&m>0);r=await play({u:'all',st:2,n:40},()=>true);out.push('틀린 것 '+m+' → '+__.vPool({...__.VF0,u:'all',st:2}).length);out.push('약한 유형 문제 '+__.vPool({...__.VF0,u:'all',st:3}).length+', 안 푼 것 '+__.vPool({...__.VF0,u:'all',st:1}).length);
// 틀린 문제의 다른 모습
__.G.miss=[];const L=(await __.getQb(14)).filter(o=>o.t==='choice'&&o.v?.length).slice(0,4);for(const o of L)__.G.miss.push({topic:14,q:__.toQ(14,o),box:1,due:'2026-01-01'});await __.famLoad([...new Set(L.flatMap(o=>o.v))]);
__.S=__.fresh('review',{title:'틀린 문제',kind:'drill',from2:'miss',queue:__.G.miss.map(m=>({topic:14,miss:m}))});__.load();const seq=[];for(let i=0;i<4;i++){const q=__.S.q;seq.push([__.S.slot.nv,q.vk,q.question.slice(0,30)]);__.grade(i<2?(q.answer??-1):-2,i<2?1:0);__.step()}out.push('다른 모습 '+JSON.stringify(seq));out.push('그 뒤 '+JSON.stringify(__.G.miss.map(m=>[m.box,m.due,m.q.vk||m.q.qid])));T('원래 문제가 남아야',__.G.miss.length===4&&__.G.miss.every(m=>m.q.qid));
return{out,bad}}"""
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,360,640);await pg.evaluate("__.G.ob=1;__.G.tip=9;for(let i=0;i<16;i++)__.G.done[i]='0';__.G.topic=16")
    r=await pg.evaluate(JS);print('\n'.join(r['out']));print('문제',r['bad'],pg.errs);await b.close()
asyncio.run(main())
