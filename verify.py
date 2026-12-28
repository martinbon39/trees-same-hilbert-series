"""State sums and score pairs of the branches, from the local rules.

A branch is a nested tuple of its children. F and C stand for A' and B' of the note.
"""
from collections import Counter
from itertools import product
from functools import cache

L=()
P=(L,)
A=(P,)
F=(L,L)
B=(F,(P,F))
C=((L,P),(L,F))

@cache
def rule(gaps,a,b):
    n=1<<len(gaps)
    def mul(v,w):
        u=[0]*(2*n)
        for i,x in enumerate(v):
            for j,y in enumerate(w):
                if not i&j:
                    u[i|j]+=x*y
        return u
    x=[int(i==n)-int(0<i<n and not i&(i-1)) for i in range(2*n)]
    y=[p+a*q+b*r for p,q,r in zip(x,mul(x,x),mul(x,mul(x,x)))]
    cols=[]
    for i in range(n):
        v=[int(j==i) for j in range(2*n)]
        d=sum(g for j,g in enumerate(gaps) if i>>j&1)
        for k in range(len(gaps)+2):
            cols.append((d+k,v))
            v=mul(v,y)
    def rank(rows):
        pivots={}
        for v in rows:
            for j in range(len(v)):
                if v[j]:
                    if j not in pivots:
                        pivots[j]=v
                        break
                    w=pivots[j]
                    v=[w[j]*r-v[j]*s for r,s in zip(v,w)]
        return len(pivots)
    D=Counter()
    out=Counter()
    for i in range(min(cols)[0],max(cols)[0]+1):
        Z=[[0]*n+v[:n] for d,v in cols if d<=i]
        for j in range(min(cols)[0],max(cols)[0]+1):
            Q=[v for d,v in cols if d<=j]
            D[i,j]=rank(Z)+rank(Q)-rank(Z+Q)
            m=D[i,j]-D[i-1,j]-D[i,j-1]+D[i-1,j-1]
            assert m>=0
            if m:
                out[i,j-i]=m
    assert out.total()==n
    return out

def states(tree,a,b):
    out=Counter()
    for inputs in product(*(states(child,a,b).items() for child in tree)):
        shift=0
        count=1
        gaps=[]
        for (p,g),m in inputs:
            shift+=p
            gaps.append(g)
            count*=m
        for (p,g),m in rule(tuple(gaps),a,b).items():
            out[p+shift,g]+=count*m
    return out

def scores(tree,k):
    out=Counter()
    for inputs in product(*(scores(child,k).items() for child in tree)):
        count=1
        weight=available=0
        for (w,uses),m in inputs:
            weight+=w
            available+=1-uses
            count*=m
        out[weight,0]+=count
        if available+1>=k:
            out[weight+1,int(available<k)]+=count
    return out

if __name__=='__main__':
    for x,y,a,b in [(A,F,1,0),(A,F,1,2),(B,C,0,1)]:
        data=states(x,a,b)
        assert data==states(y,a,b)
        print((a,b),'states',data.total(),'by gap',
              {g:[data[i,g] for i in range(max(p for p,h in data if h==g)+1)]
               for g in sorted({h for p,h in data})})
    for k in (2,3):
        data=scores(B,k)
        assert data==scores(C,k)
        print('order',k,'distinct rooted scores',data.total())
    print('VERIFY OK')
