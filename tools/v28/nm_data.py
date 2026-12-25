# 이름과 구조 자료 검사: 그림판에 들어가는지, 맞는 답이 맞다고 나오는지, 다른 분자의 이름은 틀렸다고 나오는지
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));ONLY=len(sys.argv)>1;sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    bad=set()
    for W,H in((360,640),(390,844)):
      b,pg=await open_(p,W,H,False,dpr=1);pg.set_default_timeout(900000)
      r=await pg.evaluate('''()=>{const no=[],jd=[],T=[];for(const D of NMD)for(const x of D[7]){if(x[6])continue;let o=null;const t=performance.now();try{o=place(x[0])}catch(e){jd.push(x[1]+e)}T.push([performance.now()-t,x[1]]);if(!o){no.push(x[1]);continue}
        const K=Object.keys(o.a),I=new Map(K.map((k,i)=>[k,i])),g={e:K.map(k=>o.a[k]),c:K.map(k=>o.c[k]||0),b:Object.entries(o.b).map(([k,n])=>{const[a,b]=k.split('-');return[I.get(a),I.get(b),n]})};const j=judge(g,x[0],{});if(j.s!==1)jd.push(x[1]+' '+j.m)}return[no,jd,T.sort((a,b)=>b[0]-a[0]).slice(0,3)]}''')
      print(W,H,'못 놓음',len(r[0]),r[0],'채점 틀림',r[1],r[2]);bad|=set(r[0])
      if W==360:
        r=await pg.evaluate('''()=>{const E=[];let n=0;const S=new Map;NMD.forEach((D,k)=>D[7].forEach((x,i)=>{const q=__.nmQ(k,i,2).q;const g=xyOf(x[0]);if(!g)E.push(['그림 없음',x[1]]);const N=x[4]?x[4].split(','):null;if(N&&N.length!==molG(x[0]).e.length)E.push(['번호 수',x[1],x[4]]);if(!x[3].length)E.push(['풀이',x[1]]);if((x[8]||'').length!==x[3].length)E.push(['갈래',x[1]]);
          if(x[6]&&!xyOf(x[6][0]))E.push(['짝 그림',x[1]]);
          for(const a of[x[1],...x[2]]){for(const v of[a,a.toUpperCase(),a.replace(/[-,()]/g,' '),' '+a+' ']){n++;const r=__.nmChk(v,q);if(r.s!==1)E.push([x[1],v,r])}}
          // 보기에서 고르기는 답이 하나뿐인지
          const d=__.nmQ(k,i,1).q;if(d.options){const M=d.options.map(o=>o.s);if(new Set(M).size!==4||d.options.filter(o=>o.ok).length!==1||!d.options[d.answer].ok)E.push(['보기',x[1]]);for(const m of M)if(!xyOf(m))E.push(['보기 그림',x[1],m])}}));
          // 다른 분자의 이름을 적으면 틀려야 함: 무작위 60만 쌍과 같은 단계 전부
          const A=NMD.flatMap((D,k)=>D[7].map((x,i)=>[k,i,x]));let z=1;const R=()=>(z=z*16807%2147483647)/2147483647;const t=(p,q)=>{if(p===q)return;n++;const r=__.nmChk(q[2][1],__.nmQ(p[0],p[1],2).q);if(r.s===1)E.push(['다른데 맞음',p[2][1],q[2][1]])};
          for(let c=0;c<200000;c++)t(A[Math.floor(R()*A.length)],A[Math.floor(R()*A.length)]);for(let k=0;k<NMD.length;k++){const B=A.filter(a=>a[0]===k);for(const p of B)for(let c=0;c<60;c++)t(p,B[Math.floor(R()*B.length)])}
          return[n,E.slice(0,30),E.length]}''')
        print('이름 채점',r[0],'번, 틀림',r[2],r[1])
        # 실제로 다른 구조인지: 앱의 구조 비교로 이웃한 것끼리
        r=await pg.evaluate('''()=>{const E=[],M=new Map;let n=0;for(const D of NMD)for(const x of D[7])if(!x[6]){const g=molG(x[0]),k=[...g.e].sort().join('')+g.b.length+'.'+g.b.reduce((a,b)=>a+b[2],0);if(!M.has(k))M.set(k,[]);for(const[y,h]of M.get(k)){n++;if(same(g,h))E.push([x[1],y])}M.get(k).push([x[1],g])}return[n,E]}''');print('같은 식끼리 구조 비교',r[0],'겹침',r[1])
      print(pg.errs);await b.close()
    json.dump(sorted(bad),open('/home/claude/nm/nodraw.json','w'),ensure_ascii=False);print('그림에서 고를 것',len(bad))
asyncio.run(main())
