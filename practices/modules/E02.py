"""Two-subfault slip inversion and regularization/resolution audit."""
import math,random

def solve(g,y,ridge=0):
    a=sum(r[0]**2 for r in g)+ridge;b=sum(r[0]*r[1] for r in g);d=sum(r[1]**2 for r in g)+ridge
    u=sum(r[0]*z for r,z in zip(g,y));v=sum(r[1]*z for r,z in zip(g,y));det=a*d-b*b
    return [(d*u-b*v)/det,(a*v-b*u)/det],det

def run(seed=20261122):
    rng=random.Random(seed);g=[[1,0],[0,1],[1,.2],[.2,1],[.7,.3],[.3,.7]];truth=[2.,4.];y=[sum(a*b for a,b in zip(r,truth)) for r in g]
    exact,det=solve(g,y);noisy=[z+rng.gauss(0,.02) for z in y];fit,_=solve(g,noisy)
    poor=[[1,1+i*.001] for i in range(6)];_,poordet=solve(poor,[sum(a*b for a,b in zip(r,truth)) for r in poor])
    residual=math.sqrt(sum((sum(a*b for a,b in zip(r,fit))-z)**2 for r,z in zip(g,noisy))/len(g))
    return {'parameters':{'seed':seed,'subfaults':2,'observations':6,'synthetic_noise_m':.02},'metrics':{'slip_m':fit,'noise_free_error':max(abs(a-b) for a,b in zip(exact,truth)),'residual_rmse_m':residual,'normal_matrix_determinant':det,'poor_geometry_determinant':poordet},'checks':{'noise_free_recovery':max(abs(a-b) for a,b in zip(exact,truth))<1e-12,'noisy_recovery':max(abs(a-b) for a,b in zip(fit,truth))<.1,'geometry_controls_resolution':poordet<det/1000,'residual_consistent':residual<.06},'limitations':'兩子斷層線性靜態滑移合成反演，Green 函數為教學指定；沒有真實地震波、破裂速度或動態應力，不能驗證土耳其超剪切觸發結論。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
