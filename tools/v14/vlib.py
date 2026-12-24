import json,re,subprocess
A='/home/claude/app'
def loadv(a=A):
    V={};X={}
    for i in range(1,47):
        s=open(f'{a}/vb/{i}.js').read()
        m=re.match(r"\(window\.VBD\?\?=\{\}\)\[(\d+)\]=(.*?);?\s*((?:\(window\.XYV.*)?)$",s,re.S)
        b=s[s.index(']=')+2:];d,e=json.JSONDecoder().raw_decode(b);V[i-1]=d;X[i-1]=b[e:]
    return V,X
def savev(V,X,a=A):
    for t in V:open(f'{a}/vb/{t+1}.js','w').write(f'(window.VBD??={{}})[{t}]='+json.dumps(V[t],ensure_ascii=False,separators=(',',':'))+X[t])
