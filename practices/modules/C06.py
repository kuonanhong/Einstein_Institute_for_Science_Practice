"""Conformational-selection equilibrium versus a single-structure affinity."""
import math

def run(seed=20261122):
    energies=[0.,2.];kbt=.6;kds=[100.,.01]
    w=[math.exp(-e/kbt) for e in energies];p=[a/sum(w) for a in w];ka=sum(a/b for a,b in zip(p,kds));effective=1/ka
    def partition_bound(ligand):
        return sum(wi*ligand/kd for wi,kd in zip(w,kds))/sum(wi*(1+ligand/kd) for wi,kd in zip(w,kds))
    lo,hi=0.,100.
    for _ in range(100):
        mid=(lo+hi)/2
        if partition_bound(mid)<.5:lo=mid
        else:hi=mid
    recovered=(lo+hi)/2
    errors=[abs(partition_bound(l)-l/(effective+l)) for l in [.001,.01,.1,1,10]]
    return {'parameters':{'seed':seed,'conformer_energy_kcal_mol':energies,'kBT_kcal_mol':kbt,'conformer_Kd_uM':kds},'metrics':{'minor_state_population':p[1],'effective_Kd_uM':effective,'half_occupancy_Kd_uM':recovered,'single_major_state_Kd_uM':kds[0],'curve_error':max(errors),'boltz_label_for_1uM_IC50':math.log10(1.)},'checks':{'partition_matches_binding_curve':max(errors)<1e-12,'half_occupancy_root':abs(recovered-effective)<1e-10,'rare_strong_binder_matters':effective<kds[0]/10,'population_normalized':abs(sum(p)-1)<1e-12},'limitations':'二構形平衡配分函數；不是 Boltz-2 推論或其預測校準。假設配體只結合單一位點且構形交換達平衡；IC50、Kd、Ki 不可直接視為同一標籤。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
