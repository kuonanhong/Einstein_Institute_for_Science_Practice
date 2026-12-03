# 含鉭的固態鈉電解質導電快近四倍，為什麼 700 圈仍保有 78% 容量的卻是含鉿電池？
類別: 參考資料
來源: https://doi.org/10.1038/s41563-024-02011-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G08-003
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G08-003/check_sodium.py
關鍵字: G08-003、加拿大西安大略大學（Western University）與勞倫斯柏克萊國家實驗室、固態鈉電池、氯氧化物、離子電導率、容量保持率、活化能、庫侖效率
消化日期: 2026-12-03
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

室溫壓片電導率決定鈉離子穿越電解質時的歐姆損耗。整顆電池能放出多少容量，還取決於電極界面、可逆反應與截止電壓。要評估耐久度，得比較同一顆電池前後兩次的放電量。

## 研究與證據

西安大略大學的 Xiaoting Lin 設計並執行實驗，Xueliang Sun 督導研究。勞倫斯柏克萊國家實驗室 Advanced Light Source 的 Feipeng Yang、Jinghua Guo 參與同步輻射量測及分析。

含鉭 NTOC 的室溫電導率是含鉿 NHOC 的 3.93052 倍。作者報告以含鉿材料組成的電池在第 700 圈仍有 78% 放電容量，本次從首末圈得到 78.1558%。

## 小郭逐步推理

1. 先讀材料名稱與單位。含鉭 NTOC 在 25 °C 為 2.04914 mS/cm，含鉿 NHOC 為 0.52134 mS/cm。相同厚度、截面的條件下，含鉭的體相電阻約為含鉿的 25.4%。

2. 再讀長循環資料的分母。圖 3g 測的是含鉿電池，首圈放出 111.7 mAh/g，第 700 圈放出 87.3 mAh/g。兩者相除得 78.16%，符合原文取整後的 78%。

3. 最後把每圈帳目分開算。這 700 圈的已列庫侖效率平均為 99.9639%。即使愈來愈少活性材料參與，每圈充入、放出的量仍可能相近，所以單圈效率很高仍能伴隨跨圈容量下降。

## 可以推到哪裡

這些數值對應本研究的材料與 0.2 C 室溫循環。要指認衰退主因，仍需在相同電壓窗、荷電狀態與電極設計下比較界面演化。

## 自己算一次

若起初充入 100、放出 98 mAh/g，後來充入 80、放出 79.2 mAh/g，後一次的庫侖效率及相對首圈的容量保持率各是多少？

後一次的庫侖效率為 79.2/80 = 99%，相對首圈的放電容量保持率為 79.2/98 ≈ 80.8%。

## 數值核對

已以原工作簿及離線摘要各執行一次。室溫含鉭／含鉿電導率比 3.93052，含鉿材料 10 個溫度點重擬 0.36711 eV（原文 0.36 eV），含鉿電池 700 圈剩 78.1558%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-003/check_sodium.py

## 來源與查閱範圍

Xiaoting Lin, Shumin Zhang, Menghao Yang, Biwei Xiao, Yang Zhao, Jing Luo, Jiamin Fu, Changhong Wang, Xiaona Li, Weihan Li, Feipeng Yang, Hui Duan, Jianwen Liang, Bolin Fu, Hamidreza Abdolvand, Jinghua Guo, Graham King, Xueliang Sun. A family of dual-anion-based sodium superionic conductors for all-solid-state sodium-ion batteries (2025)。Nature Materials 24, 83–91（2025 年卷期，2024-10-01 線上發表）。核對圖 1–3、導電率及同步輻射方法、作者分工、不同電解質的材料與電池結果。
https://doi.org/10.1038/s41563-024-02011-x

Xiaoting Lin, Shumin Zhang, Menghao Yang, Biwei Xiao, Yang Zhao, Jing Luo, Jiamin Fu, Changhong Wang, Xiaona Li, Weihan Li, Feipeng Yang, Hui Duan, Jianwen Liang, Bolin Fu, Hamidreza Abdolvand, Jinghua Guo, Graham King, Xueliang Sun. Source Data Fig. 1 — synthesis and conductivity (2024)。作者隨論文公開之原始繪圖工作簿。直接讀取 Figure 1b 的溫度、x=1.0 的電導率以及 Figure 1g 的三種室溫數據；檢查擬合欄與量測欄。
https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx

Xiaoting Lin, Shumin Zhang, Menghao Yang, Biwei Xiao, Yang Zhao, Jing Luo, Jiamin Fu, Changhong Wang, Xiaona Li, Weihan Li, Feipeng Yang, Hui Duan, Jianwen Liang, Bolin Fu, Hamidreza Abdolvand, Jinghua Guo, Graham King, Xueliang Sun. Source Data Fig. 3 — cell electrochemistry (2024)。作者隨論文公開之原始繪圖工作簿。讀取 Figure 3g 全部 700 筆圈號、充放電比容量與已列效率。
https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM5_ESM.xlsx

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G08-003
