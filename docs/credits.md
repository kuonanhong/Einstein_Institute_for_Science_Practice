# 來源、署名與授權

## 架構參考

- 馬蓋先工程學院：本機版本 MacGyver_Engineering_Academy_v32；[儲存庫](https://github.com/kuonanhong/macgyver-academy)、[網站](https://kuonanhong.github.io/macgyver-academy/)。
- 華佗醫藥生醫學院：本機版本 HuaTuo_Medical_Academy_Complete_v4_1；[儲存庫](https://github.com/kuonanhong/Hua-Tuo-Medical-Biomedical-Academy/)、[網站](https://kuonanhong.github.io/Hua-Tuo-Medical-Biomedical-Academy/)。

本版延續側欄、學門目錄、逐步學習、實作與來源管理的概念；HTML、CSS、JavaScript、SVG 與理學路線重新製作。未移植參考專案的第三方照片、圖示套件、3D 模型或教材全文。

## 機構名冊

Ranking data: **Nature Index 2026 Research Leaders, Springer Nature**. [自然科學全球機構榜](https://www.nature.com/nature-index/research-leaders/2026/institution/all/natural-sciences/global)。擷取日：2026-11-15。研究資料期間：2025-01-01 至 2025-12-31。

原站數值排名標示 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)。本專案取前 500 名的名稱、排名與國家／地區，未收錄 Share 或 Count 數值；新增本地 ID、部分中文名稱、待複核的機構類型與研究進度欄位。整理後名冊保留相同授權條件，非商業、署名及相同方式分享等條件以原授權全文為準，不與本專案程式碼混用授權。

## 官方學習來源

逐筆書目、機構、網址、使用條件、查驗日期見 `data/resources.json`。本專案連結至原始教材、研究工具與資料入口；不宣稱取得全文、商標、影像或資料庫的再散布授權。公開可讀不等於可自由重製，後續匯入內容時應另記錄授權與版本。

學習路線及實作提案是本計畫編製的首期規劃，不能視為任何來源機構的官方課程、認證或背書。「愛因斯坦」為學院命名，未宣稱人物或相關機構授權或合作。

## 模型示範

單擺互動使用標準小角度線性阻尼模型，計算結果明確標示為模型預測而非實驗測量。入門參考：[MIT OpenCourseWare — Classical Mechanics](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/)。示範的適用條件、方程式與初始條件完整列於工作台。

本檔僅記錄來源與已知授權資訊，不替尚未確認權利的內容宣告新授權。


## 博士研究版 2.0.0

研究導讀由本計畫編寫，引用書目與實際閱讀範圍見data/frontier-*.json及docs/research-notes-*.md。原始論文、補充資料、圖像、模型權重和程式各依來源授權，本套件不打包外部論文全文或模型。引用的2026版本不表示已窮盡全部最新研究；作者提出的問題與編輯研究提案分開記錄。

## 第 1–25 名研究與重現版 4.0.0

本輪 25 份研究導讀由本計畫整理，逐篇來源、作者隸屬、推導假設與閱讀範圍見 `data/batch01-dossiers-*.json`。新增公開圖表來源數據及必要程式副本，以 `reproductions/` 內的授權與來源紀錄為準；不把第三方資料或程式改授本專案授權。

- Fang 等人原子陣列論文的 [Zenodo 15203442](https://zenodo.org/records/15203442) 來源數據標示 CC BY 4.0；我們新增獨立擬合與重畫產物，保留原始資料雜湊。
- He 等人的 [SEVtras 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/) 與附屬來源數據依頁面 CC BY 4.0；[作者程式](https://github.com/bioinfo-biols/SEVtras) 的 AGPL-3.0 授權與原始程式副本另附於 vendor 目錄。腳本中保留使用範圍與修改／擷取方式。
- Harvard 作者指定的 TeNPy 是公開數值依賴；版本與授權以重現報告記錄為準，不能稱作作者專用分析程式已公開。

所有重畫的研究結果圖均由本地數據分析生成，不是下載原論文圖像後宣稱重現。原始實驗、完整數值模擬及未公開資料不在本輪完成範圍內。


## 全球前沿精選 4.1.0

本輪新增 10 份原創研究導讀。各題可再散布的外部程式或資料保存在 `sources/global-frontier/G01-NNN/`，授權、原始 URL、修改情況與 SHA-256 以各題 manifest 及附屬 LICENSE 為準。期刊全文、資料、程式與模型各按原授權處理；不以論文開放授權推定外部程式或資料庫也有相同授權。
