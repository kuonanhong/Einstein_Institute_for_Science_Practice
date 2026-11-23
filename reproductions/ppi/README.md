# PPI 真實資料重跑：原表尚未完全重現

本次使用 Angelopoulos et al. 的 *Prediction-powered inference*（Science 2023，DOI [10.1126/science.adi6000](https://doi.org/10.1126/science.adi6000)）公開森林資料，實際執行作者的校正均值與信賴區間函式。資料不是合成教材。

狀態為 **`not-reproduced`**。原文 [arXiv v4 Table 2 row D](https://arxiv.org/html/2301.09633v4) 記錄 PPI／classical 所需標籤數 21／35；本次預定種子重跑得到 26／35。方法函式與原方程數值一致，仍不足以宣稱已精確重現原表。

```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/ppi/scripts/reproduce_ppi_forest.py
```

腳本只更新 `reports/ppi-reproduction.json` 與 `reproductions/ppi/results/`。不會改動前兩篇已通過的報告。需要 numpy、scipy、statsmodels、matplotlib、pypdf；實際版本存於報告。CPU 執行，不連網、不安裝套件、不重訓森林模型。

## 方法與版本邊界

- v4 原文引用 [ppi_py](https://github.com/aangelopoulos/ppi_py)。本次固定 2023-11-04 commit `18e80dc1a46474deb4076c0fcbe65f85733fd0f1`，明確傳入 `lhat=1` 使用原始 PPI；不採 PPI++ 的預設 power tuning。
- 先閱讀函式，再用 AST 擷取未修改的 `ppi_mean_pointestimate`、`ppi_mean_ci`、`classical_mean_ci`。其他套件頂層程式不執行。
- 官方 `forest.npz` 共 1,596 筆 Y／Yhat，26,032 bytes。固定資料 SHA-256，使用 `allow_pickle=False`。Y 為實際標籤，Yhat 為作者快取預測。
- 舊筆記本未保存抽樣種子，且該快照的 `Yhat_total[n:]` 未使用同一 `rand_idx`，與論文互斥抽樣設計不同。本次使用 `rand_idx[n:]`，並明示這是按原方法重跑，不是原筆記本逐格重播。
- 區間實驗種子 20261124：n=50,100,…,500，各100次。檢定力實驗種子 20261123：100個共同排列，依作者 brentq、xtol=1 流程求80%門檻。沒有搜尋「剛好重現21」的種子。
- 對作者 PDF 的有限資料真值與 imputed baseline 端點亦有數值核對。這兩項只證明資料／基線吻合，**不作為 PPI 校正結果已重現的證據**。

`results/intervals.csv` 保存2,000個實際區間，另存寬度／覆蓋摘要、檢定力曲線與圖。覆蓋是對公開有限資料平均的再抽樣診斷，不是新母體保證。報告完整保留失敗檢查與不一致，退出碼0僅表示腳本完整完成，並不表示原結果驗收通過。

## 來源與授權

`vendor/science/LICENSE` 是官方 MIT 授權，copyright (c) 2023 Anastasios Angelopoulos；原始碼、筆記本、原圖均未改寫，依該授權保存。此適配腳本亦以 MIT 授權提供，保留上游授權與署名。

官方資料 loader 指向公開 Google Drive `1Vqi1wSmVnWh_2lLQuDwrhkGcipvoWBc0`；`science-manifest.json` 保存此來源、所有下載檔與 SHA-256。上游 loader 沒有另列資料專屬授權，不把程式 MIT 授權冒稱為第三方森林觀測的重新授權。資料原研究為 Bullock et al. (2020) 與 Sexton et al. (2013)，詳見作者 Notebook 開頭來源。

`vendor/forest/` 與 `data/forest/data.csv` 是早期 deprecated repo 的可行性查閱資料；未用於報告計算。保留它們可核對早期有限母體版本與 Science v4 的差別。正式執行只用 `vendor/science/`、`data/forest.npz` 與 `science-manifest.json` 指定輸入。

沒有打包 Science 或 arXiv 論文全文。審計說明見 `docs/ppi-reproduction-audit.md`。
