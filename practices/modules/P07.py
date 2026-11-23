"""QWZ band topology benchmark; not a fractional many-body graphene simulation."""
import math, cmath

def chern(m,n):
    def state(i,j):
        x=2*math.pi*(i+.17)/n;y=2*math.pi*(j+.31)/n
        a,b,c=math.sin(x),math.sin(y),m+math.cos(x)+math.cos(y)
        r=math.sqrt(a*a+b*b+c*c);v=(-a+1j*b,c+r)
        norm=math.sqrt(sum(abs(z)**2 for z in v));return tuple(z/norm for z in v)
    def link(a,b):
        z=sum(x.conjugate()*y for x,y in zip(a,b));return z/abs(z)
    v=[[state(i,j) for j in range(n)] for i in range(n)]
    return sum(cmath.phase(link(v[i][j],v[(i+1)%n][j])*link(v[(i+1)%n][j],v[(i+1)%n][(j+1)%n])/link(v[i][(j+1)%n],v[(i+1)%n][(j+1)%n])/link(v[i][j],v[i][(j+1)%n])) for i in range(n) for j in range(n))/(2*math.pi)

def run(seed=20261122):
    a,b,c=chern(-1,18),chern(-1,36),chern(3,36)
    return {'parameters':{'seed':seed,'m_topological':-1,'m_trivial':3,'grids':[18,36]},'metrics':{'chern_coarse':a,'chern_fine':b,'chern_trivial':c},'checks':{'nontrivial_integer':abs(abs(b)-1)<1e-9,'trivial_integer':abs(c)<1e-9,'mesh_agreement':abs(a-b)<1e-9},'limitations':'非交互作用兩能帶 QWZ 模型；只驗證離散 Berry 曲率與整數 Chern，未計算 R5G、分數霍爾態或非阿貝爾統計。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
