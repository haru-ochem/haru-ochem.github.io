import json
def load(t):
    s=open(f'/home/claude/app/qb/{t}.js').read();i=s.index(']=')+2;return s[:i],json.loads(s[i:].rstrip().rstrip(';'))
def save(t,h,L):open(f'/home/claude/app/qb/{t}.js','w').write(h+json.dumps(L,ensure_ascii=False,separators=(',',':'))+';\n')
