"""由表 1 十列 C 與自由度重算資訊準則，逐列比對刊列值。

XRISM Time-resolved Fe Kα Spectroscopy of NGC 4395: Time-variable Inner-disk Emission
https://doi.org/10.3847/2041-8213/ae796e
"""
rows=[(2079.55,1942,2085.56),(2029.73,1940,2039.76),(2025.53,1939,2037.57),(1999.33,1936,2017.42),(1996.29,1936,2014.38),(1997.07,1936,2015.16),(2014.14,1939,2026.18),(2005.36,1938,2019.42),(1998.57,1937,2014.64),(1998.38,1937,2014.45)]
ic=[]
for c,v,p in rows:
 k=1945-v
 ic.append(c+2*k+2*k*(k+1)/(v-1))
 assert abs(ic[-1]-p)<.011
print('IC',*[round(x,3) for x in ic],'M4a-M2',round(ic[4]-ic[2],3),'M4b-M4a',round(ic[5]-ic[4],3))
