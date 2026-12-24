from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,390,844,rm='no-preference')
    await pg.evaluate("__.G.ob=1;__.devOn();__.DEV.nobar=1")
    i=await pg.evaluate("""async()=>{await __.famLoad(['fc']);let n=0;for(const k in VF){if(k==='fc')break;n+=VF[k][3]}const L=VBD[VF.fc[1]-1].fc,j=L.findIndex(o=>o.t==='number'&&o.a<0);await __.devGo('v',n+j);return __.S.q.answer}""");await pg.wait_for_timeout(400)
    print('답',i,'± 단추',await pg.locator('.pm').count());await pg.fill('.mid input',str(-i));await pg.click('.pm');print('칸',await pg.input_value('.mid input'));await pg.click('.mid button.go');await pg.wait_for_timeout(300);print((await pg.inner_text('.verdict')))
    for bad in('abc','--3','3,000'):pass
    # 입체: 천천히 끌기, 빠르게 튕기기, 도중에 다시 잡기, 두 손가락, 단추
    await pg.evaluate("__.open3([['CC(C)C(=O)Cl','가'],['CC(C)C(=O)N(C)C','나']])");await pg.wait_for_timeout(900)
    c=pg.locator('.v3s canvas');bx=await c.bounding_box();snap=lambda:c.evaluate("c=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0;for(let i=0;i<d.length;i+=97)h=(h*31+d[i])|0;return h}")
    a=await snap();await pg.wait_for_timeout(700);print('저절로 안 돎',a==await snap())
    x,y=bx['x']+bx['width']/2,bx['y']+bx['height']/2;await pg.mouse.move(x,y);await pg.mouse.down()
    for k in range(12):await pg.mouse.move(x+k*4,y);await pg.wait_for_timeout(16)
    await pg.wait_for_timeout(200);await pg.mouse.up();s1=await snap();print('끌면 돎',s1!=a);await pg.wait_for_timeout(300);print('천천히 놓으면 멈춤',s1==await snap())
    await pg.mouse.move(x,y);await pg.mouse.down();
    for k in range(5):await pg.mouse.move(x-k*22,y);await pg.wait_for_timeout(8)
    await pg.mouse.up();s2=await snap();await pg.wait_for_timeout(60);s3=await snap();await pg.wait_for_timeout(1200);s4=await snap();await pg.wait_for_timeout(300);print('튕기면 이어 돎',s2!=s3,'곧 멈춤',s4==await snap())
    await pg.locator('.v3z button').nth(1).click();await pg.wait_for_timeout(400);s5=await snap();print('크게',s5!=s4);await pg.locator('.v3z button').nth(2).click();await pg.wait_for_timeout(700);print('처음 자리',await snap()==a)
    cd=await pg.context.new_cdp_session(pg)
    T=lambda t,P:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':u,'y':v,'id':i} for i,(u,v) in enumerate(P)]})
    await T('touchStart',[(x-30,y),(x+30,y)])
    for k in range(8):await T('touchMove',[(x-30-k*6,y),(x+30+k*6,y)])
    await T('touchEnd',[]);await pg.wait_for_timeout(300);print('두 손가락으로 키움',await snap()!=a)
    for k in range(6):await pg.locator('.v3t button').nth(k%2).click()
    await pg.wait_for_timeout(500);print('빠르게 여러 번 바꿔도 그림',await pg.locator('.v3s canvas').count());await pg.keyboard.press('Escape');await pg.wait_for_timeout(600);print('닫힘',await pg.locator('.sheet').count()==0,pg.errs)
    # 오류 화면
    await pg.evaluate("__.S=null;__.V={tab:'ref',tool:'tab',k:999};__.render()");print((await pg.inner_text('.mid'))[:40]);await pg.click('button:has-text("첫 화면으로")');print(await pg.locator('.nd').count()>0);await b.close()
asyncio.run(main())
