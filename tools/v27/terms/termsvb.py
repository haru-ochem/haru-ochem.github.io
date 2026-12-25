import sys,os;sys.argv=['x']
exec(open('/home/claude/v27/terms.py').read().split("if __name__=='__main__'")[0])
VB=sorted(glob.glob('/home/claude/app_v26_backup/vb/*.js'))
import json
EXTRA=[]
if os.path.exists('/home/claude/v27/vbx.py'): exec(open('/home/claude/v27/vbx.py').read())
def allt(a,f):
    b=after(run(a,f),f)
    for x,y in EXTRA: b=re.sub(x,y,b)
    return b
if True:
    n=0
    for f in VB:
        g='vb/'+os.path.basename(f);a=open(f).read();b=allt(a,g);n+=a!=b;open('/home/claude/app/'+g,'w').write(b)
    print(n,'파일')
