# 코드를 정리한 뒤 화면이 앞 버전과 똑같은지 견줌. 난수와 시각을 묶어 두고, 자료 전체와 화면 하나하나의 HTML을 비교. 쓰기: python3 tools/same.py <앞 버전 폴더> <새 폴더>
import sys,os,subprocess,json
if len(sys.argv)==3 and sys.argv[1]!='run':
    O=[]
    for i,d in enumerate(sys.argv[1:3]):O.append(subprocess.Popen([sys.executable,__file__,'run',d,f'/tmp/same{i}.json'],env={**os.environ,'OCHEM_APP':d}))
    assert not any(x.wait() for x in O);A,B=[json.load(open(f'/tmp/same{i}.json')) for i in(0,1)]
    bad=[k for k in A if A[k]!=B.get(k)]+[k for k in B if k not in A];print('견준 것',len(A),'다른 것',len(bad),bad[:25])
    for k in bad[:3]:
        a,b=str(A.get(k)),str(B.get(k));i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),0);print(k,'\n 앞',a[max(0,i-120):i+160],'\n 새',b[max(0,i-120):i+160])
    sys.exit(bool(bad))
out=sys.argv[3];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'v15'));sys.argv=['x']
from h8 import *
import re
SM=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'smoke.py')).read();VS=re.search(r'VS="(.*?)"\.split|VS="(.*?)"',SM);VS=(VS[1] or VS[2]).split('|')
INIT="""(()=>{let s=1;window.__seed=x=>{s=x};Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};const D=Date,T=new D('2026-12-28T10:00:00+09:00').getTime();window.Date=class extends D{constructor(...a){a.length?super(...a):super(T)}static now(){return T}}})()"""
async def main():
  R={}
  async with async_playwright() as p:
    b,pg=await open_(p,360,640,dpr=1);await pg.add_init_script(INIT);await pg.reload();await pg.wait_for_timeout(1500);ev=pg.evaluate
    R['자료']=await ev("""()=>JSON.stringify({C,LES,GLOSS,WORD,DECK,LONG,COURSE,BANK:BANK.map(x=>x.filter(y=>typeof y!=='function')),APP,T,K,U,PRE,ESSAY,TABLES,WD,ORD,PIC,GOAL,LIFE,ARW,ACT,N:Object.values(GEN).map(x=>x.length)})""")
    for lv in(-1,12,30,54):
        await ev(f"(()=>{{__seed(7);__.G.ob=1;__.startAt({lv},[])}})()")
        for i,v in enumerate(VS):
            await ev("(()=>{__seed(%d);__.S=null;__.V={%s};__.render()})()"%(i+3,v));await pg.wait_for_timeout(20)
            R[f'{lv} {v}']=await ev("document.querySelector('#app').innerHTML")
    for t in range(55):
        R.update(await ev("""async t=>{const o={},H=()=>document.querySelector('#app').innerHTML,w=()=>new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));
          for(let i=0;i<LES[t].length;i++){__seed(t*50+i+1);__.S=null;__.lesson(t,i);for(let k=0;k<40&&__.S?.stage==='concept';k++){await w();o['수업 '+t+'.'+i+'.'+k]=H();if(k>=__.S.pages.length-1)break;__.S.pg++;__.S.card0=0;__.render()}}
          const L=await __.getQb(t);for(const x of L){__seed(t+11);const q=__.toQ(t,x);__.S=__.fresh('review',{title:'x',kind:'drill',queue:[{topic:t,q}]});__.load();o['문제 '+x.id]=H();if(q.type!=='essay'){__.solve(q,t);o['풀이 '+x.id]=H()}}
          document.querySelector('.sheet')?.remove();return o}""",t))
    print(len(R),pg.errs[:5]);json.dump(R,open(out,'w'),ensure_ascii=False);await b.close()
asyncio.run(main())
