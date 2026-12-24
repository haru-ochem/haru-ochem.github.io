p='/home/claude/app/index.html';s=open(p).read();c=open('/home/claude/v13/style.css').read()
i=s.index('<style>')+7;j=s.index('</style></head>');open(p,'w').write(s[:i]+'\n'+c+s[j:])
