# 鋨氧化物摻入電子後仍然絕緣，核磁共振怎麼辨認局域電荷的跳遷？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-024-46621-0
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-013
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-013/check.py
關鍵字: G09-013、巴黎理工學院聯盟（IP Paris）／École polytechnique、晶場分裂、自旋軌道耦合、核磁弛豫、雙極化子
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

鈣取代鈉增加電子數。局部晶格畸變可降低把額外電子留在特定鋨位點的能量。電子偶爾跨越能障時會擾動附近核自旋，於是絕緣體仍有能測到的電荷動力學。

## 研究與證據

Dario Fiore Mosca 與 Leonid V. Pourovskii 列 CPHT、CNRS、École polytechnique、IP Paris。研究結合多校電子結構與局部磁性量測。

在 Ba₂Na₁₋ₓCaₓOsO₆ 中，計算得到 d¹ 與 d² 位點共存，後者比例隨摻雜增加，整個系列仍保持絕緣。

## 小郭逐步推理

1. 每個 Ca 取代 Na 多帶一單位正電，電中性要求鋨的名義 d 電子數從 1 增到 1+x。

2. 若局部晶格鬆弛足以抵銷離域收益，額外電子可留在部分鋨位點。此時局部的 d² 多重態與原有 d¹ 位點能同時存在。

3. 升溫會縮短場漲落的相關時間。當它接近核自旋進動角頻率的倒數，弛豫出現峰值。圖 2 擬合的 74 ± 2 meV 描述這項熱活化過程。

## 可以推到哪裡

局部有效角動量由含關聯與自旋軌道耦合的模型指認。單一弛豫峰的位置同時依賴嘗試時間與能障。

## 自己算一次

若把核自旋角頻率提高兩倍，單能障模型的峰溫向哪裡移？

共振所需 τ 減半。熱活化相關時間隨溫度升高而縮短，所以峰溫升高。

## 數值核對

將圖 2 的 74 ± 2 meV 代入熱活化式，換算 100 K 與 130 K 的時間比及端點。 程式輸出 72 meV gives ratio 6.877  74 meV gives ratio 7.255  76 meV gives ratio 7.654。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-013/check.py

## 來源與查閱範圍

Lorenzo Celiberti, Dario Fiore Mosca, Giuseppe Allodi, Leonid V Pourovskii 等. Spin-orbital Jahn-Teller bipolarons (2024)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-024-46621-0

Lorenzo Celiberti, Dario Fiore Mosca, Giuseppe Allodi, Leonid V Pourovskii 等. 作者與機構署名 · Spin-orbital Jahn-Teller bipolarons (2024)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Dario Fiore Mosca 與 Leonid V. Pourovskii 列 CPHT、CNRS、École polytechnique、IP Paris。研究結合多校電子結構與局部磁性量測。
https://pmc.ncbi.nlm.nih.gov/articles/PMC11258125/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-013
