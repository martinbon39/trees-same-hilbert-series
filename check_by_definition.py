"""Checks from the definitions, in the full edge algebra. Independent of verify.py.

A branch is a list of parents, vertex 0 being the root (parent -1). Bit masks are
square-free monomials; the highest bit is the edge from the root to the host.
"""
from itertools import product
from math import gcd

def insert(basis,v):
    while v:
        i=min(v)
        if i not in basis:
            basis[i]=v
            return v
        w=basis[i]
        a,b=w[i],v[i]
        u={j:a*v.get(j,0)-b*w.get(j,0) for j in v.keys()|w.keys()}
        d=gcd(*u.values())
        v={j:c//d for j,c in u.items() if c}
    return None

def multiply(v,w):
    out={}
    for i,a in v.items():
        for j,b in w.items():
            if not i&j:
                out[i+j]=out.get(i+j,0)+a*b
    return {i:a for i,a in out.items() if a}

def generators(parents,power,extra):
    n=len(parents)
    gens=[]
    for i in range(n):
        x={1<<(n-1-i):1}
        x.update({1<<(n-1-j):-1 for j,p in enumerate(parents) if p==i})
        y=x
        for _ in range(power-1):
            y=multiply(y,x)
        g=x|y
        if extra:
            g.update({i:extra*c for i,c in multiply(x,y).items()})
        gens.append(g)
    return gens

def states(parents,power,extra):
    n=len(parents)
    edge=1<<(n-1)
    gens=generators(parents,power,extra)
    P={}
    Q=[]
    R=[]
    words=[{0:1}]
    for degree in range(n+1):
        fresh=[]
        for w in words:
            v=insert(P,w)
            if v:
                fresh.append(v)
                if min(v)<edge:
                    Q.append((degree,{i:c for i,c in v.items() if i<edge}))
                else:
                    R.append((degree,{i-edge:c for i,c in v.items()}))
        if len(P)==2*edge:
            break
        words=(multiply(v,g) for v in fresh for g in gens)
    assert len(Q)==len(R)==edge
    table=[]
    for p in range(n+1):
        basis={}
        for i,v in Q:
            if i<=p:
                insert(basis,v)
        row=[]
        for q in range(n+1):
            row.append(sum(insert(basis,v) is None for i,v in R if i==q))
        table.append(row)
    return table

def series(parents,power):
    """Hilbert series of the branch attached to a one-vertex host, for f=u+u^power."""
    n=len(parents)
    gens=generators(parents,power,0)+[{1<<(n-1):-1}]
    basis={}
    out=[]
    fresh=[{0:1}]
    insert(basis,fresh[0])
    while fresh:
        out.append(len(fresh))
        if len(basis)==2**n:
            break
        words=(multiply(v,g) for v in fresh for g in gens)
        fresh=[v for v in (insert(basis,w) for w in words) if v]
    assert len(basis)==2**n
    return out

def scores(parents,k):
    n=len(parents)
    need=set()
    free=set()
    for orientation in product(range(3),repeat=n):
        s=[0]*n
        for i,d in enumerate(orientation):
            if d==1:
                s[i]+=1
            if d==2 and i:
                s[parents[i]]+=1
        if all(v%k==0 for v in s):
            (need if orientation[0]==1 else free).add(tuple(s))
    return [[sum(sum(s)==k*d for s in group) for d in range(n//k+1)]
            for group in (free,need-free)]

if __name__=='__main__':
    A=[-1,0,1]
    F=[-1,0,0]
    B=[-1,0,1,1,0,4,5,4,7,7]
    C=[-1,0,1,1,3,0,5,5,7,7]
    for x,y,p,r in [(A,F,2,0),(A,F,2,2),(B,C,3,0)]:
        a,b=states(x,p,r),states(y,p,r)
        assert a==b
        print("power",p,"extra cubic",r,"joint dimensions agree, final rank",sum(a[-1]))
    for k in (2,3):
        a,b=scores(B,k),scores(C,k)
        assert a==b
        print('order',k,'free and required',a)
    for name,x,y,p,expected in [
            ("A, A'",A,F,3,([1,3,3,1],[1,4,3])),
            ("B, B'",B,C,2,([1,11,59,198,404,351],[1,11,59,197,405,351]))]:
        a,b=series(x,p),series(y,p)
        assert (a,b)==expected
        print(name,'on a one-vertex host, f=u+u^%d:'%p,a,b)
    print('CHECK BY DEFINITION OK')
