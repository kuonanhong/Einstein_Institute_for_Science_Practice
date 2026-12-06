"""已由論文擬合值推算條件式單佔比例及雙佔容量對應的中心密度。
Source links and scope: G10-024 in exports/global-G10.md. Python 3, standard library.
"""

hill,capacity=1.8,5.70
p1=1-hill/2
p0=p2=(1-p1)/2
assert abs(p1+2*p2-1)<1e-12 and abs(2*(p0+p2)-hill)<1e-12
assert capacity/2==2.85
print(p0,p1,p2,capacity/2)
