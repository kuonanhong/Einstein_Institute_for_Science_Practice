"""Population AIPW identity with deliberately misspecified nuisances."""
def run(seed=20261122):
    p=[.2,.8]; m0=[0.,2.]; m1=[1.,5.]; truth=2.
    def target(ph,a,b):return sum((b[i]-a[i])+p[i]/ph[i]*(m1[i]-b[i])-(1-p[i])/(1-ph[i])*(m0[i]-a[i]) for i in range(2))/2
    vals={'both_correct':target(p,m0,m1),'propensity_correct':target(p,[1.,1.],[2.,2.]),'outcome_correct':target([.5,.5],m0,m1),'both_wrong':target([.5,.5],[1.,1.],[2.,2.])}
    naive=(sum(p[i]*m1[i] for i in range(2))/sum(p)-sum((1-p[i])*m0[i] for i in range(2))/sum(1-x for x in p))
    return dict(parameters=dict(seed=seed,strata_probability=[.5,.5],propensity=p,outcome_control=m0,outcome_treated=m1),metrics=dict(true_ate=truth,aipw_population=vals,unadjusted_contrast=naive,both_wrong_bias=vals['both_wrong']-truth),checks={'double_robust':all(abs(vals[k]-truth)<1e-12 for k in ['both_correct','propensity_correct','outcome_correct']),'detects_joint_misspecification':abs(vals['both_wrong']-truth)>.1,'confounding_visible':abs(naive-truth)>.1},limitations='Analytic population expectation in two observed strata; no Bayesian posterior, interval coverage, hidden-confounder identification or finite-sample robustness theorem.')
