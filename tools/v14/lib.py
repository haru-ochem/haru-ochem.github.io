import json,subprocess,re,sys,glob,os
from collections import Counter,defaultdict
A='/home/claude/app'
def loadq(a=A,d='qb',v='QBD'):
    js="global.window={};const fs=require('fs');for(let i=1;i<=46;i++)eval(fs.readFileSync('%s/%s/'+i+'.js','utf8'));process.stdout.write(JSON.stringify(window.%s))"%(a,d,v)
    return {int(k):v for k,v in json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout).items()}
def saveq(Q,a=A):
    for t in Q:open(f'{a}/qb/{t+1}.js','w').write('(window.QBD??={})['+str(t)+']='+json.dumps(Q[t],ensure_ascii=False,separators=(',',':'))+';')
def idx(Q):return {o['id']:o for t in Q for o in Q[t]}
