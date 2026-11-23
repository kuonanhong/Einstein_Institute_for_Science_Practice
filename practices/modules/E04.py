"""Ocean heat-budget transport reconstruction with storage correction."""
import math

def run(seed=20261122):
    n=120;capacity=5.;dt=.1;heat=0.;records=[]
    for i in range(n):
        northward=1+.2*math.sin(2*math.pi*i/n);outflow=.4;loss=.5+.1*math.cos(2*math.pi*i/n)
        before=heat;heat+=dt*(northward-outflow-loss);storage=(heat-before)/dt
        inferred=outflow+loss+storage;naive=outflow+loss
        records.append((northward,inferred,naive,storage))
    error=math.sqrt(sum((a-b)**2 for a,b,_,_ in records)/n);naive=math.sqrt(sum((a-c)**2 for a,_,c,_ in records)/n)
    closure=abs(heat-dt*sum(d for *_,d in records))
    return {'parameters':{'seed':seed,'time_steps':n,'dt':dt,'heat_capacity':capacity,'units':'dimensionless flux and heat'},'metrics':{'reconstruction_rmse':error,'ignoring_storage_rmse':naive,'heat_budget_closure':closure,'final_temperature_anomaly':heat/capacity},'checks':{'budget_recovers_transport':error<1e-12,'storage_omission_detected':naive>.1,'integrated_conservation':closure<1e-12,'nonzero_storage':abs(heat)>.1},'limitations':'單箱合成海洋熱收支，沒有 CMIP6 或再分析，未由熱輸送轉成實際 Sv；只驗證儲熱項省略的偏差，不能判斷 AMOC 歷史趨勢或崩潰時間。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
