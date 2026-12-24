p='/home/claude/app/index.html';s=open(p).read();c=open('/home/claude/v10/new/v10.css').read()
i=s.find('\n/* ───── 버전 10');s=(s[:i]+c+s[s.index('</style></head>'):]) if i>0 else s
open(p,'w').write(s)
