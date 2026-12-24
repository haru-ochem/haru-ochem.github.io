import math,asyncio
from playwright.async_api import async_playwright
P=lambda r,a,cx=256,cy=256:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
f=lambda p:f'{p[0]:.1f} {p[1]:.1f}'
def bg(a,b):return f'<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="512" height="512" rx="116" fill="url(#b)"/>'
V={}
def leaf(R,i,o,n,g=0):
    # 육각형 한 변을 잎으로. o 바깥 부풂, n 안쪽 부풂
    a,b=P(R,60*i-90),P(R,60*i-30);dx,dy=b[0]-a[0],b[1]-a[1];a=(a[0]+dx*g,a[1]+dy*g);b=(b[0]-dx*g,b[1]-dy*g);q=math.radians(60*i-60);u,v=math.cos(q),math.sin(q)
    def c(p,k,s):return (p[0]+s*dx*.24+u*k,p[1]+s*dy*.24+v*k)
    return f'M{f(a)}C{f(c(a,o,1))} {f(c(b,o,-1))} {f(b)}C{f(c(b,-n,-1))} {f(c(a,-n,1))} {f(a)}Z'
def ring(R,big,small,cols,ops,g=0,rot=0):return f'<g transform="rotate({rot} 256 256)">'+''.join(f'<path d="{leaf(R,i,*(big if i%2==0 else small),g)}" fill="{cols[i%2]}" fill-opacity="{ops[i%2]}" stroke="{cols[i%2]}" stroke-opacity="{ops[i%2]}" stroke-width="6" stroke-linejoin="round"/>' for i in range(6))+'</g>'
B=bg('#5468ea','#1d2678')
V['1']=B+ring(172,(6,84),(6,84),['#fff','#93a7ff'],[1,1],.035)
V['2']=B+ring(172,(6,96),(6,44),['#fff','#93a7ff'],[1,1],.035)
V['3']=B+ring(172,(6,84),(6,26),['#fff','#fff'],[1,1],.035)
V['4']=B+ring(168,(10,100),(10,100),['#fff','#93a7ff'],[1,.95],.05)
V['5']=B+ring(172,(4,60),(4,60),['#fff','#93a7ff'],[1,1],.03)+'<circle cx="256" cy="256" r="26" fill="#ffc65c"/>'
V['6']=bg('#ffffff','#e4e9ff')+ring(172,(6,84),(6,84),['#3246c4','#8fa3ff'],[1,1],.035)
open('l.html','w').write('<body style="margin:0;background:#e9ebf3;display:grid;grid-template-columns:repeat(6,1fr);gap:20px;padding:20px;width:1500px">'+''.join(f'<div><svg viewBox="0 0 512 512" width="230">{v.replace("url(#b)","url(#b"+k+")").replace(chr(34)+"b"+chr(34),chr(34)+"b"+k+chr(34))}</svg><br><svg viewBox="0 0 512 512" width="48">{v.replace("url(#b)","url(#b"+k+")")}</svg> {k}</div>' for k,v in V.items())+'</body>')
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();g=await b.new_page(viewport={'width':1540,'height':340});await g.goto('file:///home/claude/logo/l.html');await g.screenshot(path='l.png')
asyncio.run(m())
