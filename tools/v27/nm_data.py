# 이름과 구조 자료 검사: 그림판에 들어가는지, 맞는 답이 맞다고 나오는지, 다른 분자와 겹치지 않는지
import sys;sys.path.insert(0,'/home/claude/haru-ochem.github.io/tools/v15');sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    bad=set()
    for W,H in((360,640),(390,844)):
      b,pg=await open_(p,W,H,False,dpr=1);pg.set_default_timeout(400000)
      r=await pg.evaluate('''()=>{const no=[],jd=[];for(const D of NMD)for(const x of D[7]){if(D[0]==='ez')continue;let o=null;try{o=place(x[0])}catch(e){jd.push(x[1]+e)}if(!o){no.push(x[1]);continue}
        const K=Object.keys(o.a),I=new Map(K.map((k,i)=>[k,i])),g={e:K.map(k=>o.a[k]),c:K.map(k=>o.c[k]||0),b:Object.entries(o.b).map(([k,n])=>{const[a,b]=k.split('-');return[I.get(a),I.get(b),n]})};const j=judge(g,x[0],{});if(j.s!==1)jd.push(x[1]+' '+j.m)}return[no,jd]}''')
      print(W,H,'못 놓음',r[0],'채점 틀림',r[1]);bad|=set(r[0]);
      if W==360:
        r=await pg.evaluate('''()=>{const E=[],Z={};let n=0;NMD.forEach((D,k)=>D[7].forEach((x,i)=>{const q=__.nmQ(k,i,2).q;for(const a of[x[1],...x[2],x[1].toUpperCase(),x[1].replace(/[-,()]/g,' ')]){n++;const r=__.nmChk(a,q);if(r.s!==1)E.push([x[1],a,r])}
          for(const D2 of NMD)for(const y of D2[7])if(y!==x){const r=__.nmChk(y[1],q);n++;if(r.s===1)E.push(['다른데 맞음',x[1],y[1]])}
          const g=xyOf(x[0]);if(!g)E.push(['그림 없음',x[1]]);const N=x[4]?x[4].split(','):null;if(N&&N.length!==molG(x[0]).e.length)E.push(['번호 수',x[1],x[4]])}));
          const T=[];const t=(n,a)=>{NMD.forEach((D,k)=>D[7].forEach((x,i)=>{if(x[1]===n)T.push([n,a,__.nmChk(a,__.nmQ(k,i,2).q)])}))};
          t('2-methylbutane','3-methylbutane');t('2-methylbutane','methylbutane');t('3-ethyl-2-methylpentane','2-methyl-3-ethylpentane');t('2,2-dimethylbutane','2-methylbutane');t('2,2-dimethylbutane','2,2-methylbutane');t('2-methylbutane','2-mehtylbutane');t('2-methylbutane','2-ethylbutane');t('3-methylbutan-2-ol','3-methylbutane');t('(E)-but-2-ene','but-2-ene');t('(E)-but-2-ene','(Z)-but-2-ene');t('ethyl propanoate','propyl ethanoate');t('pentane','petane');t('pentane','hello');t('p-bromotoluene','para bromotoluene');t('2-methylpropan-2-ol','t-butyl alcohol');t('pentane','n-pentane');return[n,E.slice(0,30),E.length,T]}''')
        print('이름 채점',r[0],'번, 틀림',r[2],r[1]);[print(' ',x) for x in r[3]]
      print(pg.errs);await b.close()
    json.dump(sorted(bad),open('/home/claude/nm/nodraw.json','w'));print(len(bad))
asyncio.run(main())
