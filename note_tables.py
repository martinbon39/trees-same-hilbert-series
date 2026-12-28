"""Tables and closed series of note.tex, from the local rules in verify.py.

Printed rules have keys (relative degree, gap). F and C stand for A' and B'.
"""
from collections import Counter
from verify import L,P,A,F,B,C,rule,states,scores

def closing(s,r):
    out=Counter()
    for (p,g),m in s.items():
        for (q,h),n in r.items():
            out[p+q]+=m*n
            out[p+q+min(g,h)]+=m*n
    return [out[i] for i in range(max(out)+1)]

def spine(left,right,m):
    """The tree cut at its first spine edge, as two branches."""
    end=right
    for _ in range(m-1):
        end=(end,)
    return left,end

def profile(left,right,m):
    x,y=spine(left,right,m)
    out={(a,b):closing(states(x,a,b),states(y,a,b)) for a,b in [(0,0),(0,1),(1,2),(1,0)]}
    for k in (2,3):
        s=scores((*x,y),k)
        out[k]=[sum(c for (w,uses),c in s.items() if w==i and not uses)
                for i in range(max(w for w,_ in s)+1)]
        while not out[k][-1]:
            out[k].pop()
    return out

def show(s):
    return {g:[s[i,g] for i in range(max(p for p,h in s if h==g)+1)]
            for g in sorted({h for _,h in s})}

def difference(s,r):
    return {k:s[k]-r[k] for k in s|r if s[k]!=r[k]}

def scaled(s):
    out=Counter()
    for (p,g),m in s.items():
        out[p,g]+=m
        out[p+1,g]+=m
    return out

if __name__=='__main__':
    # Table 8 and Proposition 6.16 of arXiv:2610.38469v1 for the pair T3.
    path3=((L,),)
    a=profile((L,L),(path3,(L,L)),1)
    b=profile((path3,L),(L,(L,L)),1)
    assert a==b
    print('T3',a)
    assert a[2]==[1,5,9,7,2] and a[3]==[1,3,1]

    for beta in (0,1,-3,5):
        M,K=states(F,0,beta),states((L,F),0,beta)
        assert states(P,0,beta)==scaled(states(L,0,beta))
        assert states((L,P),0,beta)==scaled(M)
        assert states((P,F),0,beta)==scaled(K)
        assert states(B,0,beta)==states(C,0,beta)
    for beta in (0,1,2,-3):
        assert states(A,1,beta)==states(F,1,beta)=={(0,2):1,(1,1):3}

    # Neither pair is interchangeable for every f: a one-vertex host separates it.
    host=states(L,0,0)
    assert host=={(0,1):1}
    a,b=states(A,0,1),states(F,0,1)
    assert (closing(a,host),closing(b,host))==([1,3,3,1],[1,4,3])
    a,b=states(B,1,0),states(C,1,0)
    assert difference(a,b)=={(3,0):4,(4,0):3,(2,1):1,(3,1):-7,(2,2):5,(2,3):-6}
    print("S(B)-S(B') for u+u^2",difference(a,b))
    a,b=closing(a,host),closing(b,host)
    assert (a,b)==([1,11,59,198,404,351],[1,11,59,197,405,351])
    print("closed against one vertex",a,b)

    # The rules displayed in the note.
    assert rule((-1,),0,1)=={(-1,1):1,(0,1):1}
    assert rule((1,),0,1)=={(0,1):1,(1,1):1}
    assert rule((3,),0,1)=={(0,3):1,(1,1):1}
    for g in (-1,1,3):
        d=rule((g,),0,1)
        assert rule((-1,g),0,1)==d+Counter({(p-1,h):m for (p,h),m in d.items()})
    assert rule((1,1),0,1)=={(2,-1):1,(1,1):2,(0,3):1}
    assert rule((1,3),0,1)=={(0,3):1,(1,3):1,(1,1):1,(2,1):1}
    assert rule((3,3),0,1)=={(0,3):1,(1,3):1,(2,1):1,(3,1):1}
    print('local cubic rules')
    for g in (-1,1,3):
        print('D',g,dict(rule((g,),0,1)))
        for h in (-1,1,3):
            if g<=h: print('H',g,h,dict(rule((g,h),0,1)))
    for name,x in [('P',P),("A'",F),('A',A),('(L,P)',(L,P)),("(L,A')",(L,F)),("(P,A')",(P,F)),('B',B),("B'",C)]:
        print(name,show(states(x,0,1)),'k=2',dict(scores(x,2)),'k=3',dict(scores(x,3)))
    for m in range(1,6):
        t,u=profile((A,B),(F,C),m),profile((A,C),(F,B),m)
        assert t==u
        assert all(sum(t[c])==2**(m+26) for c in t if isinstance(c,tuple))
        if m==1:
            for c,v in t.items(): print('28 vertices',c,v)
    print('NOTE TABLES OK')
