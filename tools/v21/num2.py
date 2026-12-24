# 숫자 답과 보기 숫자를 식으로 다시 계산: 풀이에 적힌 식들이 스스로 맞는지
import json,re,sys
sys.path.insert(0,'/home/claude/v15')
import lib
Q=[q for t in __import__('sys').modules['lib'].loadq().values() for q in t if '-B' not in q['id'] and q['t']!='essay']
sup=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-')
def ev(s):
    s=re.sub(r'10\^([−+-]?[\d.]+)',lambda m:'(10**(%s))'%m[1].replace('−','-'),s)
    s=re.sub(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)',lambda m:'(10**(%s))'%m[1].translate(sup),s)
    s=re.sub(r'(\d)²',r'\1**2',s).replace('×','*').replace('÷','/').replace('−','-').replace(',','')
    if not re.fullmatch(r'[\d.+*/() -]+',s) or not re.search(r'\d',s):return None
    try:return eval(s)
    except Exception:return None
n=b=0
for q in Q:
    for l in q['e']:
        P=[x.strip() for x in l.split('=')]
        for x,y in zip(P,P[1:]):
            x=re.split(r'[가-힣]|, ',x)[-1].strip();y0=y;y=re.match(r'[약 ]*([−\d.,]+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?)(%?)',y)
            if not y:continue
            if not re.search(r'[×÷+*/^⁻]|\d −',x):continue
            a,c=ev(x),ev(y[1].rstrip('.,'))
            if a is None or c is None:continue
            if y[2]:c/=100
            n+=1
            if abs(a-c)>max(abs(a)*.03,1e-12):b+=1;print(q['id'],x,'=',y0[:40],'→',a)
print(n,b)
for q in Q:
    if q['t']=='number' and re.search(r'\.|%',str(q['a'])+q.get('u','')):print(q['id'],q['q'][:150],'=',q['a'],q.get('u'),q.get('l'))
