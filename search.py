"""Search for branches with equal local data, up to 18 vertices.

Polynomials in t are evaluated at t=2^32. The bits of a mask are the five kinds of f:
1 generic quadratic, 2 exceptional quadratic, 4 cubic, 8 order two, 16 order three.
A line "mask X Y" gives the first pair X, Y that agrees for all the kinds in the mask.
"""
t=1<<32

def quadratic(x,y,special):
    a,b,c,d=x
    if y is None:
        return t*b,2*a+t*(c+d),b+c,d
    e,f,g,h=y
    bf=b*f
    bg=b*g+c*f
    bh=b*h+d*f
    cg=c*g
    ch=c*h+d*g
    dh=d*h
    base=[2*t*(a*f+b*e),4*a*e+2*t*(a*(g+h)+(c+d)*e)+3*t*bf,
          2*(a*(f+g)+(b+c)*e)+bf,2*(a*h+d*e)]
    if special:
        return base[0]+t*t*bg,base[1]+2*t*t*cg,base[2]+(1+2*t)*bg+(1+t)*cg,0
    return (base[0]+t*t*(bg+bh+cg),
            base[1]+t*bg+t*t*(cg+2*ch+(1+t)*dh),
            base[2]+t*(bg+bh+cg),
            base[3]+bg+cg+(1+t)*(bh+ch+dh))

def cubic(x,y):
    a,b,c=x
    u=a+a//t
    if y is None:
        return 0,u+(1+t)*b+t*c,c
    d,e,f=y
    v=d+d//t
    return (t*t*b*e,u*v+u*((1+t)*e+t*f)+v*((1+t)*b+t*c)+2*t*b*e+
            (t+t*t)*(b*f+c*e)+t*t*(1+t)*c*f,
            u*f+v*c+b*e+(1+t)*(b*f+c*e+c*f))

def score(x,y,k):
    a,b=x
    c,d=y or (0,1)
    return (a+b)*(c+d)+(t*a*c if k==2 else 0),t*(a*d+b*c if k==2 else a*c)

leaf=((0,1,0,0),(0,1,0,0),(0,1,0),(1,0),(1,0))

def node(x,y=None):
    if y is None:
        y=(None,)*5
    return (quadratic(x[0],y[0],False),quadratic(x[1],y[1],True),
            cubic(x[2],y[2]),score(x[3],y[3],2),score(x[4],y[4],3))

def digits(x):
    p=[]
    while x:
        x,r=divmod(x,t)
        p.append(r)
    return p

def close(x):
    return [digits(2*a+(1+t)*(b+c+d)) for a,b,c,d in x[:2]]+[
        digits((1+t)*(x[2][0]//t+sum(x[2][1:]))),*[digits(a+b) for a,b in x[3:]]]

def control():
    f=node(leaf,leaf)
    for x in [node(node(node(f,f))),node(node(node(leaf,node(f,leaf))))]:
        assert close(x)==[[1,10,49,146,225,81],[1,10,48,138,234,81],[1,10,46,117,165,124,44,5],[1,5,9,7,2],[1,3,1]]
    print("T31 and T32 match Table 8 nonlinear rows and Proposition 6.16")

def scan():
    trees=[[],[('L',leaf)]]
    masks=set()
    for n in range(2,19):
        row=[('('+a+')',node(x)) for a,x in trees[-1]]
        for i in range(1,(n+1)//2):
            j=n-1-i
            for k,(a,x) in enumerate(trees[i]):
                for b,y in trees[j][k if i==j else 0:]:
                    row.append(('('+a+b+')',node(x,y)))
        trees.append(row)
        print(n,len(row))
        for mask in [31,3,1,2,4,8,16,7,24,28,27,11,19,5,6]:
            if mask in masks:continue
            seen={}
            for a,x in row:
                key=tuple(z for i,z in enumerate(x) if mask>>i&1)
                if key in seen:
                    masks.add(mask)
                    print(mask,seen[key],a)
                    if mask==31:return
                    break
                seen[key]=a

if __name__=='__main__':
    control()
    scan()
    print('SEARCH OK')
