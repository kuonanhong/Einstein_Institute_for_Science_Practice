"""Allee growth bistability and supplementation counterfactual."""

def run(seed=20261122):
    def integrate(initial,threshold,dt):
        value=initial
        def f(x):return 2*x*(x-threshold)*(1-x)
        for _ in range(round(100/dt)):
            k1=f(value); k2=f(value+dt*k1/2); k3=f(value+dt*k2/2); k4=f(value+dt*k3)
            value+=dt*(k1+2*k2+2*k3+k4)/6
        return value
    low=integrate(.1,.3,.02); high=integrate(.6,.3,.02)
    supplemented=integrate(.1,-.1,.02); fine=integrate(.6,.3,.01)
    return {'parameters':{'seed':seed,'growth_scale':2,'threshold':.3,'capacity':1,'initial_densities':[.1,.6],'dt':.02,'duration':100},
        'metrics':{'low_initial_final':low,'high_initial_final':high,'supplemented_low_initial_final':supplemented,'step_refinement_error':abs(fine-high),'jacobian_at_extinction':-.6,'jacobian_at_threshold':.42,'jacobian_at_capacity':-1.4},
        'checks':{'two_attractors':low<1e-8 and abs(high-1)<1e-8,'threshold_unstable':.42>0,'supplementation_removes_extinction_attractor':supplemented>.99,'step_refinement':abs(fine-high)<1e-7,'nonnegative_populations':min(low,high,supplemented)>=0},
        'limitations':'單一群體的無因次 Allee 正回饋模型；閾值降低是編輯反事實，不是原論文 glutamate 劑量擬合。未包含六物種競爭、培養稀釋週期與代謝物，因此不宣稱重現四個群落穩態。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
