# 生命與交叉理學研究核查

查核與執行日期：2026-11-22。範圍為 L01–L06、X01–X06，共 12 篇主要研究專題；本報告不宣稱完成 500 機構全域挖掘，也不宣稱涵蓋截至今日所有最新論文。主線採 2023–2025 年已核實原始研究，機構與程式頁另保留當日查核狀態。

## 交付與證據成熟度

- `data/complete-life-computation.json`：12 篇 v2 格式專題，每篇至少 3 來源、2 項有來源及限制的研究結果、4–6 步推導，以及已核實的 `institutionLinks`。
- `practices/modules/L01.py` 至 `L06.py`、`X01.py` 至 `X06.py`：12 個獨立 Python 標準庫模組，各提供 `run(seed=20261122)` 與 JSON 終端輸出。
- 原始論文研究結果、本學院方法推導、已執行的合成／縮小基準是三個不同層級。所有專題狀態均為「研究導讀；縮小模型已驗證，原論文尚未重現」。

推導中以原文方法建立問題，再清楚標示縮小模型如何刪去自由度。X02 保留 Boltz-2 的實際輸入／雙頭／監督設計；X04 保留巢狀噪音與恢復過程；X03 保留粒子到密度—極化的關係；X06 保留有限距離作用與集體極限的差異。公式是自行整理的可讀表示，不是逐段複製原文。

## 名冊映射與作者關係

| 專題 | 名冊 ID | 核對過的論文作者關係 | 關係證據 |
| --- | --- | --- | --- |
| L01 FUS | ni2026-232 | Chuang、Shie、Joseph Jen-Tse Huang 等隸屬中研院化學所，Hwang 為物理所合作作者 | AS3-P、AS3-I |
| L02 泛基因體 | ni2026-330 | Asri、Hickey、Paten 等為 UCSC Genomics Institute 作者；HPRC 為共同聯盟 | L02-P、L02-I |
| L03 Zoonomia | ni2026-136 | Christmas 與 Lindblad-Toh 的 Uppsala 隸屬；後者另署 Broad | L03-P、L03-I |
| L04 山地氣候速度 | ni2026-232 | Chan、Mai、Shen 的中研院生物多樣性中心隸屬；國際合作 | L04-P、L04-I |
| L05 微生物合作 | ni2026-019 | Lopes、Amor、Gore 的 MIT Physics／Physics of Living Systems 隸屬 | L05-P、L05-I |
| L06 H01 | ni2026-012 | Harvard Lichtman 團隊與 Google 等合作，單份皮質樣本 | HAR3-P、HAR3-I |
| X01 神經算子 | ni2026-045 | Li、Bhattacharya、Stuart、Anandkumar 的 Caltech 隸屬 | X01-P、X01-I |
| X02 Boltz-2 | ni2026-019 | Passaro、Corso、Wohlwend 等的 MIT CSAIL／Jameel Clinic 隸屬 | MIT02-P1、MIT02-I1 |
| X03 活性物質 | ni2026-005 | 四位 PRL 作者均屬 MPI-DS；以母機構 Max Planck Society 映射 | X03-P、X03-I |
| X04 AMOC | ni2026-076 | Peter 與 Susanne Ditlevsen 分屬 Copenhagen 的 Niels Bohr Institute 與數學系 | X04-P、X04-I |
| X05 邏輯量子處理器 | ni2026-012 | Harvard Bluvstein／Lukin 等與 MIT、QuEra 合作 | HAR1-F、HAR1-I |
| X06 光鐘 | ni2026-087、ni2026-335 | 原文 JILA 聯合隸屬 CU Boulder／NIST；同一合作成果 | X06-P、X06-I2 |

以上共 10 個不同名冊機構。只計已核對的作者關係；正文提到的其他合作或比較機構沒有自動加入 `institutionIds`。JILA 的兩個母機構不能當作兩次獨立實驗。機構名稱逐字取自現有 `institutions.json`，排名與資料年快照未更改。

## 原始研究來源及查核邊界

