import pickle,re
Q=pickle.load(open('/tmp/Q.pkl','rb'))
gen=set('what is the major product of with and which a an in to for from does do why how many are when draw reaction this that by it its form forms formed give gives obtained using treated reacts undergoes main best final organic total different exist possible there on or be can than as if most more less one of these following compound molecule structure occurs happens treating reagent reagents used after under conditions following predominant name iupac correct called'.split())
T=[]
for u in Q.values():
    for q in u:
        k=frozenset(w for w in re.sub(r'[^a-z0-9α-ω,\-]',' ',q['q'].lower()).split() if w not in gen and len(w)>1)
        T.append((k,q))
n=0
for i in range(len(T)):
    for j in range(i+1,len(T)):
        A,B=T[i][0],T[j][0]
        if len(A)<3 or len(B)<3:continue
        if len(A^B)<=1 and len(A&B)>=3 and not {w for w in A^B if re.search(r'yl|ane|ene|ol$|one|al$|ic|not|\d',w)}:
            print(T[i][1]['id'],T[j][1]['id'],'|',T[i][1]['q'][:110],'|',T[j][1]['q'][:110]);n+=1
print(n)
