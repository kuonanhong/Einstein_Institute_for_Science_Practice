# G01 Americas 來源與內容核對

核對日期：2026-11-23。此輪三篇均為博士研究導讀，沒有新增「原始結果已重現」項目。每篇六步推導、至少四份一手來源。只更動本輪三篇內容、各自來源目錄與本稽核文件。

| 專題 | 主要機構 | 原作 | 狀態 |
|---|---|---|---|
| G01-001 | Stanford；原文亦有 Berkeley 作者 | Evo，Science 2024，10.1126/science.ado9336 | 讀作者稿相關方法／Fig. 5；保存作者程式，只有函式單元檢查 |
| G01-002 | UC Berkeley | COF-999，Nature 2024，10.1038/s41586-024-08080-x | 核對摘要、可檢索方法、作者署名及正式更正；保存 DFT 結構 |
| G01-003 | Stanford | 原子集合圖態，Nature Physics 2024，10.1038/s41567-024-02407-1 | 核對期刊方法、作者稿見證推導；保存實驗資料存檔 |

## 作者與版本

Evo 的 Stanford／Berkeley 關係由原文作者隸屬、Stanford 工學院及 Arc 官方報導交叉確認。Arc 是獨立機構。只用 Evo 1 的 2024 commit `15bb34bf85cf84539b9cf60097a7cdc2646eec56`，未將目前 repo 裡 Evo 1.5、後續基因體生成或 Evo 2 內容算入本論文。README 已提到 projection 修正，實際原圖重現還須對齊 checkpoint revision。

COF 作者包括 Berkeley 材料實驗與跨機構計算合作；Humboldt 與 Chicago 作者未併入 Berkeley。主文 2024-10-28 修改 Fig. 3c 軸刻度；2024-12-04 更正 DOI `10.1038/s41586-024-08464-z` 替換補充 SEM 圖並修正補充圖單位。導讀明確要求使用更正後版本。未打包受限論文全文。

圖態依 2024 期刊署名：四人都屬 Stanford，Kunkel 與 Schleier-Smith 另有 SLAC 隸屬。作者稿與 Zenodo 資料比期刊早；資料版本 1.0.0（2023-03-02）不能假稱已逐圖與 2024 終版相同。

## 實際取得的作者檔案

各題 `sources/global-frontier/G01-NNN/manifest.json` 記錄 URL、SHA256、授權及用途。外部下載共五個主要檔案：

- G01-001：未修改 `scoring.py`、原 README（僅改名 `README.upstream.md`）、完整 LICENSE。三檔 Git blob SHA 均與固定 commit 相符。Apache-2.0，Copyright 2024 Team Evo。
- G01-002：`DFT_optimized_structures.zip`，77,166 bytes，Zenodo 13382234 v1，CC BY 4.0。原 MD5 `5772142ac8520884a9d04925bd50d649` 已核對；內含 11 個乾態／濕態／pristine CIF 結構。未重新計算 DFT 能量。
- G01-003：`engineering_graph_states_data.zip`，357,407 bytes，Zenodo 7693696 v1.0.0，CC BY 4.0。原 MD5 `eb6d984c2b42ce6152dd42396a5462c6` 已核對；內含 csv、notebook、formatting.py 及作者存檔中的 pyc。只讀 ZIP 目錄，未執行其中任何程式。

兩份 Zenodo JSON metadata 留作授權與來源證據。`archive-inventory.json`、NOTICE、manifest、函式診斷均為本次新增的編輯產物，不計作外部研究資料，也不是作者實驗結果。ZIP 未改寫、未解壓執行。

## 已完成的數值檢查與未完成事項

可重跑：`python3 sources/global-frontier/G01-001/check_scoring.py`。

此腳本只以 AST 取出作者 `logits_to_logprobs`，在 CPU、torch 1.10.2 以兩個人工 token 預測核對 BOS 位移及 log-softmax。結果 `[-1.4401896985611953, -0.44018969856119533]`，與獨立逐項公式最大誤差 `5.551115123125783e-17`，check 通過。`function-check.json` 帶作者檔 SHA256，並明示 `paperResultReproduced: false`。沒有 DNA 輸入、模型權重、功能指標或生物實驗。沙箱內 pyarrow 的 CPU sysctl 警告不影響 exit 0。

圖態公式已再核對：原文讀出為 `qφ=x cosφ−p sinφ`，所以 `qφ=−sinφ(p−cotφ x)`，`λ=cotφ`，沒有把其他 pump-phase 慣例中的倍角直接套入。O 的列為正交模態，因此 `A=OᵀΛO`。正規化包含對比度 C，四邊形完全可分界為 `2√2/3`；突破此界不等於證明真正四方糾纏或容錯。

COF 的 DFT ΔE 明列為電子能，不冒稱自由能／再生熱；原始突破曲線物料衡算與週期淨移除仍是後續工作。Evo 的長脈絡分數不等於因果功能，生成的合理基因組組織不等於整個生成基因體存活。

三篇均通過 `validateGlobalDossier`，三份 manifest 通過 `validateSourceArchive`，包括檔案 SHA256。全站建置、前端測試與 GitHub 發布由主編整合執行。
