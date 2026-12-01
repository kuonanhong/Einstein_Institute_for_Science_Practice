# 同一批雲滴若改按對數直徑分箱，每一箱的斜率會差多少？
類別: 參考資料
來源: https://doi.org/10.1073/pnas.2319664121
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-005
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-005/check_tail.py
關鍵字: G05-005、美國國家大氣研究中心（NSF NCAR）與 SPEC、暖雨、雲微物理、碰併方程、CAMP²Ex
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

由每單位直徑換成每單位 ln D 要乘 D，因此冪律斜率增加 1。這個換算足以讓兩種不同物理核看起來有相同的數字。

## 研究與證據

Kamal Kant Chandrakar、Hugh Morrison、Wojciech W. Grabowski 隸屬 NCAR 的中小尺度氣象實驗室，R. Paul Lawson 隸屬 SPEC。研究將飛機實測與有、無湍流碰併的模擬比較。

圖 5 中，該組雲底觀測的平均尾端接近 D⁻¹¹ᐟ²。重力與無慣性剪切兩個理想化極限的譜都較平。

## 小郭逐步推理

1. 每一飛航粒徑箱計得的是數目。除以空氣取樣體積後，還要看究竟再除以 ΔD 或 Δln D，兩種譜的縱軸單位不同。

2. 若 N(D)∝D⁻¹¹ᐟ²，直徑加倍使每單位直徑密度降為 2⁻⁵⋅⁵，約 2.21%。每單位對數直徑密度則降為 2⁻⁴⋅⁵，約 4.42%。

3. 原文理想重力核的每單位直徑斜率恰為 −9/2，和觀測尾端改以對數直徑呈現的斜率相同。必須先對齊縱軸，再用斜率討論碰併機制。

## 可以推到哪裡

換元比較假設相同粒徑區間、取樣效率一致。尾部取樣稀少與粒徑偵測閾值仍會改變實測斜率。

## 自己算一次

若按等寬 ln D 分箱得到 −4.5 的斜率，換成 N(D) 的斜率為何？依文中模型，λ 大約為何？

每單位直徑再減 1 得 −5.5。令 (7+λ)/2=5.5，解得 λ=4。

## 數值核對

重算圖 5 的三組理論斜率與分箱轉換。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-005/check_tail.py

## 來源與查閱範圍

Kamal Kant Chandrakar, Hugh Morrison, Wojciech W. Grabowski, R. Paul Lawson. Are turbulence effects on droplet collision–coalescence a key to understanding observed rain formation in clouds? (2024)。PNAS 原始研究。查核模型、機載實測與作者隸屬。
https://doi.org/10.1073/pnas.2319664121

Chandrakar 等. Are turbulence effects on droplet collision–coalescence a key to understanding observed rain formation in clouds? — 作者全文 (2024)。作者期刊全文，PubMed Central。核讀圖 5、圖 6、碰併理論與資料可得性段落。
https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/

NASA Airborne Science. Cloud, Aerosol, and Monsoon Processes Philippines Experiment (CAMP²Ex) — field data archive (null)。NASA 航空實驗資料入口。查核論文指定的機載實測資料來源。
https://www-air.larc.nasa.gov/cgi-bin/ArcView/camp2ex

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-005
