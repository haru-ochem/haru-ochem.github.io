# 9판에서 공부한 폰이 9판으로 바뀌어도 기록이 그대로인지, 인터넷 없이 열리는지
import asyncio,http.server,threading,shutil,subprocess,os,json
from playwright.async_api import async_playwright
D='/tmp/mig';shutil.rmtree(D,ignore_errors=True);os.makedirs(D);subprocess.run('git archive 5205416 | tar x -C '+D,shell=True,cwd='/home/claude/haru-ochem.github.io',check=True);shutil.rmtree(D+'/orgo-v7',ignore_errors=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8769),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U='http://127.0.0.1:8769/'
def ok(c,m):print(('ok  ' if c else 'BAD ')+str(m))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();cx=await b.new_context(viewport={'width':360,'height':780},has_touch=True,is_mobile=True);pg=await cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));await pg.goto(U);await pg.evaluate('navigator.serviceWorker.ready');await pg.wait_for_timeout(5000)
    V=lambda:pg.evaluate('window.VER');T=lambda:pg.inner_text('#app');G=lambda:pg.evaluate("JSON.parse(localStorage['ochem:state'])")
    ok(await V()==9,'9판')
    st={'topic':6,'stats':{'0':{'n':9,'ok':8}},'done':{str(i):'2026-12-1'+str(i) for i in range(6)},'words':[{'en':'orbital','ko':'오비탈'}],'cur':{'topic':6,'streak':1,'card':2,'step':1,'quiz':False},'pre':{'s':'2026-12-11','n':'2026-12-12','r':'2026-12-13'},'mem':{'num:meth':[2,'2026-12-20']},'qb':{'0':{'01-01':1,'01-02':0}},'stars':['0-1'],'memos':{'0-1':'내 메모'},'notes':[],'days':{'2026-12-22':{'q':12,'s':900}},'rev':1}
    await pg.evaluate("x=>{const g=JSON.parse(localStorage['ochem:state']||'{}');localStorage['ochem:state']=JSON.stringify({...g,...x})}",st);await pg.reload();await pg.wait_for_timeout(800);ok('7번째' in await T() ,(await T())[:60].replace('\n',' '))
    # 틀린 문제도 하나 남김
    await pg.click('nav.foot button:nth-child(2)');await pg.wait_for_timeout(300)
    shutil.rmtree(D+'/qb');
    for f in os.listdir('/home/claude/haru-ochem.github.io'):
      if f in('.git','orgo-v7'):continue
      s='/home/claude/haru-ochem.github.io/'+f
      if os.path.isdir(s):shutil.copytree(s,D+'/'+f,dirs_exist_ok=True)
      else:shutil.copy(s,D+'/'+f)
    await pg.reload();await pg.wait_for_timeout(1000)
    for i in range(12):
      if await V()==10:break
      await pg.wait_for_timeout(1500)
      if i in(3,7):await pg.reload()
    ok(await V()==10,f'10판으로 바뀜 {await V()}');await pg.wait_for_timeout(600);t=await T();print('   ',t[:220].replace('\n',' '));await pg.screenshot(path='/tmp/s/mig1.png')
    ok('7. 공명' in t,'하던 단원이 열림');g=await pg.evaluate("(()=>{document.querySelectorAll('.nd').length})()")
    d=await pg.evaluate("[...document.querySelectorAll('.nd')].map(e=>e.className.includes(' d')?1:0).join('')");ok(d.startswith('1'),'하던 곳까지 끝난 수업 '+d)
    await pg.wait_for_timeout(9000);n=await pg.evaluate("(async()=>{const k=(await caches.keys());let n=0;for(const x of k)if(x.startsWith('ochemqb'))n=(await (await caches.open(x)).keys()).length;return [k,n]})()");ok(n[1]==46 and len(n[0])==4,n)
    await cx.set_offline(True);await pg.reload();await pg.wait_for_timeout(1200);ok('7. 공명' in await T(),'인터넷 없이 열림')
    await pg.click('.ncard .go');await pg.wait_for_timeout(600);t=await T();ok(' / ' in t,'수업 시작 '+t[:80].replace('\n',' '))
    g=await G();ok(g['topic']==6 and g['memos'].get('0-1')=='내 메모' and g['qb']['0']['01-01']==1 and g['v']==10 and len(g['done'])==6 and g['stars']==['0-1'],'기록 그대로')
    for i in range(20):
      if await pg.locator('.opts').count() and '확인' in (await pg.inner_text('.pbar')):break
      b0=pg.locator('.card .nav .go,.card .nav .alt').last;await b0.click();await pg.wait_for_timeout(350)
    t=await T();ok('확인' in t,'인터넷 없이 확인 문제 '+t[:80].replace('\n',' '))
    await pg.go_back();await pg.wait_for_timeout(500);ok('이어서 배우기' in await T(),'이어서 배우기 남음')
    await pg.click('nav.foot button:nth-child(2)');await pg.wait_for_timeout(300);await pg.click('.mixb');await pg.wait_for_timeout(1500);t=await T();ok('1 / 10' in t,'섞어 풀기 '+t[:60].replace('\n',' '));await pg.go_back();await pg.wait_for_timeout(400)
    await pg.click('nav.foot button:nth-child(3)');await pg.wait_for_timeout(300);await pg.click('.mrefb');await pg.wait_for_timeout(300);await pg.locator('.fl .item').nth(1).click();await pg.wait_for_timeout(600);ok(await pg.locator('.cv3').count()==1,'입체 모형');await pg.go_back();await pg.wait_for_timeout(300);await pg.go_back();await pg.wait_for_timeout(300);ok('표 모음' in await T(),'뒤로 가기로 자료 첫 화면')
    await pg.click('nav.foot button:nth-child(4)');await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/s/mig4.png')
    ok(not er,er[:3])
    # 새로 설치한 폰: 소개 → 수준 확인 → 시작 위치
    c2=await b.new_context(viewport={'width':360,'height':780},has_touch=True,is_mobile=True);p2=await c2.new_page();e2=[];p2.on('pageerror',lambda e:e2.append(str(e)[:200]));await p2.goto(U);await p2.wait_for_timeout(1500);t=await p2.inner_text('#app');ok('하루 20분씩' in t,'첫 화면 소개');await p2.screenshot(path='/tmp/s/ob0.png')
    await p2.click('text=시작하기');await p2.wait_for_timeout(500);await p2.screenshot(path='/tmp/s/ob1.png');await p2.click('text=조금 알아요');await p2.wait_for_timeout(1200);await p2.screenshot(path='/tmp/s/ob2.png');n=0
    while n<14 and await p2.locator('.quiz').count():
      if n%3==2:await p2.click('.dk')
      else:await p2.locator('.opts button').first.click()
      n+=1;await p2.wait_for_timeout(700)
    await p2.screenshot(path='/tmp/s/ob3.png');t=await p2.inner_text('#app');ok('부터 시작해요' in t,f'{n}문제 뒤 결과 '+t[:80].replace('\n',' '));await p2.click('text=여기서 시작');await p2.wait_for_timeout(500);await p2.screenshot(path='/tmp/s/ob4.png');ok(await p2.locator('.path0').count()==1,'길이 보임');await p2.reload();await p2.wait_for_timeout(900);ok(await p2.locator('.path0').count()==1,'다시 열어도 그대로');ok(not e2,e2[:3]);await b.close()
asyncio.run(main())
