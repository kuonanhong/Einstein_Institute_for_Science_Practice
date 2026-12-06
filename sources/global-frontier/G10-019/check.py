"""已積分作者稿式一至四的比例歷史，採五十億年比較窗。
Source links and scope: G10-019 in exports/global-G10.md. Python 3, standard library.
"""

def J(s,T=5,b=-1.23):
    return s*(1+((T/s)**(1+b)-1)/(1+b))
r = J(1)/J(.1)
assert round(r,2)==6.55 and J(1,1)==1
print(J(1),J(.1),r)
