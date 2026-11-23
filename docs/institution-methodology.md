# 全球 500 機構名冊與挖掘方法

本版採用 [Nature Index 2026 Research Leaders：自然科學、全球、所有機構](https://www.nature.com/nature-index/research-leaders/2026/institution/all/natural-sciences/global) 的前 500 名，資料期間為 **2025 年 1 月 1 日至 12 月 31 日**，初次查閱日期為 **2026 年 11 月 15 日**，2026 年 11 月 23 日再次核對榜單年份與範圍。這是有清楚範圍的研究來源名冊；不是 QS／THE 綜合大學排名，也不表示已完成 500 家機構的深度研究。

## 已完成與未完成

- 已完成：逐列擷取官方表格第 1–500 名的機構名稱、排名與國家／地區；檢查 500 筆完整、排名連續且無重複。
- 已完成：建立來源年份、查閱日期、狀態、類型初分及部分繁體中文譯名。
- 4.0 新增：第 1–25 名各有官方首頁、至少兩個研究單位、一篇代表論文導讀與首輪盤點紀錄。範圍限於所選研究群，其他研究群及全部成果仍待擴充。第 26–500 名尚未完成逐家盤點。原始排名快照的 `researchStatus` 保持「待挖掘」，`officialUrl` 為 `null`；3.0 起的實際專題進度另存於自動產生的 `exports/institution-research-ledger.json`，避免改寫原始快照。
- `verificationStatus=ranking_verified` 只表示該列在此官方榜單中得到核對，不能顯示成「研究完成」。
- `typeVerification=editorial_classification_pending_review` 表示機構類型是方便篩選的編輯初分。部分研究院也授予學位，分類須逐一複核。

本版共有 **500 家、33 個國家／地區**；初分為 438 家大學、49 家研究機構、13 家其他研究組織。原榜涵蓋政府、醫療機構與企業，故保留 `other`，不把它們改寫成大學。國家／地區文字保留原來源；中文名為閱讀輔助，不代替來源正式英文名稱。

## 如何使用排名

Nature Index 以所選出版物的論文產出計算 Count 與 Share；此榜依 Share 排列。它不校正機構規模，也不代表教學品質、所有學術產出或所有理學學科。詳見 [官方 FAQ](https://www.nature.com/nature-index/faq)。數學、統計、跨領域方法等學門應補入專業學會、研究所、開放課程與學科榜來源，並分別註明選取理由，不能將不同排名混成一個「世界總排名」。

機構 ID `ni2026-001` 至 `ni2026-500` 固定指向本版收錄列。未來加入新年份時，保留既有 ID 與歷史記錄，另建跨年份機構對照，不因排名變動重寫舊 ID。

## 逐家深挖的六個交付層

1. **身分與院系**：確認官網、研究所、院系、機構識別碼及名稱異動。
2. **學習材料**：至少一份公開課綱或課程目錄；記錄先備知識、核心概念與教材使用條件。
3. **研究脈絡**：選取實驗室與其公開研究方向；以原始論文、資料或軟體支持摘要。
4. **知識卡**：以繁體中文撰寫問題、概念、假設、方法、證據、限制及交叉學門連結。
5. **實踐單元**：提出可重現的資料分析、數值模擬或合適的實驗；清楚記錄輸入、步驟、結果與限制。
6. **複核與發布**：逐個核對引用、日期、授權、連結、圖表與摘要，才標記為已複核並匯出網站／官方帳號草稿。

每家機構不必涵蓋全部學門。應使用「機構 → 院系／實驗室 → 資源 → 知識卡 → 實踐單元」的證據鏈建立關聯，避免僅由校名推測學科強項。

目前按排名分為 20 批，每批 25 家；B01 現已完成 25 家的首輪研究群與代表論文盤點，後續從 B02 推進，並深化 B01 的原始結果重現。每批固定 ID 見 `exports/research-batches.json`。批次完成指標需分開統計「已收錄」「官網已核實」「已整理資源」「已有知識卡」「已複核」。

## 來源與授權

本版只摘錄名冊事實與排名，不複製原站敘述、圖像或論文全文。原表的數值資訊標示 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；使用或再散布本名冊的排名資料時，保留 Nature Index／Springer Nature 的來源、年份、連結、查閱日期、授權及修改說明。此部分不納入網站程式碼的 MIT 等授權。若用於商業產品，需先另外確認授權可行性。

建議署名：
> Ranking data: Nature Index 2026 Research Leaders, Springer Nature. Retrieved 2026-11-15. Names and countries retained from source; Chinese labels and institution types added editorially. Numerical data: CC BY-NC-SA 4.0.

機器可讀的來源資訊見 `data/ranking-sources.json`；名冊見 `data/institutions.json`。


## 3.0 專題證據帳冊

每列保留排名、批次、專題 ID、主要學門、作者機構關係與支持來源。`topic-evidence-linked` 表示至少一份專題有作者隸屬證據；`queued` 表示尚待盤點。`fullInstitutionReviewComplete` 目前全部為 false。首頁計數為有證據連結的不同機構數，不是完成深挖數，也不是新論文數。

母機構如 Max Planck Society、Helmholtz 與旗下研究所的關係以導讀註明，不把子單位假造成另一個榜內名次。數學論文與補充 IAS 入口可超出 Nature Index 所選期刊範圍；使用榜內機構做探索入口，不聲稱每篇選讀論文均被該榜收錄。

## 4.0 首輪機構研究與原始結果驗收

`data/batch01-institutions-*.json` 保存 25 家首輪檔案；`data/batch01-dossiers-*.json` 保存 25 篇專題。`scoped-profile-complete` 表示明確界定範圍的研究群盤點完成，`fullInstitutionReviewComplete` 仍為 false。至少兩個單位入口不代表讀完兩個單位的全部研究；論文隸屬只按原始證據連結。

`reports/original-reproductions.json` 另記部分原始結果的圖表定位、數值目標、容許誤差、公開數據版本及執行紀錄。重現成果按論文與實際驗收範圍計數，不把一篇的多個圖表當成多篇論文。獨立重算與執行作者原程式分別說明；使用 processed source data 時不宣稱已從原始儀器訊號重建整個流程。
