"""已按補充圖 S21 核算理想通電時間與初段電量。
Source links and scope: G10-021 in exports/global-G10.md. Python 3, standard library.
"""

q=1
seconds=3600*q/100
throughput=3*100*2*.05
hours=sum(2*100*.05/j for j in (1,5,10))
assert (seconds,throughput,hours)==(36,30,13)
print(seconds,throughput,hours)
