"""Linear nonreciprocal two-field mode with exact damped rotation control."""
import math

def run(seed=20261122):
    decay=.2; coupling=1.3; dt=.01; duration=5
    def f(a,b):return (-decay*a+coupling*b,-coupling*a-decay*b)
    a,b=1.,0.
    for _ in range(round(duration/dt)):
        u,v=f(a,b); u2,v2=f(a+dt*u/2,b+dt*v/2); u3,v3=f(a+dt*u2/2,b+dt*v2/2); u4,v4=f(a+dt*u3,b+dt*v3)
        a+=dt*(u+2*u2+2*u3+u4)/6; b+=dt*(v+2*v2+2*v3+v4)/6
    exact_a=math.exp(-decay*duration)*math.cos(coupling*duration)
    exact_b=-math.exp(-decay*duration)*math.sin(coupling*duration)
    # Reciprocal symmetric couplings have real eigenvalues, unlike this antisymmetric pair.
    reciprocal_eigenvalues=[-decay+coupling,-decay-coupling]
    return {'parameters':{'seed':seed,'wave_number':1,'diffusive_decay':decay,'antisymmetric_coupling':coupling,'dt':dt,'duration':duration},
        'metrics':{'mode_a':a,'mode_b':b,'exact_solution_error':math.hypot(a-exact_a,b-exact_b),'eigenvalue_real_part':-decay,'eigenvalue_imaginary_magnitude':coupling,'norm_squared':a*a+b*b,'predicted_norm_squared':math.exp(-2*decay*duration),'reciprocal_control_eigenvalues':reciprocal_eigenvalues},
        'checks':{'rk4_matches_exact':math.hypot(a-exact_a,b-exact_b)<1e-7,'damped_not_unstable':a*a+b*b<1,'norm_decay_identity':abs(a*a+b*b-math.exp(-2*decay*duration))<1e-7,'nonreciprocal_eigenvalues_complex':coupling>0,'reciprocal_control_has_growing_real_mode':max(reciprocal_eigenvalues)>0},
        'limitations':'兩物種密度擾動的單一線性 Fourier 模態；沒有自推進粒子、非線性飽和或有限波數不穩定性，所以不能生成或宣稱重現原文追逐條帶。非互易本身不保證成長，這組參數只是衰減振盪。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
