import asyncio,re
exec(open('l.py').read().split("open('l.html'")[0])
g=ring(182,(6,102),(6,46),['#fff','#9db0ff'],[1,1],.035)
D='<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a6ff0"/><stop offset="1" stop-color="#1f2980"/></linearGradient></defs>'
mk=lambda rx:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{D}<rect width="512" height="512" rx="{rx}" fill="url(#b)"/>{g}</svg>'
R='/home/claude/haru-ochem.github.io/'
open(R+'logo.svg','w').write(mk(116))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for n,s,rx in(('logo-192',192,116),('logo-512',512,116),('logo-mask',512,0),('logo-180',180,0)):
      q=await b.new_page(viewport={'width':s,'height':s});await q.set_content(f'<body style="margin:0">{mk(rx).replace("<svg ",f"<svg width={s} height={s} style=display:block ")}');await q.screenshot(path=R+n+'.png',omit_background=True)
asyncio.run(m())
paths=re.findall(r'd="([^"]+)"',g);print('\n'.join(paths))
