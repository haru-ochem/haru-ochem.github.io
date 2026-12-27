import asyncio,json,sys,re,http.server,threading
from playwright.async_api import async_playwright
import os
# 검사할 앱: OCHEM_APP으로 정하거나, 작업 폴더가 없으면 이 저장소의 앱
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));APP=os.environ.get('OCHEM_APP') or ('/home/claude/app' if os.path.exists('/home/claude/app/index.html') else REPO)
X=";window.__={...(typeof isoPad===`function`?{isoPad,isoAll,isoOf,isoNew,isoAt,isoPut,isoArom,aidOf,calcV,calcN,tallyPad,calcPad,isoLay}:{}),...(typeof matOf===`function`?{matOf}:{}),daily,memFit,memUp,away,errs,logErr,missCap,holdOf0:0,NMD,NMG,NMC,nmNew,nmGmix,nmDue,nmFirst,missPick,missQ,dueNow,capQ,capN,ppGo,onPaper,missRun,review,tidy,PMiss,pure,vsOf,bkRef,getVb,VBL,toV,VF,VCH,fresh,load,bookCh,famRows,startVar,setS:x=>{S=x},nmRun,nmChk,nmQ,nmMix,nmGo,nmOne,nmMiss,nmWrong,nmNext,nmSheet,again,nmFind0,nmX,unitTest,newTest,exam,newExam,weekly,partReview,resume,holdOf,seeLast,openInk,tabQuiz,factsOf,tabOpts,tbAsk,tabPick,tabNext,words,road,wordSet,wordParts,nextNode,wd2Done,pagesFor,lessons,step,place,get S(){return S},get G(){return G},get V(){return V},set S(x){S=x},set V(x){V=x},render,goBack,startAt,gapGo,nextCh,nowCh,gapL,minLeft,fresh,mix,clone,grade,play,puzzle,climb,partReview,toQ,getQb,steps,go,lesson,toCard,drill,leave,unlock,unitTest,mixUp,openCh,toChecks,pagesFor,lessons,lesKey,peek,notQ,ownQ,step,load,weekly,exam,bookQ,kindDrill,setPg,turn,lesEnd,refSheet,mig10,learned,cardSeen,startVar,varMix,famRun,open3,solve,devOn,devOff,devGo,devPick,devRec,devBack,sayGo,Say,KeyPage,devShift,devStart,joinRec,solids,pageSolids,getVb,famLoad,toV,varPick,famsOf,solidDrill,daily,blitz,bzEnd,memAll,memDue,memUp,recall,revCnt,streak,cardGet,cardOpen,sparkle,day,vGo,vPool,vPickU,vPickF,nextV,missAs,VF0,vfNow,get DEV(){return DEV},devN:k=>DEVK[k][2]()};}"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=APP,**k)
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path.startswith('/sw.js'):s.send_response(200);s.send_header('content-type','text/javascript');s.end_headers();s.wfile.write(b'')
        elif s.path.startswith('/app.js'):
            d=open(APP+'/app.js').read().rstrip();d=(d[:-1]+X).encode();s.send_response(200);s.send_header('content-type','text/javascript');s.end_headers();s.wfile.write(d)
        else:super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();URL=f'http://127.0.0.1:{srv.server_port}/index.html'
CHK='''()=>{const a=document.querySelector('#app'),m=a.querySelector('.mid'),r={};
const sy=m.scrollHeight-m.clientHeight,sx=m.scrollWidth-m.clientWidth;if(sy>1&&!m.querySelector('.sc,.ovf'))r.y=sy;if(sx>1)r.x=sx;
if(document.documentElement.scrollHeight>innerHeight+1)r.doc=document.documentElement.scrollHeight-innerHeight;
const small=[];for(const b of a.querySelectorAll('button')){const q=b.getBoundingClientRect();if(!q.width||b.closest('[inert]'))continue;if((q.height<44||q.width<28)&&!b.matches('.link,.key,.ico,.arc'))small.push((b.textContent||b.getAttribute('aria-label')||'').slice(0,14)+' '+Math.round(q.width)+'x'+Math.round(q.height))}if(small.length)r.small=small.slice(0,3);
const T=[...m.querySelectorAll('h1,h2,p,button,table,figure,.nav,.flow,.rx,.nm,li')].filter(e=>e.offsetParent&&!e.closest('svg,.stkb,.ovf>.nav,.mol'));const ov=[];
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const A=T[i],B=T[j];if(A.contains(B)||B.contains(A))continue;const p=A.getBoundingClientRect(),q=B.getBoundingClientRect();if(!p.width||!q.width)continue;const w=Math.min(p.right,q.right)-Math.max(p.left,q.left),h=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);if(w>3&&h>4){ov.push(A.className+':'+A.textContent.slice(0,12)+' / '+B.className+':'+B.textContent.slice(0,12));if(ov.length>1)break}if(ov.length>1)break}if(ov.length)r.over=ov;
const cut=[];for(const e of m.querySelectorAll('p,button,td,th,h1,figcaption,b,span')){if(e.scrollWidth>e.clientWidth+2&&!e.querySelector('.mk')&&e.clientWidth>0&&getComputedStyle(e).display!=='inline')cut.push(e.textContent.slice(0,20))}if(cut.length)r.cut=cut.slice(0,2);
const out=[];for(const s of m.querySelectorAll('svg')){const q=s.getBoundingClientRect();if(q.width&&(q.right>innerWidth+1||q.left<-1))out.push(1)}if(out.length)r.svg=out.length;
const w=document.createTreeWalker(a,4);let n;while(n=w.nextNode())if(/^(false|true|undefined|null|0)$/.test(n.data.trim())&&!n.parentElement.closest('table,.opts,button,.fig,input,svg,.sumr,.pbar'))r.stray=n.data+' '+n.parentElement.className;
return Object.keys(r).length?r:null}'''
async def open_(p,w=360,h=780,dark=False,state=None,**k):
    b=await getattr(p,os.environ.get('BROWSER_KIND','chromium')).launch();c=await b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark' if dark else 'light',device_scale_factor=k.get('dpr',2),reduced_motion=k.get('rm','reduce'))
    pg=await c.new_page();pg.errs=[];pg.on('pageerror',lambda e:'bad HTTP response code' in str(e) or pg.errs.append(str(e)[:300]+' '+(e.stack or '')[:300]));pg.on('console',lambda m:m.type=='error' and 'ERR_' not in m.text and pg.errs.append(m.text[:200]))
    await pg.route('**/cdn.jsdelivr.net/npm/pretendard@1.3.9/**',lambda r:r.fulfill(path='/home/claude/lib/node_modules/pretendard/'+r.request.url.split('pretendard@1.3.9/')[1]) if os.path.exists('/home/claude/lib/node_modules/pretendard') else r.abort())
    await pg.goto(URL);await pg.wait_for_timeout(400);await pg.add_style_tag(content='#note{display:none!important}');return b,pg
# 먼저 배우기 화면을 본 것으로 하기
NOL='''(()=>{for(const c in __.NMC)(__.G.nf??={})[c]=1;for(let k=0;k<23;k++)__.G.nf['r'+k]=1;for(const D of __.NMD)for(const x of D[7])__.G.nf['w'+x[1]]=1;/*noLearn*/})()'''
