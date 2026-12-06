# 大口徑薄膜的高位移響應，能直接推知麥克風頻寬嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-72771-4
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-049
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-049/check.py
關鍵字: G10-049、北京大學、還原氧化石墨烯、薄膜聲學、靜態響應
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

靜態斜率主要限制張力與口徑的組合，動態頻率另依賴面密度、氣體負載與邊界。兩項量測須分開讀。

## 研究與證據

原文作者列有 State Key Lab for Mesoscopic Physics, Frontiers Science Centre for Nano-optoelectronics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。

原文報導直徑 8 cm、厚度 80 nm 的大面積薄膜，靜壓響應可達約 500 μm/Pa，另測試動態麥克風。 原文另報告 1 kHz 下最高約 115 dB 的動態訊噪比。若要換算等效輸入噪聲，還需聲壓振幅、積分頻寬與讀出鏈增益。

## 小郭逐步推理

1. 原文另報告 1 kHz 下最高約 115 dB 的動態訊噪比。若要換算等效輸入噪聲，還需聲壓振幅、積分頻寬與讀出鏈增益。

2. 均勻壓差由面內張力的垂直分量平衡。 T(rw′)′/r=−p。

3. 令 w(a)=0 得到拋物線。 w(r)=p(a²−r²)/(4T)。

4. 徑厚比為百萬。條件推算的張力在中心與平均讀出下分別為 0.8 與 0.4 N/m。

## 可以推到哪裡

把最大尺寸與代表斜率放進同一理想膜，只估等效張力量級。實際裝置的有效懸空半徑、預應力與電極需逐件核實。

## 自己算一次

若 500 μm/Pa 是面積平均斜率，反推張力如何改變？

中心斜率應加倍，反推張力減半。

## 數值核對

徑厚比為百萬。條件推算的張力在中心與平均讀出下分別為 0.8 與 0.4 N/m。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-049/check.py

## 來源與查閱範圍

Zhao G, Zheng Y, Liu C 等. Highly sensitive microphones based on large freestanding reduced graphene oxide membranes (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-72771-4

Zhao G, Zheng Y, Liu C 等. Highly sensitive microphones based on large freestanding reduced graphene oxide membranes（公開全文） (2026)。PubMed Central。圖 1 幾何模型、圖 3b 壓差位移斜率、圖 4 動態訊噪。先查量的是中心或面積平均。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/

Young Hoon Jung, Seong Kwang Hong, Hee Seung Wang 等. Flexible Piezoelectric Acoustic Sensors and Machine Learning for Speech Processing (2019)。Advanced Materials。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1002/adma.201904020

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-049
