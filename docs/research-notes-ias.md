# IAS 前沿研究導讀：核對紀錄

查閱日期：2026-11-22。資料檔為 `data/frontier-ias.json`，根節點是三筆專題的陣列。每筆約 1,500–1,800 個中文字，另含公式與書目。三筆均為「研究導讀，尚未重現」；研究方案、操作步驟與診斷設計是本學院的編輯提案，不是原作者已執行的實驗。

## 機構歸屬

IAS 指 **Institute for Advanced Study**，不是 Princeton University。每筆均加入 `institutionRelation` 說明關係：

- **F-IAS-01 幾何 Langlands**：由 [IAS 2024-05-06 研討會](https://www.ias.edu/video/geometric-langlands-conjecture) 進入。官方頁明列 Sam Raskin 的 Yale University affiliation。此處是 IAS 研究交流入口，不宣稱整個證明由 IAS 主導或完成。
- **F-IAS-02 Cut Equation**：[2026 JHEP 出版頁](https://link.springer.com/article/10.1007/JHEP06(2026)102) 明列三位作者的 IAS School of Natural Sciences affiliation，Salvatori 另有 Max Planck 機構。IAS 的 [2023 UNIVERSE+ 公告](https://www.ias.edu/news/erc-synergy-grant-universe) 只作計畫背景，不充當定理來源。
- **F-IAS-03 平方根空間模擬**：2025 原稿署名 MIT；[IAS 學者紀錄](https://www.ias.edu/scholars/richard-ryan-williams) 顯示 Williams 的 von Neumann Fellow 訪問期為 2025 年 9–12 月，並有 [2025-09-23 詳細證明講座](https://www.ias.edu/video/simulating-time-square-root-space-and-details)。不將當時的訪問身分寫成截至今日仍在任。

## 實際閱讀範圍

`evidenceLevel: full-text` 表示已閱讀並核對相關全文段落，**不表示已逐行驗證整篇證明或完成同行評審**。`verificationScope` 記錄較精確的範圍。

| 專題 | 已核對內容 | 未完成部分 |
| --- | --- | --- |
| 幾何 Langlands | 第一篇 v3 的 §0.1、§1.4–1.6，尤其 torus／Fourier–Mukai 正規化；第五篇 v3 的 §0.1–0.4、重數一與低虧格限制 | 五篇完整證明、所有引理與後續分歧版本；未觀看整場錄影 |
| Cut Equation | v2 全文導論中的式(2)、曲面變數與平面限制、§6.3 對稱因子例子及 §7；期刊摘要、DOI、出版日、機構、補充程式入口 | 未下載或執行 notebook，未重現四迴圈結果，未做迴圈積分 |
| 平方根空間模擬 | 原稿摘要、Theorem 1.1、§3.2 空間計帳、§3.3 改善方向；IAS 官方紀錄；作者 2026 MFCS 綜述 | 完整機器歸約、Cook–Mertz 附錄逐行驗證、有限案例實作與 JACM 全文 |

## 版本與日期處理

1. 幾何 Langlands 第一篇最初提交於 2024-05-06，本版引用 [v3](https://arxiv.org/abs/2405.03599v3)，其版本日期為 2025-09-30。第五篇最初提交於 2024-09-15，本版引用 [v3](https://arxiv.org/abs/2409.09856v3)，日期為 2026-01-16。未在已讀 arXiv 頁看到正式期刊書目，因此保留 `preprint` 狀態。
2. Cut Equation 最初提交於 2024-12-30，[v2](https://arxiv.org/abs/2412.21027v2) 日期為 2026-04-06；正式 JHEP 版本另列一筆來源，出版日為 2026-06-10。兩種版本不合併成模糊的「最新論文」。
3. Williams [原始稿 v1](https://arxiv.org/abs/2502.17779v1) 日期為 2025-02-25。[2026 MFCS 作者綜述](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2026.3) 出版於 2026-08-21，參考文獻 6 提供 JACM 73(3)、Article 16 與 DOI `10.1145/3798104`。本次 ACM 頁面回傳 403，所以期刊來源標記為「書目核對」，`date` 為 null；不虛填第三方網站報導的某個六月日期。
4. IAS 學者頁沒有出版年月，因此其 `year` 與 `date` 都是 null；訪問期間另外記在 `institutionRelation`，不把訪問年誤當頁面出版年。
5. 部分 arXiv HTML 顯示重建文件的日期，可能與版本史不同；書目一律使用 arXiv abstract 頁的 submission history。

## 問題與重現範圍

原作者提出的未完成方向以 `author-stated` 記錄，並註明是該版本當時的問題，不自動宣稱在 2026-11-22 仍全部未解。本學院的新比較、實作及診斷問題標記 `editorial-proposal`。

- 幾何 Langlands 的重現單元是 torus 特例和局部證明架構；不以數值例子驗證一般範疇等價。
- Cut Equation 的四、五、六點樹圖計數 2、5、14 是獨立組合診斷；有限案例通過不代表已證明任意迴圈定理。
- 複雜度單元分開「有限測試輸出正確」「空間計帳」「漸近定理」，並且記錄省空間的時間代價。不得宣稱此成果證明 P≠PSPACE，或宣稱對所有現代硬體提供即用的記憶體壓縮。

所有來源均為機構官方頁、原作者原稿或正式出版平台。未將搜尋摘要中的非官方解說作為研究結論證據，未複製論文全文、圖像或作者程式到本專案。
