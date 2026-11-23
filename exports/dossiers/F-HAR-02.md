# 三粒子 Pfaffian 態：從多體關聯到非阿貝爾物態的證據界線

A three-particle Pfaffian state: correlations, finite size and evidence limits

學門：P05, P07, M04, X01
機構：Harvard University｜哈佛大學
關係：Harvard Greiner 實驗室研究，Joyce Kwan、Perrin Segura 等與理論合作者共同完成；2026-06-10 arXiv v1，所查頁面未列期刊接收資訊，依預印本處理。

狀態：研究導讀，尚未重現
查核：2026-11-22

## 研究問題

在 5×5 有界晶格的三粒子系統中，哪些二體、三體與輸運觀測能區分 Pfaffian 配對、普通態及 Laughlin 型態？這種區分對溫度、無序與測量後選擇是否穩健？

2026 年預印本以三個超冷銣原子實作最小 Pfaffian 配對結構。研究將單原子成像、Floquet 合成磁場與 Bayesian 最佳化結合，但小粒子數態的關聯特徵不直接等於已完成非阿貝爾編織。本題釐清哈密頓量、有限尺寸修正與可證偽的實驗指標。

## 前沿意義

工作把原本難以直接接近的配對結構化為可測的多點密度關聯。前沿價值在於逐粒子建構拓樸量子物質的方法；下一步仍需粒子數擴展、準粒子控制與編織，不能從三粒子波函數重疊直接推出宏觀拓樸保護。

## 先備理論

- 第二量子化與玻色 Hubbard 模型
- 量子霍爾態、Laughlin／Moore–Read 波函數
- Floquet 有效哈密頓量及旋轉波近似
- 稀疏精確對角化與 Bayesian 最佳化

## 形式系統

```text
H = −Σ⟨ij⟩(J_ij e^{iA_ij} a†_i a_j + h.c.) + (U/2)Σ_i n_i(n_i−1) + Σ_i V_i n_i；Σ□ A_ij = φ
```

- a†_i：第 i 格點的玻色創生算符；n_i 為佔據數
- J_ij：方向相關穿隧；U：在位排斥
- A_ij：Peierls 相位；φ：每格磁通相位；V_i：傾斜與無序

假設：
- 使用單能帶、有限 5×5 晶格與固定三粒子數；邊界不可替換成週期邊界後仍稱相同模型。
- 有效 Floquet 描述忽略部分高階加熱效應，需以驅動頻率與時間檢查。
- 一般偶粒子 Pfaffian 表達式不能直接套三粒子；必須使用文中未配對粒子與有限尺寸修正。

公式給出可重建的模型，而不是實驗結果。應比較基態與熱混合態的完整關聯，並明確分開理論波函數重疊、準備保真度及拓樸性證據。

## 證據與結果

作者在三原子、5×5 晶格實驗中以多點關聯觀察短距離三體重合受抑制，並量測 Hall 漂移。 [1](<https://arxiv.org/html/2606.12409v1>) [2](<https://greiner.physics.harvard.edu/papers/20260703-rb_pfaffian.html>)

證據閱讀範圍：full-text
限制：2026 預印本；資料支持最小系統的配對特徵，未實作任意子編織。

選定哈密頓量的理論基態與有限尺寸 Pfaffian 試探態重疊為 93.9%；實驗準備使用 Bayesian 最佳化路徑。 [1](<https://arxiv.org/html/2606.12409v1>)

證據閱讀範圍：full-text
限制：93.9% 是理論態之間的重疊，不是直接量得的實驗製備保真度。

## 方法

- 以帶合成磁通的 Harper–Hofstadter 模型求能譜，並檢查波函數的規範一致性。
- 比較連通三體關聯與普通二體聚束，避免只憑影像外形判讀量子態。
- 最佳化穿隧與傾斜的聯合路徑，權衡小能隙絕熱條件、Floquet 加熱與無序敏感性。

## 未解問題

- 如何在此平台進一步控制並編織任意子？（來源提出）[1](<https://arxiv.org/html/2606.12409v1>) [2](<https://greiner.physics.harvard.edu/papers/20260703-rb_pfaffian.html>)
- 當固定量測次數且加入已知粒子遺失時，最有效的 Pfaffian 判別統計量是什麼？（編輯延伸提案）[1](<https://arxiv.org/html/2606.12409v1>)

## 重現研究設計：三玻色子有限晶格的配對關聯與無序敏感度

輸入：arXiv v1 的哈密頓量、有限尺寸試探態及參數；固定 N=3、25 格點的 Fock 基底；明示的溫度與靜態無序掃描設定。

1. 建立允許多重佔據的基底及稀疏哈密頓量，核對粒子數守恆與厄米性。
2. 在無序為零時掃描磁通與 U/J，求最低能態及能隙。
3. 依原文公式離散化三粒子試探態，統一規範並正規化後計算重疊。
4. 求二體與連通三體關聯，與零磁通及 Laughlin 型參照比較。
5. 加入溫度及無序，重抽樣有限次數量測並評估誤判率。

基線：零磁通普通態、同一晶格的 Laughlin 型試探態及理想 Pfaffian 參照。

診斷：
- 基底大小與粒子數
- 規範轉換後不變的觀測量
- 三體連通項是否正確扣除低階項
- 熱／無序下之判別信賴區間

交付：
- 稀疏模型與參數掃描
- 重疊、能隙與關聯圖
- 有限尺寸及未證明事項的研究備忘錄

計算資源：三粒子 25 格點允許多重佔據時基底 2925 維；稀疏低能求解可在一般研究工作站完成，完整熱譜成本另估。
範圍：計算重現與證據評估；不聲稱重新製備原子態或驗證非阿貝爾統計。
預期用途：預計得到可重算的有限系統相似度與穩健性結果；尚未執行，不能預先保證重現原數值。

## 閱讀次序

- [2](<https://greiner.physics.harvard.edu/papers/20260703-rb_pfaffian.html>) 辨識實驗室與2026研究版本。
- [3](<https://www.nature.com/articles/s41586-023-06122-4>) 讀2023兩粒子Laughlin前作，理解最小系統的證據設計。
- [1](<https://arxiv.org/html/2606.12409v1>) 逐式研讀三粒子修正、Floquet參數與關聯分析。

## 參考文獻

[1] Joyce Kwan, Perrin Segura, Yanfei Li, Tizian Blatz, Annie Zhi, Brice Bakkali-Hassani, Annabelle Bohrdt, Martin Greiter, Fabian Grusdt, Markus Greiner. A Pfaffian quantum Hall state of ultracold bosons. 2026. preprint. https://arxiv.org/html/2606.12409v1
DOI: 10.48550/arXiv.2606.12409
查核範圍：閱讀正文、哈密頓量與有限尺寸附錄；未發現所查頁面列有期刊版本。

[2] Greiner Lab. A Pfaffian quantum Hall state of ultracold bosons — Greiner Lab. 2026. official. https://greiner.physics.harvard.edu/papers/20260703-rb_pfaffian.html
DOI: 未提供
查核範圍：實驗室專頁確認作者與預印本連結；頁尾舊模板日期不作發表日期。

[3] Julian Léonard, Sooshin Kim, Joyce Kwan, Perrin Segura, Fabian Grusdt, Cécile Repellin, Nathan Goldman, Markus Greiner. Realization of a fractional quantum Hall state with ultracold atoms. 2023. peer-reviewed. https://www.nature.com/articles/s41586-023-06122-4
DOI: 10.1038/s41586-023-06122-4
查核範圍：核對原作摘要與書目；作為兩粒子Laughlin前作，不混成2026結果。
