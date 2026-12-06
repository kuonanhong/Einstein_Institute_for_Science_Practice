"""已用作者稿式一重算單、雙分量溫標。
Source links and scope: G10-022 in exports/global-G10.md. Python 3, standard library.
"""

hbar,k,m=1.054571817e-34,1.380649e-23,9.1093837e-31
def T(n_cm,g):
    return 1.3*hbar**2*n_cm*1e4/(g*m*k)
a,b=T(.5e12,1),T(.5e12,2)
assert round(a,2)==5.75 and round(b,2)==2.87
print(a,b,T(.1e12,2))
