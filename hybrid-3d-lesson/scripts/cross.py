"""A four-edge geometric illustration. +Y is up. No dependencies."""
def turn(v,axis):
    # Right-handed quarter turn around a positive coordinate axis.
    x,y,z=v
    return ((x,-z,y),(z,y,-x),(-y,x,z))[axis]
def move(edges,axis,side,n):
    for key,triple in list(edges.items()):
        if triple[0][axis]!=side: continue
        for _ in range(n%4):
            triple=tuple(turn(v,axis) for v in triple)
        edges[key]=triple
def valid(edges):
    return all(p==(k[0],-1,k[2]) and w==(0,-1,0) and s==k
               for k,(p,w,s) in edges.items())
def example():
    sides=[(1,0,0),(0,0,1),(-1,0,0),(0,0,-1)]
    edges={k:((k[0],1,k[2]),(0,1,0),k) for k in sides}
    move(edges,1,1,1)
    wrong=edges.copy()
    for k in sides:
        a=0 if k[0] else 2
        move(wrong,a,k[a],2)
    assert all(w==(0,-1,0) for _,w,_ in wrong.values()) and not valid(wrong)
    for k in sides:
        for _ in range(4):
            if edges[k][2]==k: break
            move(edges,1,1,1)
        assert edges[k][2]==k
        a=0 if k[0] else 2
        move(edges,a,k[a],2)
    assert valid(edges)
    print('PASS: white alone is insufficient. All four side colors now match.')
if __name__=='__main__':example()
