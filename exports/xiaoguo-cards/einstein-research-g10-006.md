# 光腔把鉺離子的衰減加快 95 倍，為什麼仍要實測核自旋讀出錯誤？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-77060-8
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-006
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-006/check.py
關鍵字: G10-006、慕尼黑工業大學（TUM）、光腔量子電動力學、光子計數、統計決策、鉺核自旋讀出
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

壽命決定一次激發後的等待尺度。判斷核自旋要看亮態與暗態光子數分布重疊多少，還要計入製備不純、收光損失和讀出期間的翻轉。

## 研究與證據

Alexander Ulanowski、Johannes Früh 等署名 TUM 物理系與慕尼黑量子科技中心。

低溫晶體中的單個 ¹⁶⁷Er 離子與腔模耦合後，光學激發態壽命由體材料的 11.4 ms 縮至約 0.12 ms。

## 小郭逐步推理

1. 先把光子離開激發態與光子被計數分開。衰減變快，光仍可能進入其他模態。

2. 再問同一輪激發能否維持原核自旋。若中途翻轉，亮暗兩群就會混合。

3. 最後把門檻放回兩張實測直方圖。只有同時知道兩種錯誤，才知道讀出可否可靠使用。

## 可以推到哪裡

總衰減率比無法單獨決定偵測器收到多少保自旋光子。製備誤差未扣除。比較圖說與正文時須分列兩態成功率、平均值和較小值。

## 自己算一次

為何不能直接用 110 乘 0.12 ms 當成背景積分時間？

壽命是隨機衰減的時間常數。背景只在實際開窗時累積，每次窗寬須由時序設定取得。

## 數值核對

以公開壽命及暗計數率換算速率比、條件式新增占比與一筆背景的平均開窗時間。未重擬讀出保真度。 程式輸出 總衰減率比 95.0，假設其餘通道不變時新增占比 98.95%，平均一筆暗計數需開窗 22.78 ms。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-006/check.py

## 來源與查閱範圍

Alexander Ulanowski, Johannes Früh, Fabian Salamon, Adrian Holzäpfel 等. Cavity-enhanced optical readout and control of nuclear spin qubits (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–4 的壽命、計數分布及核自旋操控與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-026-77060-8

Alexander Ulanowski, Johannes Früh, Fabian Salamon, Adrian Holzäpfel 等. 作者與機構署名 · Cavity-enhanced optical readout and control of nuclear spin qubits (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Alexander Ulanowski、Johannes Früh 等署名 TUM 物理系與慕尼黑量子科技中心。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13526025/

C. M. Knaut, A. Suleymanzade, Y.-C. Wei, D. R. Assumpcao 等. Entanglement of nanophotonic quantum memory nodes in a telecom network (2024)。Nature · 延伸文獻。由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41586-024-07252-z

Marianne Le Dantec, Miloš Rančić, Sen Lin, Eric Billaud 等. Twenty-three–millisecond electron spin coherence of erbium ions in a natural-abundance crystal (2021)。Science Advances · 延伸文獻。由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/sciadv.abj9786

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-006
