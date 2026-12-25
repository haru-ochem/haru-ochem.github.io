import re,json,random,glob,os
S=dict(l.split('|',1) for l in open('/home/claude/v35/short.txt').read().strip().split('\n'))
new={}
for i,l in enumerate(open('/home/claude/v35/newq.txt').read().strip().split('\n')):
    x=l.split('|');u=int(x[0]);n=len(new.setdefault(u,[]))+1;o={'s':int(x[2]),'t':'choice' if x[3]=='c' else 'number','q':x[4],'ko':x[5]}
    if x[3]=='c':
        O=[y.split('=',2) if k else y.split('=',1) for k,y in enumerate(x[6:10])]
        # '=' 가 화학식(C=C)에도 쓰여서 우리말이 시작되는 곳으로 다시 자름
        O=[]
        for k,y in enumerate(x[6:10]):
            p=[m.start() for m in re.finditer('=',y)]
            if k==0:
                c=[i for i in p if i and re.search('[가-힣]',y[i+1:]) and not re.search('[가-힣]',y[:i])] or p;a=[(y[:i],y[i+1:]) for i in c];b=[z for z in a if not re.search('[가-힣]',z[0])]
                # 영어 = 우리말: 앞뒤가 같은 영문이거나 우리말로 시작하는 조각을 고름
                g=[z for z in b if z[0]==z[1]] or b;O.append([*max(g,key=lambda z:(z[0]==z[1],bool(re.search('[가-힣]',z[1][:14])),len(z[0]))),''])
            else:
                best=None
                for i in p:
                    for j in p:
                        if j<=i:continue
                        e,ko,w=y[:i],y[i+1:j],y[j+1:]
                        if re.search('[가-힣]',e) or not re.search('[가-힣]',w):continue
                        sc=(e.lower()==ko.lower())*5+bool(re.search('[가-힣]',ko))*3+(ko.count('(')==ko.count(')'))+bool(re.search(r'[.]$',w))-(e.endswith((' C','C'))and y[i+1:i+2] in 'CO')*4-(ko.endswith('C') and y[j+1:j+2] in 'CO')*4-(ko.startswith(('C ','O ','C 결','O의','C의')))*2
                        if best is None or sc>best[0]:best=(sc,[e,ko,w])
                O.append(best[1])
        r=random.Random(x[4]);k=r.randrange(4);a=O.pop(0);r.shuffle(O);O.insert(k,a);o.update(o=O,a=k);h,e=x[10],x[11]
    else:o.update(a=float(x[6]) if '.' in x[6] else int(x[6]),u=x[7]);h,e=x[8],x[9]
    o.update(h=h,e=e.split(';'),id=f'{u}-N35-{n}',c=int(x[1]),v=[],k='');new[u].append(o)
if __name__=='__main__':
    c=mv=0
    for t in range(1,56):
        p=f'/home/claude/app/qb/{t}.js';s=open(f'/home/claude/app_v34_backup/qb/{t}.js').read();i=s.index('[{');j=s.rindex('}]')+2;L=json.loads(s[i:j])
        for o in L:
            if o['id'] in S and o['t']=='choice':o['o'][o['a']][0]=S[o['id']];c+=1
            # 응용 단계에 몰린 문제 가운데 개념 하나로 한두 걸음에 풀리는 고르기는 정의에 맞는 앞 단계로
            if o['s']==4 and o['t']=='choice' and not o.get('rx') and '-T' not in o['id'] and len(o.get('v') or [])<=1 and len(o['e'])<=2:
                n=len(' '.join(o['e']));o['s']=2 if len(o['e'])==1 or n<70 else 3;o['s0']=4;mv+=1
        L+=new.get(t,[]);open(p,'w').write(s[:i]+json.dumps(L,ensure_ascii=False,separators=(',',':'))+s[j:])
    print('보기 고침',c,'단계 옮김',mv,'새 문제',sum(map(len,new.values())))
