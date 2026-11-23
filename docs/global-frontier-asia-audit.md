# G01 亞洲四篇研究導讀：來源與分享稽核

查驗日期：2026-11-23。四篇均為新增題目；未重用 B01 的東京量子容錯、清華 scFoundation 或北大 DeePMD-kit v2。大阪使用名冊 `ni2026-094`，並保留原文 Osaka University 與名冊 The University of Osaka 的英譯差異。

| 導讀 | 名冊／學門 | 原始研究 | 方法步數／來源 |
|---|---|---|---|
| G01-007 | ni2026-016／C06 | [Cas9 與核小體，Nature Communications，2024-12-30](https://www.nature.com/articles/s41467-024-54768-z) | 5／4 |
| G01-008 | ni2026-094／C03 | [電壓控制孔內沉澱，Nature Communications，2025-02-05](https://www.nature.com/articles/s41467-025-56052-0) | 5／4 |
| G01-009 | ni2026-008／X04 | [全球湖面季節性，Nature，2025-05-28](https://www.nature.com/articles/s41586-025-09046-3) | 6／5 |
| G01-010 | ni2026-006／X02 | [SMRTnet，Nature Biotechnology，2026-01-02](https://www.nature.com/articles/s41587-025-02942-z) | 6／4 |

## 讀取範圍

東京、大阪與 SMRTnet：先以 web 搜尋／官方來源定位，再正常讀取公開期刊 HTML 的結果、方法、隸屬及資料聲明。web 直開偶有登入轉址，普通公開 URL 讀取成功；沒有使用帳號、付費牆規避或特殊權杖。暫存全文只放 `/tmp`，沒有放入分享目錄。補充資料並未全部讀完，`full-text` 僅指相關主張的正文查驗，不是完整實驗重現。

清華湖泊篇：期刊 HTML 的訂閱正文未取得，只讀摘要、公開 Extended Data Fig. 1–10、作者與資料／程式聲明；結果保留 `abstract`。實質計算定義另外查讀作者在 Zenodo v7 公開的 README，推導引用 `G01-009-R`，沒有用其他湖泊論文的 STL 定義冒充本作。Code Ocean 入口由原文確認，直接存取為 403，沒有聲稱讀過其腳本。極端旗標門檻、有效月份規則與完整超參數是待補項目。

SMRTnet 的機構來源為共同研究方清華官方新聞，另以原文完整隸屬核對北京大學汪陽明的共同通訊作者關係；不稱北大單獨主導。未找到北大自行發布的同篇新聞，也未假造網址。期刊 2026-01-07 更新是致謝補列，不是方法更新。

## 已下載、授權與完整性

每篇目錄有 `manifest.json`，形狀為 `{dossierId,checkedOn,files,notes}`；每筆外部檔案含原始 URL、license、SHA-256 與說明，供主編合併為 `sources/global-frontier/manifest.json`。各 `source-notes.md` 是自寫筆記，不計作外部資料下載。

- **東京**：`8yny.cif.gz`，519,408 bytes，原始 PDB 座標。依 [RCSB 使用政策](https://www.rcsb.org/pages/policies) 的 PDB archive **CC0-1.0**。確認 gzip 可解壓、內容以 `data_8YNY` 開始；沒有聲稱已完成接觸分析或重建。EMDB 主圖與兩半圖只核對入口，未下載。
- **大阪**：**metadata-only**。主文標示 CC-BY-NC-ND-4.0，未進一步確認 Source Data 的獨立再散布條款，因此沒有打包主文、圖表或 XLSX。兩個作者資料連結在原文 HTML 真實存在，但未讀工作表；原始資料依聲明另可向通訊作者索取。Visual Basic 儀器碼未找到公開 repo。
- **清華**：Zenodo `15536395` **v7** 的 `README.md`，15,155 bytes，**CC-BY-4.0**。直接 HTML 的 licenses 區與結構化 metadata 核實授權。保留原作者 Luoqi Li、Di Long、Yiming Wang、R. Iestyn Woolway 及來源；未修改檔案。5.5 GB 月序列和 22.9 GB 分析表未下載。登錄 publication date 為 2025-01-07，技術 created 日期為 2025-05-28，未把兩者混為同一時間；原文引用版本 DOI 是 14568609，仍須比較版本差異。
- **北大合著 SMRTnet**：作者 repo 的 `model.py`（17,003 bytes）及 `LICENSE`（1,064 bytes），固定 commit `3bb10428207cafcefa860defdd8e72cd5ea47988`，**MIT**。保留原 license／署名，沒有修改、import 或執行程式；只做 AST 語法解析。此為查驗當時 commit，不冒稱就是期刊實驗快照。程式 MIT 不自動授權原始 PDB 彙整、第三方資料或模型權重。

下載共 4 檔，涵蓋 3 篇；SHA-256 全數與 manifest 一致。沒有歸檔未授權論文全文。

## 主張與推導邊界

- 東京刻意區分 PI edge 對複合體滯留和 core-DNA 接觸對切割的影響。正文方法解析度 4.56 Å，PDB／EMDB 登錄 4.52 Å，導讀保留不一致等待確認，不任選一值。靜態切割後構形不能確定解纏先後順序。
- 大阪採原文實際的電流、化學控制及熱電偶方法，沒有虛構 PNP 模擬。Maxwell–Hall 只作無反應基準；反應時間尺度是概念說明，不冒稱已擬合通用反應速率。整流誤差為同孔多次掃描，不當成大規模獨立晶片驗證。
- 清華 `D_s=s̄/(s̄+s_a)` 是兩個標準差尺度之比例，不是方差解釋率或因果歸因；低水極端比值保留負號。README 說比例 z-test，額外區塊重抽樣是編輯提案，未聲稱作者已用。資料公開也不代表可把面積直接換為儲水量。
- SMRTnet 推論不用三級結構，但訓練正例來自 PDB。31 nt 視窗、ligand split、隨機負例、五折中位集成與 F0.5 公式分開說明；分類分數不等於 Kd，attention 不單獨證明接觸位點。細胞表型不證明唯一作用機制。

## 驗證與重現狀態

4 篇、22 個推導步、17 筆來源。每篇至少 4 來源、5 推導步、2 個結果及各自限制、2 個未解問題。沒有 `batchId` 或 `primaryDisciplineId`，使用 `collectionId: G01` 與正確 `focusDisciplineId`；institutionName 逐字對照現有名冊。全部結果、推導、閱讀路徑及機構關係引用均能在同篇解析。

已通過現有 `validateDossier`，並額外檢查 G01 身份、來源數、推導數、機構名／ID 和下載雜湊。精修後已再通過 `validateGlobalDossier` 與 `validateSourceArchive`；全站測試與發布由主編整合。資料結構通過不等於原研究通過重現：四篇皆為「研究導讀，尚未重現」。

## 主編數學精修

東京第 1／4／5 步補入共同底物分母的訊號校正、結合與切割聯合狀態的 Fréchet 界，以及有原始配對時的效應差標準誤。跨系統 Ψ 是不同端點的描述性對比，不宣稱原文因果定理。大阪末步補入反向電流低於底限時的整流下界、無有限上界情況及未刪失時的一階誤差傳遞；均明標編輯提出，未執行或冒稱作者原方法。
