# 原始結果重現審計（2026-11-23）

本次完成兩篇論文的明確數值子結果比對，皆從作者公開的 **processed source data** 起算。不是合成資料教材、模型訓練測試或下載原圖展示。報告的 `partial-original-result-reproduced` 僅涵蓋各筆列明的主比較；未宣稱整篇論文、原始實驗或未公開的中間步驟已重現。

機器可讀報告為 `reports/original-reproductions.json`；來源清單為 `reproductions/download-manifest.json`。50 個來源檔合計 10,023,064 bytes，所有來源 URL 與 SHA-256 均已保存。Zenodo 原始 MD5 也逐檔比對一致。兩張本次再分析圖已實際開啟確認標籤與資料點呈現。

## 1. Harvard：二維臨界指數的實驗數據再擬合

[Fang et al., Science 390, 601–605 (2025)](https://doi.org/10.1126/science.adq0278)；作者 Harvard 隸屬可由 [PubMed](https://pubmed.ncbi.nlm.nih.gov/41196996/) 及 [arXiv v2](https://arxiv.org/html/2402.15376v2) 核對，映射 Nature Index 名冊 `ni2026-012`。比對資料為 [Zenodo 15203442](https://zenodo.org/records/15203442) 的 `FIG4d.xlsx`。

同時讀取 7×7 的 12 點與 9×9 的 16 點，所有點皆納入，沒有為貼近刊登結果挑選區間。用共同振幅 A 與尺度維度 Δ 擬合 C(r)=A r^(−2Δ)，表內 error 作對角標準差。距離以晶格單位表示；負號及指數中的 2 均依原文相關函數定義。此為透明的獨立再分析選擇，作者沒有公開專用擬合腳本。

| 比較項 | 原文／基準 | 本次計算 |
| --- | ---: | ---: |
| Δ 點估計 | 0.59 | 0.5890374130 |
| 絕對差 | ≤0.005 才通過 | 0.0009625870 |
| 無權重敏感度分析 | 非主驗收值 | 0.5890552689 |
| A | 非主驗收值 | 0.1801906973 |
| 加權殘差平方和 | 診斷，非獨立性證明 | 9.4435063（28 點、2 參數） |

0.005 容差只反映原文兩位小數點估計的末位四捨五入。原文 0.59(9) 的 0.09 是總體一標準差，**未以它放寬驗收**。本次對角擬合的標準誤約 0.0290，因原始 atom logicals、bootstrap 與跨距離協方差未公開取得，不能把此值當作重現原文誤差。因此 `uncertaintyNotReproduced=true`。

`Guide_Curve` 的指數另核對為 0.5900000000，只是完整性診斷；主結果從實驗資料重新擬合，沒有拿作者已擬合曲線重算後冒稱實驗重現。已公布 DMRG 表列值與實驗差值最大為 0.6734 個公開誤差單位，但本次沒有重新執行 DMRG。

作者的 `simulation_code_links.txt` 指向 TeNPy 通用數值框架，不是作者的分析 pipeline。保存的 Apache-2.0 TeNPy v1.0.6 commit 是本次可核對的依賴快照，非作者聲明的原版本，亦未執行。報告 `sourceCode.role='dependency-only'` 明示此界線。

## 2. CAS／UCAS：由逐液滴標籤重新計數 ESAI

[He, Zhu, Ji & Zhao, Nature Methods](https://doi.org/10.1038/s41592-023-02117-1) 於 2023-12-04 線上出版，2024 年卷期為 21, 259–266。作者隸屬與程式可取得性已由 [PMC 全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/) 核對，映射 CAS `ni2026-001`、UCAS `ni2026-003`。官方 [SEVtras repo](https://github.com/bioinfo-biols/SEVtras) 固定 commit `dfd2c7f2db3bfdf9b47e9a7592920dc1269c4313`，授權 AGPL-3.0。

來源為官方 Figures 3–5 工作簿 `41592_2023_2117_MOESM6_ESM.xlsx` 的 `Extend. 6b`，共 74,085 筆實際圖表液滴標籤。重數 sEV 與 cell，執行官方 `functional.py` 的 `ESAI_celltype` 原函式，計算樣本 ESAI=100×sEV droplets/cell droplets。該比率可大於 100%；不是把所有液滴分為互斥類別後的 sEV 百分率。

| 樣本 | sEV 液滴 | cell 液滴 | 重算 ESAI | 原文 | 絕對差（百分點） |
| --- | ---: | ---: | ---: | ---: | ---: |
| MSC | 19,376 | 5,254 | 368.785687% | 369% | 0.214313 |
| 293F | 15,909 | 5,816 | 273.538514% | 274% | 0.461486 |
| MSC+293F | 21,121 | 6,609 | 319.579361% | 320% | 0.420639 |

三個主結果均在刊登整數百分比的 ±0.5 百分點內。另用 Fig. 3a、Fig. 3b 與 Extend. 6a 獨立核對來源表計數，全部一致。原函式先閱讀，只以 AST 編譯未改寫的 `ESAI_celltype`；其餘套件頂層程式沒有執行。最小 `obs`／`obsm` 介面使用實際液滴標籤，並以單一總體分層計算樣本比率，不製造資料、不冒稱重跑細胞來源 deconvolution。

**未重現的次要比較：** 原文兩單獨樣本平均 322%，直接由公開計數的兩比率平均得到 321.1621007692%，差 0.8378992308 百分點，超出相同容差。若先將兩比率取整為 369%、274%，再平均為 321.5% 並取整，確實會得到 322%；但原文未明示該流程，所以這只是可能解釋，不能算已驗證。此差異在報告 `unresolvedComparisons` 保留 `not-reproduced` 狀態。

未重跑原始 FASTQ／UMI→EM 識別、UMAP、來源 deconvolution 或 ESAI_c；也未驗證臨床泛化。成功狀態不涵蓋這些步驟。

## 執行及可追溯性

```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/scripts/reproduce_original_results.py
```

本次執行時間為 `2026-11-23T00:08:50.387937+00:00`（台灣時間 08:08）。環境為 Darwin x86_64、Python 3.9.12、numpy 1.26.1、scipy 1.11.3、pandas 1.4.2、openpyxl 3.0.9、matplotlib 3.5.1；只有 CPU，執行不連網。沙箱內 PyArrow CPU-cache 探測印出 `sysctlbyname` 權限警告，但程式完成、exit code 0，數值與圖檔均已產生；警告見本次工具執行輸出，未影響主驗收。

報告包含真正執行腳本及 SEVtras 必要原檔的 `localCode` SHA-256，輸入的 `dataSources` SHA-256、原文目標、容差理由、觀測值、檢查布林值與限制。主驗收 14 個檢查全部通過；次要平均值差異另列，不混入成功計數。完整來源授權與未修改原檔說明見 `reproductions/license/NOTICE.md`。

整合階段再次閱讀腳本與作者函式後獨立覆跑，時間 2026-11-23T00:10:24.450838+00:00；兩筆數值與先前執行完全一致，exit code 0。
