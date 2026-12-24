import json,re
n=0
for i in range(1,47):
    p=f'/home/claude/app/qb/{i}.js';t=open(p).read();j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
    for k,o in enumerate(D):
        a=json.dumps(o,ensure_ascii=False);b=re.sub(r'([A-Za-z][A-Za-z0-9,\-]{4,})\s?\(\1\)',r'\1',a)
        b=re.sub(r'요예요(?= ?\()','요',b);b=re.sub(r'(\d unpaired) e-',r'\1 electron',b)
        o=json.loads(b)
        if o['t']=='choice':
            for x in o['o']:
                if ' — ' in x[0]:x[0]=x[0].replace(' — ',', ')
            if o['id']=='18-33':print(json.dumps(o,ensure_ascii=False)[:700])
        if o!=D[k]:n+=1;D[k]=o
    open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
print(n)
