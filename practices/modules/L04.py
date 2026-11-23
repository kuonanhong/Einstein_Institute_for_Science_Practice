"""Climate-velocity units, lapse-rate fitting and delta uncertainty."""
import math, random

def run(seed=20261122):
    rng=random.Random(seed)
    def slope(x,y):
        xm=sum(x)/len(x); ym=sum(y)/len(y); ss=sum((v-xm)**2 for v in x)
        b=sum((v-xm)*(w-ym) for v,w in zip(x,y))/ss; a=ym-b*xm
        se=math.sqrt(sum((w-a-b*v)**2 for v,w in zip(x,y))/(len(x)-2)/ss)
        return b,se
    z=[i*100 for i in range(31)]
    temperatures=[20-.004*h+rng.gauss(0,.08) for h in z]
    years=list(range(50)); annual=[12+.03*y+rng.gauss(0,.04) for y in years]
    lapse,sl=slope(z,temperatures); warming,sw=slope(years,annual)
    velocity=warming/-lapse
    se=math.sqrt((sw/lapse)**2+(warming*sl/lapse**2)**2)
    constant_velocity=warming/.0065
    return {'parameters':{'seed':seed,'true_lapse_C_per_m':-.004,'true_warming_C_per_year':.03,'elevation_samples':len(z),'years':len(years)},
        'metrics':{'fitted_lapse_C_per_m':lapse,'fitted_warming_C_per_year':warming,'velocity_m_per_year':velocity,'velocity_standard_uncertainty':se,'fixed_lapse_velocity_m_per_year':constant_velocity,'species_tracking_ratio_example':4/velocity},
        'checks':{'lapse_recovery':abs(lapse+.004)<.0001,'warming_recovery':abs(warming-.03)<.002,'velocity_recovery':abs(velocity-7.5)<.5,'fixed_lapse_bias_visible':velocity>constant_velocity*1.4,'finite_positive_uncertainty':0<se<1},
        'limitations':'合成海拔溫度及年溫序列，忽略空間相關與降水；delta 法只在線性、非零遞減率附近有效。氣候等溫面速度不是物種遷移的因果預測，也未重現全球山區遙測研究。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
