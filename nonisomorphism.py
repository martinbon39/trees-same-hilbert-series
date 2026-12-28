"""T_m and U_m are not isomorphic for m<=50; the words of Theorem 2 are counted for r<=6."""
from itertools import product
import networkx as nx
def add(G,v,T):
    w=len(G)
    G.add_edge(v,w)
    for t in T:add(G,w,t)
def pair(m,b):
    G=nx.path_graph(m+1)
    L=()
    P=(L,)
    A=(P,)
    F=(L,L)
    B=(F,(P,F))
    C=((L,P),(L,F))
    for v,s,t in [(0,A,[B,C][b]),(m,F,[C,B][b])]:
        add(G,v,s)
        add(G,v,t)
    return G
def canon(G):
    def rooted(v,p):
        return '('+''.join(sorted(rooted(w,v) for w in G[v] if w!=p))+')'
    return min(rooted(v,None) for v in nx.center(G))
for m in range(1,51):
    assert not nx.is_isomorphic(pair(m,0),pair(m,1))
print('nonisomorphic pairs at orders 28..77')
for r in range(2,7):
    shapes=set()
    for word in product((0,1),repeat=r):
        G=nx.path_graph(r)
        for i,b in enumerate(word):
            j=len(G)
            G=nx.disjoint_union(G,pair(2,b))
            G.add_edge(i,j+1)
        assert nx.is_tree(G) and len(G)==30*r and max(dict(G.degree()).values())==3
        shapes.add(canon(G))
    assert len(shapes)==(2**r+2**((r+1)//2))//2
    print(len(G),'vertices',len(shapes),'classes')
print('NONISOMORPHISM OK')
