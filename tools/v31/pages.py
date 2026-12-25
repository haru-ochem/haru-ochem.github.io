# 전공책 문제 번호마다 인쇄된 쪽수 찾기 (McMurry 10판 PDF의 글자 자료에서 번호만 셈)
import re,json,subprocess,collections
P=open('/home/claude/mcm/t.txt',errors='replace').read().split('\f')
pr={}   # 쪽 → (장, 인쇄된 쪽수)
for i,p in enumerate(P):
    h=p.split('\n')[0]
    m=re.match(r'^(\d+)\s{2,}(\d+) • ',h)
    if m:pr[i]=(int(m[2]),int(m[1]));continue
    m=re.match(r'^\s+(\d+)(?:\.\d+)? • .*?\s(\d+)\s*$',h)
    if m:pr[i]=(int(m[1]),int(m[2]))
off=collections.Counter(i-v[1] for i,v in pr.items());print('쪽 차이',off.most_common(5),len(pr))
O=off.most_common(1)[0][0]
bad=[(i,v) for i,v in pr.items() if i-v[1]!=O];print('어긋난 머리글',bad[:10])
ch={i:v[0] for i,v in pr.items() if i-v[1]==O}
last=0;C={}
starts={}
for i in sorted(ch):starts.setdefault(ch[i],i)
print(starts)
B=[(c,starts[c]) for c in sorted(starts) if c<=31];end=max(i for i in ch if ch[i]==31)
rng={c:(s-1,(B[k+1][1]-1 if k+1<len(B) else end+1)) for k,(c,s) in enumerate(B)}
R={}
for c,(a,b) in rng.items():
    L=[]
    for i in range(a,b+1):
        for j,l in enumerate(P[i].split('\n')):
            m=re.match(r'^\s{0,14}(?:(PROBLEM)\s+)?'+str(c)+r'-(\d{1,3})(?=\s|$)',l)
            if m:L.append((int(m[2]),i,j))
    # 번호가 책 순서대로 커지는 가장 긴 줄만 남김
    n=len(L);best=[1]*n;pv=[-1]*n
    for x in range(n):
        for y in range(x):
            if L[y][0]<L[x][0] and best[y]+1>best[x]:best[x]=best[y]+1;pv[x]=y
    x=max(range(n),key=lambda z:best[z]);S=[]
    while x>=0:S.append(L[x]);x=pv[x]
    S=S[::-1];R[c]={k:i-O for k,i,_ in S};mx=S[-1][0];miss=[k for k in range(1,mx+1) if k not in R[c]]
    print(c,'쪽',a-O,b-O,'후보',n,'찾음',len(S),'끝번호',mx,'빠짐',miss,'줄에서 밀림',[(k,i-O) for k,i,_ in L if (k,i,_) not in S][:8])
json.dump(R,open('/home/claude/mcm/pages.json','w'))
