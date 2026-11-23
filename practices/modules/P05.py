"""Three-boson four-site Hubbard imaginary-time benchmark."""
import math

def occupations(n,L):
    if L==1:return [(n,)]
    return [(k,)+tail for k in range(n+1) for tail in occupations(n-k,L-1)]

def ground(U,basis):
    index={b:i for i,b in enumerate(basis)};n=len(basis);H=[[0.]*n for _ in range(n)]
    for j,b in enumerate(basis):
        H[j][j]=U*sum(k*(k-1) for k in b)/2
        for x in range(4):
            for y in [(x-1)%4,(x+1)%4]:
                if b[x]:
                    a=list(b);a[x]-=1;a[y]+=1;H[index[tuple(a)]][j]-=math.sqrt(b[x]*(b[y]+1))
    v=[1/math.sqrt(n)]*n;dt=.008
    for _ in range(2500):
        hv=[sum(H[i][j]*v[j] for j in range(n)) for i in range(n)];z=[v[i]-dt*hv[i] for i in range(n)];norm=math.sqrt(sum(x*x for x in z));v=[x/norm for x in z]
    hv=[sum(H[i][j]*v[j] for j in range(n)) for i in range(n)];E=sum(v[i]*hv[i] for i in range(n));res=math.sqrt(sum((hv[i]-E*v[i])**2 for i in range(n)))
    probs=[sum(v[j]**2 for j,b in enumerate(basis) if b[0]==k) for k in range(4)]
    triple=sum(v[j]**2*sum(k*(k-1)*(k-2) for k in b) for j,b in enumerate(basis))
    entropy=-sum(p*math.log(p) for p in probs if p>0)
    return dict(U=U,energy=E,residual=res,site_entropy=entropy,site_probabilities=probs,triple_factorial_moment=triple)

def run(seed=20261122):
    basis=occupations(3,4);rows=[ground(u,basis) for u in [0.,8.]]
    return dict(parameters=dict(seed=seed,particles=3,sites=4,flux=0,hopping=1),metrics=dict(basis_size=len(basis),results=rows),checks={'bosonic_dimension':len(basis)==math.comb(6,3),'free_ground_energy':abs(rows[0]['energy']+6)<1e-8,'eigen_residual':all(r['residual']<1e-6 for r in rows),'repulsion_suppresses_triples':rows[1]['triple_factorial_moment']<rows[0]['triple_factorial_moment'],'reduced_density_trace':all(abs(sum(r['site_probabilities'])-1)<1e-10 for r in rows)},limitations='Four-site zero-flux chain calibrates occupation factors and one-site entanglement. It does not prepare a Pfaffian state, match the 25-site experimental geometry, establish braiding or reproduce 93.9% overlap.')
