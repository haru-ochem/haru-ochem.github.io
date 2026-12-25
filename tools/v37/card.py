import asyncio,os
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,ignore_https_errors=True);pg=await c.new_page();await pg.goto(os.environ.get('U','https://haru-ochem.github.io/'));await pg.wait_for_timeout(3000);await pg.screenshot(path='/tmp/ob.png')
    pg=await b.new_page(viewport={'width':1200,'height':630});L=open('/home/claude/haru-ochem.github.io/tools/v23/logo.svg').read()
    H=f'''<style>@font-face{{font-family:P;src:url(file:///home/claude/haru-ochem.github.io/font.woff2);font-weight:45 920}}*{{margin:0}}body{{width:1200px;height:630px;overflow:hidden;background:#3f51b5;font-family:P;color:#fff;position:relative}}
.t{{position:absolute;left:72px;top:150px}}.t svg{{width:88px;height:88px;display:block;border-radius:21px}}h1{{font-size:104px;font-weight:800;letter-spacing:-.04em;line-height:1;margin-top:32px}}p{{font-size:31px;font-weight:500;line-height:1.45;margin-top:28px;color:#e3e7ff}}
.p{{position:absolute;border-radius:44px;overflow:hidden;border:10px solid #171c45;background:#fbfcfe;box-sizing:content-box}}.p img{{display:block;width:100%}}</style>
<div class=t>{L}<h1>유기화학</h1><p>원자 하나부터 전공책 문제까지<br>전공책 31개 장을 번호로 찾아 풀어요</p></div>
<div class=p style="left:604px;top:64px;width:262px;height:620px"><img src="file:///tmp/ob.png"></div><div class=p style="left:900px;top:-50px;width:262px;height:567px"><img src="file:///home/claude/haru-ochem.github.io/shot2.png"></div>'''
    open('/tmp/card.html','w').write(H);await pg.goto('file:///tmp/card.html');await pg.wait_for_timeout(600);await pg.screenshot(path='/tmp/card.png')
asyncio.run(main())
