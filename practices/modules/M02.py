"""Degree-preserving graph switches and finite adjacency spectral checks."""
import math, random

def eig(a):
    a=[r[:] for r in a]; n=len(a)
    for _ in range(100*n*n):
        p,q=max(((i,j) for i in range(n) for j in range(i+1,n)),key=lambda z:abs(a[z[0]][z[1]]))
        if abs(a[p][q])<1e-11: break
        ang=.5*math.atan2(2*a[p][q],a[q][q]-a[p][p]); c=math.cos(ang); s=math.sin(ang)
        ap,aq,apq=a[p][p],a[q][q],a[p][q]
        for k in range(n):
            if k not in (p,q):
                x,y=a[k][p],a[k][q]; a[k][p]=a[p][k]=c*x-s*y; a[k][q]=a[q][k]=s*x+c*y
        a[p][p]=c*c*ap-2*c*s*apq+s*s*aq; a[q][q]=s*s*ap+2*c*s*apq+c*c*aq; a[p][q]=a[q][p]=0
    return sorted((a[i][i] for i in range(n)),reverse=True)

def run(seed=20261122):
    rng=random.Random(seed); n=24; d=3
    edges={tuple(sorted((i,(i+1)%n))) for i in range(n)}|{(i,i+n//2) for i in range(n//2)}
    accepted=0
    for _ in range(500):
        a,b=rng.sample(sorted(edges),2); u,v=a; x,y=b
        if rng.random()<.5:x,y=y,x
        new={tuple(sorted((u,x))),tuple(sorted((v,y)))}
        if len({u,v,x,y})==4 and not new&edges:
            edges.difference_update((a,b)); edges.update(new); accepted+=1
    mat=[[0.0]*n for _ in range(n)]; deg=[0]*n
    for i,j in edges:mat[i][j]=mat[j][i]=1/math.sqrt(d-1); deg[i]+=1;deg[j]+=1
    vals=eig(mat)
    return dict(parameters=dict(seed=seed,n=n,d=d,switches=500),metrics=dict(accepted=accepted,eigenvalues=vals,second_moment=sum(x*x for x in vals)/n,finite_ramanujan=max(abs(x) for x in vals[1:])<=2),checks={'regular':all(x==d for x in deg),'top_eigenvalue':abs(vals[0]-d/math.sqrt(d-1))<1e-8,'trace_zero':abs(sum(vals))<1e-8,'trace_square':abs(sum(x*x for x in vals)-n*d/(d-1))<1e-7},limitations='One small switched graph; mixing and uniform sampling not certified. No Tracy–Widom convergence or 69% frequency inference.')
