"""Marcus inverted-region turnover and competing quenching benchmark."""
import math

def run(seed=20261122):
    lam,kbt=1.,.02585
    def rate(dg):return math.exp(-(dg+lam)**2/(4*lam*kbt))
    forces=[-i/100 for i in range(201)];rates=[rate(x) for x in forces]
    peak=forces[max(range(len(rates)),key=rates.__getitem__)]
    q=.01;normal=rate(-.5);inverted=rate(-1.8)
    y0=q/(q+normal);y1=q/(q+inverted)
    h=1e-5;slope=(math.log(rate(-1.5+h))-math.log(rate(-1.5-h)))/(2*h)
    analytic=-(-1.5+lam)/(2*lam*kbt)
    return {'parameters':{'seed':seed,'lambda_eV':lam,'kBT_eV':kbt,'quenching_relative_rate':q},'metrics':{'peak_driving_energy_eV':peak,'yield_normal':y0,'yield_inverted':y1,'slope_error':abs(slope-analytic)},'checks':{'barrierless_peak':abs(peak+lam)<1e-12,'inverted_decay_slows':inverted<normal,'productive_competition_improves':y1>y0,'analytic_log_slope':abs(slope-analytic)<1e-7},'limitations':'經典非絕熱 Marcus 與固定耦合模型；不是鈷配位化合物的實際壽命或合成收率，忽略高頻振動、溶劑及底物選擇性。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
