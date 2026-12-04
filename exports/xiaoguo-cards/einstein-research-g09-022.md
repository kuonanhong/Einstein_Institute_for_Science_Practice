# 斯瓦爾巴冰川每年都可能先進後退，怎麼判斷數十年的退縮趨勢？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-55948-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-022
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-022/check.py
關鍵字: G09-022、慕尼黑工業大學（TUM）、冰川動力學、衛星遙測、週期時間序列、斯瓦爾巴冰川前緣
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

沿固定中心線把各期崩解前緣轉成距離，分開估計季節循環和跨年變化。觀測月份若隨衛星年代改變，固定季節振幅也可能製造表觀長期趨勢。

## 研究與證據

Tian Li、Konrad Heidler、Xiao Xiang Zhu、Jonathan Bamber 等署名 TUM 地球觀測資料科學研究單位。

1985–2023 年共整理 149 條冰川的 124,919 筆前緣位置。138 條非躍動型中，86 條達到研究設定的季節週期門檻。

## 小郭逐步推理

1. 若早期只拍到冬季、後期多拍到夏季，季節差異就會混進長期斜率。可限制在相同月份重算，或對後期影像降採樣。

2. 在有季節訊號的 86 條冰川中，平均峰谷差為 102 公尺。理想正弦模型的振幅只有峰谷差的一半。

3. 還須區分位置和速度。正弦模型中，前緣最向海之後要再過四分之一週期，退縮速率才達峰值。

## 可以推到哪裡

早期影像較稀疏，季節分解主要依賴後期高頻資料。前緣位移要換成冰量，還需厚度、寬度及流速等資訊。

## 自己算一次

用 149 當分母會得到什麼？

約 57.72%，這是已辨認出季節訊號的非躍動型冰川占全部樣本的比例。原研究的群內比例為 62.32%。

## 數值核對

核對兩個分母下的季節比例，並把公開平均範圍換成單諧波示意振幅。 程式輸出 group 62.32%, all 57.72%, harmonic amplitude 51 m。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-022/check.py

## 來源與查閱範圍

Tian Li, Stefan Hofer, Geir Moholdt, Adam Igneczi 等. Pervasive glacier retreats across Svalbard from 1985 to 2023 (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–6 和季節分解方法與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-025-55948-1

Tian Li, Stefan Hofer, Geir Moholdt, Adam Igneczi 等. 作者與機構署名 · Pervasive glacier retreats across Svalbard from 1985 to 2023 (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Tian Li、Konrad Heidler、Xiao Xiang Zhu、Jonathan Bamber 等署名 TUM 地球觀測資料科學研究單位。
https://pmc.ncbi.nlm.nih.gov/articles/PMC11735618/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-022
