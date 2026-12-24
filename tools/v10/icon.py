import asyncio
from playwright.async_api import async_playwright
# 탄소 사슬이 한 칸씩 올라가 끝 원자(주황)에 닿는 모양
import math
def svg(s,k=1,r=0):
    c=256;T=lambda x,y:(c+(x-c)*k,c+(y-c)*k);R=122;cx,cy=192,292
    V=[T(cx+R*math.sin(math.radians(60*i)),cy-R*math.cos(math.radians(60*i))) for i in range(6)];A=T(cx+R*math.sin(math.radians(60))+110,cy-R*.5-64);w=42*k
    I=[T(cx+(R-62)*math.sin(math.radians(60*i)),cy-(R-62)*math.cos(math.radians(60*i))) for i in range(6)]
    ring='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in V)+'Z'
    ln=lambda p,q:f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}" viewBox="0 0 512 512"><rect width="512" height="512" rx="{r}" fill="#3f55c6"/><path d="{ring}{ln(V[1],A)}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/><path d="{ln(I[4],I[5])}{ln(I[2],I[3])}" fill="none" stroke="#a9b7f3" stroke-width="{w*.62}" stroke-linecap="round"/><circle cx="{A[0]}" cy="{A[1]}" r="{64*k}" fill="#3f55c6"/><circle cx="{A[0]}" cy="{A[1]}" r="{50*k}" fill="#ffb648"/></svg>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        for n,s,k,r in(('icon-192',192,1.0,42),('icon-512',512,1.0,112),('icon-mask',512,.8,0)):
            await pg.set_viewport_size({'width':s,'height':s});await pg.set_content(f'<body style="margin:0;background:transparent">{svg(s,k,r)}');await pg.screenshot(path=n+'.png',omit_background=True)
        await pg.set_viewport_size({'width':760,'height':280});await pg.set_content('<body style="margin:24px;background:#e8eaf0;display:flex;gap:24px;align-items:center">'+svg(192,1.0,42)+svg(192,.8,96)+svg(72,1.0,16)+svg(48,1.0,11));await pg.screenshot(path='sheet.png');await b.close()
asyncio.run(main())
