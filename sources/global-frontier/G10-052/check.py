"""冰川末端接湖或入海，如何把對數迴歸讀回流速？
重算得到接湖快約 10.2%、入海快約 43.9%。改以接湖為基準，入海快約 30.6%。
依據 https://doi.org/10.1038/s41467-026-78654-y 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/。圖 4a 與補表 4 的流速係數，對照圖 4b 與補表 5 的質量變化單位。兩個結果變數的尺度不同。。"""

lake,sea=[10**b for b in (.042,.158)]
values=[100*(r-1) for r in (lake,sea,sea/lake)]
assert [round(x) for x in values]==[10,44,31]
assert abs(sea/lake-10**(.158-.042))<1e-12
print(values)