| 專題 | 原始研究入口 | 已檢查範圍及重要界線 |
| --- | --- | --- |
| L01 | [Nature Communications 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/)；[正式更正](https://www.nature.com/articles/s41467-024-51665-3.pdf) | 作者隸屬、FRAP 與細胞測試、圖像更正；沒有把細胞過表達模型當臨床證據。 |
| L02 | [人類泛基因體原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10172123/)；[NHGRI 保存原文](https://www.genome.gov/sites/default/files/media/files/2024-11/human-pangenome-01.pdf) | 分相組裝、作者、基準及資料入口；原文索引可讀，PMC 直接頁有時出現驗證，UCSC 新聞此次直接回應 502，以官方新聞索引及同文發布互證。 |
| L03 | [Science 原文](https://doi.org/10.1126/science.abn3943) | 原文摘要、作者隸屬及約束／註解段落索引；JC69 是編輯縮小模型，沒有聲稱等同 phyloP 全管線。 |
| L04 | [Nature 原文](https://www.nature.com/articles/s41586-024-07264-9)；[作者資料與程式](https://datadryad.org/dataset/doi%3A10.5061/dryad.1rn8pk0wm) | 核對作者、兩類遞減率與資料聲明；Nature 直接頁有驗證轉址，使用原文可檢索 PDF／PubMed 及中研院官方頁互證，未下載全球網格。 |
| L05 | [Nature Communications 全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11148146/) | 直接閱讀合作生長、改寫 gLV 方程、補充實驗與資料聲明；作者程式 DOI 由正文核對，Zenodo 直接取得受限，未聲稱執行。 |
| L06 | [Science 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/)；[H01 正式入口](https://h01-release.storage.googleapis.com/landing.html) | 样本、作者、分割與分類限制；沒有下載整個 petascale 資料或執行人工校對。 |
| X01 | [JMLR 全文](https://jmlr.org/papers/volume24/21-1524/21-1524.pdf) | 函數空間算子、核、Fourier 子類與首頁隸屬；期刊卷年 2023，PDF header 標示 Published 12/22，未用查核日代替論文年。 |
| X02 | [作者 55 頁 PDF](https://jeremywohlwend.com/assets/boltz2.pdf) | B.5／Algorithm 1、C.2.5、評估及限制；仍標預印本，沒有安裝權重。官方 repo 文件與論文評估不混為本地成果。 |
| X03 | [PRL 原文](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.131.148301)；[作者 v2 全文](https://arxiv.org/html/2306.07904v2) | 粒子規則、耦合定義、密度及極化閉合、有限波數分析；HTML 頁面的轉換日期不當作研究發表年。 |
| X04 | [2023 原文](https://www.nature.com/articles/s41467-023-39810-w)；[2025 原文](https://npg.copernicus.org/articles/32/383/2025/index.html) | 2023 原文／作者預印本與官方頁互證；2025 全文直接閱讀巢狀 AR、強迫回應與後驗設計。固定參數的根交換限制是編輯推導，沒有冒稱作者原話。 |
| X05 | [Nature 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10830422/) | 2023 線上／2024 卷年、碼族、後選取和合作關係；三位元位元翻轉示範不具任意量子糾錯能力。 |
| X06 | [NIST 保存的 Nature 全文](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936513) | 首頁全作者聯合隸屬、作用模型、echo、Wineland 參數與時鐘比較；態壓縮收益和時鐘穩定度分開。 |

各來源的 `verificationScope` 記錄直接全文、搜尋索引或經原文引用核對的界線。來源達到可讀不代表原始資料皆已取得；全文鏡像、正式書目及同一新聞的轉載不算獨立重現。

## 執行結果

執行環境為本工作區可用的 Python 3，僅標準庫。先以 `importlib` 載入 12 模組並執行 `run()`，再檢查回傳的 `checks` 全部為布林真值。所有固定種子均為 20261122。下列數值來自實際執行，不是原始論文數據。

| 模組 | 主要數值 | 驗收 |
| --- | --- | --- |
| L01 | 暗態 M=0.799608、τ=8.00；光態 M=0.419062、τ=19.85 | 4/4 |
| L02 | 線性比對率 0.723077；雙單倍型 1.000000；交界線性比對率 0.027027 | 4/4 |
| L03 | 真速率 0.20，估計 0.20；2ΔlogL=3770.750601 | 4/4 |
| L04 | 速度 7.576750 m/year；標準不確定度 0.075017；固定遞減率控制 4.660701 | 5/5 |
| L05 | 低密度終點 1.49×10⁻²⁷，高密度及補充控制約 1；步長差 1.89×10⁻¹⁵ | 5/5 |
| L06 | 真突觸 175、觀測 145、修正 181.25；強連結 10、零模型平均 0.15 | 4/4 |
| X01 | 場誤差 4.44×10⁻¹⁶；梯度相對誤差 5.63×10⁻¹⁰；能量 0.731806→0.545252 | 5/5 |
| X02 | 隨機切分 RMSE=0.111987，家族留出=1.175516；比值 10.496909 | 4/4 |
| X03 | RK4 與解析解誤差 6.04×10⁻¹⁰；振幅平方 0.135335 | 5/5 |
| X04 | 基準 AR1=0.670525、減速=0.903699、噪音增強=0.667341 | 4/4 |
| X05 | 邏輯錯誤 0.00725；接受率 0.8575；接受後條件錯誤 0.000145773；相關故障 0.02696 | 5/5 |
| X06 | 最優網格 χt=0.134、ξ²=0.197897、理想收益 7.035604 dB；初態 ξ²=1 | 5/5 |

共 54 項檢查通過。X06 的理想模型收益高於原文實驗並不構成改進成果；它刪除了有限作用距離和各種噪音。L06 的最小加一置換 p 值為 1/81，這個解析度與選用的距離零模型均不支持真實神經功能推論。L03 的似然增益未經真資料校準，沒有輸出作為論文顯著性的 p 值。

每個模組可直接執行，例如：

```sh
python3 practices/modules/X06.py
```

## 正式重現仍缺少的工作

生命科學需取得與固定原始資料、標註版本、實驗條件和生物重複；計算研究需取得原程式與參數、權重、完整訓練及測試切分；物理實驗需保留設備校正、控制脈衝、噪音及共同故障模型。這些是各篇 `reproduction.scope` 與 `limitations` 所列的下一階段，不在本次「checks 全通過」的宣稱範圍。

本文與 JSON 使用原創摘要、推導及短書目資訊，保留來源鏈接；未複製論文圖表或大段原文。官方帳號、GitHub 發布與 LINE 發送均未在本子任務執行。
