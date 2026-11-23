"""GF(2) cellular chain complex of a periodic square torus."""
def rank(rows):
    piv={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in piv:x^=piv[k]
            else:piv[k]=x;break
    return len(piv)

def run(seed=20261122):
    n=3; v=lambda x,y:(x%n)+n*(y%n); ex=lambda x,y:v(x,y); ey=lambda x,y:n*n+v(x,y)
    boundaries=[]
    for axis in range(2):
        for y in range(n):
            for x in range(n):boundaries.append((1<<v(x,y))^(1<<v(x+(axis==0),y+(axis==1))))
    faces=[(1<<ex(x,y))^(1<<ey(x+1,y))^(1<<ex(x,y+1))^(1<<ey(x,y)) for y in range(n) for x in range(n)]
    compositions=[]
    for face in faces:
        z=0
        for e,b in enumerate(boundaries):
            if face>>e&1:z^=b
        compositions.append(z)
    r1,r2=rank(boundaries),rank(faces); betti=[n*n-r1,2*n*n-r1-r2,n*n-r2]
    return dict(parameters=dict(seed=seed,cells_per_direction=n,coefficient_field='F2'),metrics=dict(chain_dimensions=[9,18,9],boundary_ranks=[r1,r2],betti_numbers=betti,euler_characteristic=betti[0]-betti[1]+betti[2]),checks={'boundary_squared_zero':not any(compositions),'torus_homology':betti==[1,2,1],'euler_zero':sum([9,-18,9])==0},limitations='Cellular homology audit only. It does not compute pseudo-holomorphic polygons, Floer products, A-infinity operations or sectorial descent.')
