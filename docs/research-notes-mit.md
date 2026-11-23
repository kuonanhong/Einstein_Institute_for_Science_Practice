# MIT 博士前沿專題：查驗紀錄

查驗日：2026-11-22。資料檔：`data/frontier-mit.json`。三篇皆為「研究導讀，尚未重現」，不代表完成原始實驗、全量基準或計算。每篇約 1,600–1,700 個中文字，不含來源中繼資料。

## F-MIT-01：五層石墨烯的分數量子反常霍爾態

- [Nature 實驗論文，2024-02-21](https://www.nature.com/articles/s41586-023-07010-7)：由搜尋索引查得摘要、作者與延伸圖說，並以 [PubMed](https://pubmed.ncbi.nlm.nih.gov/38383622/) 交叉核對。直接頁面遇重新導向，證據層級保留為 `abstract`，未聲稱讀完實驗方法或逐圖驗證原始數據。
- [理論作者稿 v3](https://arxiv.org/html/2311.03445v3)：讀取主文模型、Hartree–Fock、自旋及精確對角化附錄。出版狀態、日期與 DOI 由 [APS](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.133.206502) 及 [MIT DSpace](https://dspace.mit.edu/handle/1721.1/157541) 核對。v3 修訂日期依 arXiv 紀錄為 2024-09-14；頁面另有 HTML 生成日期，不當作論文出版日期。
- [MIT 實驗報導](https://news.mit.edu/2024/electrons-become-fractions-graphene-study-finds-0221)與[MIT 理論報導](https://news.mit.edu/2024/how-can-electrons-can-split-into-fractions-1118)僅用於機構與研究脈絡。

編輯檢查：區分單粒子 Chern 能帶與多體拓樸序；沒有將分數霍爾量測升格為非阿貝爾任意子的直接證據。全極化只是受限基線；保留作者附錄的自旋競爭提示。自建重現流程中的收斂閾值及小系統規模是編輯建議，不是作者已執行的結果。原始完整程式與量測資料尚未取得。

## F-MIT-02：Boltz-2 的親和力預測

- [作者提供的 55 頁原稿](https://jeremywohlwend.com/assets/boltz2.pdf)：讀取資料整理、模型架構、基準、限制章與表 11–12；以 [PubMed 紀錄](https://pubmed.ncbi.nlm.nih.gov/40667369/) 核對作者、DOI、日期和預印本狀態。bioRxiv 原頁存取遇 403，因此提供作者本人的 PDF 連結。
- [官方程式庫](https://github.com/jwohlwend/boltz)：確認 README 的輸入輸出、連續值與二元值區別，未安裝或執行。當日 README 仍有 Boltz-2 評估及訓練更新待發布提示；不把開源推論工具等同完整重訓可重現性。
- [MIT Jameel Clinic 2026-09-08 報導](https://jclinic.mit.edu/gabriele-corso-2026-innovators-under-35/)：確認機構關係，不把採用率、獎項或公司宣傳當準確性證據。

編輯檢查：不同實驗終點不得無條件換算為自由能；來源宣稱的計算加速並非本機測試。原文基準的數值皆標明作者報告，讀者可看到同一模型在不同測定上的落差。提議的骨架／時間切分、失敗歸因和指紋基線屬本導讀的可執行研究設計，尚未產生性能結果。

## F-MIT-03：TAQ 全固態有機正極

- [2024 ACS 原始論文](https://pubs.acs.org/doi/10.1021/acscentsci.3c01478)：已查摘要與書目，ACS 全文直接請求遇 403，按 `abstract` 使用。
- [2026 ACS 原始論文的 PMC 全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13220202/)：讀取作者機構、配方系列、容量與倍率、EIS、GITT及結構結果。補充資料 PDF 與原始曲線未下載，因此未製造未報實驗條件或以圖說當原始資料。
- [MIT News 2024-01-18 報導](https://news.mit.edu/2024/cobalt-free-batteries-could-power-future-cars-0118)：支援研究起源。2026 續篇的 Dincă 署名 Princeton；兩名共同作者署名 MIT，`institutionRelation` 已明確區分。

編輯檢查：活性材料、複合正極、整電池的容量與能量分母分開；最高容量與最快充放電不可自動組成同一工作點。阻抗擬合的擴散參數是模型依賴推論，不視為唯一機制證明。所有積分、數位化與擬合仍是待執行計畫。

## 機器檢查

- 根節點為 JSON array，固定 3 題，ID 為 `F-MIT-01` 至 `F-MIT-03`。
- 每題有原始論文／預印本及機構來源，共 10 筆來源；所有 DOI、URL、出版年與讀取範圍保留。
- `results`、`openQuestions`、`readingPath` 的來源 ID 皆指向本題的來源物件。
- `disciplineIds` 皆存在於既有 40 學門。
- 公式使用 Unicode；`inputs`、`compute`、`scope`、`expectedOutcome` 為字串；方法、步驟、診斷及交付項目為字串陣列。
- 作者提出的問題標為 `author-stated`；導讀新增研究設計標為 `editorial-proposal`。沒有創造已重現結果。
