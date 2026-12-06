"""逐項重算表 1 的層間離子庫存，並回代電荷平衡。

Reconstructing the aqueous environment of the Ryugu parent body through the speciation of multiple elements
https://doi.org/10.1038/s41467-026-78348-5
"""
z=[1,1,2,2]
n=[414*x/v for x,v in zip([.64,.04,.07,.25],z)]
assert abs(sum(v*y for v,y in zip(z,n))-414)<1e-9 and abs(sum(n)-347.76)<1e-8
print('Na K Mg Ca mmol/kg',*[round(v,3) for v in n],'Ca fraction',round(n[-1]/sum(n),5))
