# Berkeley PPI 原始結果重現嘗試（2026-11-23）

結論：**已執行真實資料上的原 PPI 校正均值與信賴區間方法，但沒有精確重現原文檢定力表格。** 本項狀態為 `not-reproduced`，不能增加「已重現論文」篇數。既有 Harvard 與 SEVtras 的兩筆報告及執行腳本未改動。

## 研究、機構與版本

研究為 Angelopoulos, Bates, Fannjiang, Jordan & Zrnic，*Prediction-powered inference*，[Science 382, 669–674 (2023)](https://doi.org/10.1126/science.adi6000)。作者 Berkeley 隸屬在 [arXiv:2301.09633v4](https://arxiv.org/html/2301.09633v4) 明示，映射 Nature Index 名冊 `ni2026-025`。v4 的程式引用指向 [ppi_py](https://github.com/aangelopoulos/ppi_py)，不是僅依舊 deprecated repo 推測。

固定官方 commit `18e80dc1a46474deb4076c0fcbe65f85733fd0f1`（2023-11-04），下載其 `ppi.py`、`baselines.py`、資料 loader、forest Notebook 與原 PDF 圖。此版本已加入 PPI++ 的可選 power tuning，故每次明確 `lhat=1`，避免把新版預設誤當 Science 原方法。原檔與完整 MIT 授權保留，資料及實際執行程式均附 SHA-256。

## 真實資料與實際方法

作者公開 `forest.npz` 僅26,032 bytes，含1,596筆實際 Y／Yhat；標籤為242個 deforestation events，有限資料平均為0.15162907268170425。沒有生成合成資料，也沒有重新訓練預測模型。資料 loader 的 Google Drive URL、下載雜湊與程式固定版本均存檔。

程式先閱讀後執行，以 AST 只擷取未修改的三個官方函式。對每個互斥切分，實際計算

```text
theta_PPI = mean(f_unlabeled) + mean(Y_labeled - f_labeled)
SE² = Var(f_unlabeled)/N + Var(Y_labeled - f_labeled)/n
CI = theta_PPI ± z_(0.975) × SE
```

方差以 `ddof=0` 對齊作者實作。另寫獨立方程實作逐個核對官方函式；這驗證本次計算是否實現原方法，不代表原文特定隨機結果已重現。

區間試驗使用固定種子20261124，n=50至500、間隔50，每個n100次，保存2,000個PPI／classical區間。檢定力試驗另用種子20261123建立100個共同排列，按作者 brentq＋xtol=1 的門檻搜尋流程執行；未挑選可使結果吻合的種子。

## 原文目標與不一致

原文 v4 Table 2 row D 的80%經驗檢定力標籤數為 PPI 21、classical 35。本次同型方法重跑得到 **PPI 26、classical 35**；原PPI標籤數不一致，沒有以任意±n容差放行。在原表n=21時本次PPI經驗拒絕率為0.76；classical n=35時為0.80。

此差異不能直接當作論文理論失效：100次Monte Carlo有抽樣誤差，原種子／RNG state未保存，而且brentq對離散、可能非單調的經驗檢定力不保證全域最小n。公開Notebook保存的輸出本身是22／32，也不是原表21／35。

另有實質版本差異：所固定Notebook把未標註預測寫為 `Yhat_total[n:]`，沒有套用同一 `rand_idx`；目前main已改為 `Yhat_total[rand_idx[n:]]`。本次依論文設計使用互斥補集並明示這項修正，不把它說成未修改的Notebook重播。官方統計函式本身未更動。

## 原圖與基線診斷

作者原 PDF 圖已渲染與目視核對，並讀其向量座標：以橫軸0.1、0.2刻度校準，圖中真值為0.15162907351924082、imputed 95% CI為[0.06513944647299255,0.09150215876141338]。直接由資料及作者classical函式重算為真值0.15162907268170425、CI [0.06513944558558496,0.0915021584244401]；差值均小於1e−8的PDF座標精度容差。

作者 imputed baseline 的定義是 `classical_mean_ci(Yhat > 0.5, alpha=0.05)`，以閾值0.5轉成硬標籤，其平均約0.0783；它與直接平均預測機率 `mean(Yhat)≈0.1541` 是不同量，不能混淆。

這說明本次取得的資料與作者原圖的確定性部分相符，**只核對資料真值與未校正基線，不構成PPI校正方法原始結果通過**。原圖綠色PPI區間的隨機切分無法由PDF復原，沒有將圖上端點當作可重跑的實驗輸入。

## 交付與限制

- `reports/ppi-reproduction.json`：同原始結果報告schema，保留兩個失敗檢查與明確 `not-reproduced`。
- `reproductions/ppi/results/intervals.csv`：2,000個實際區間及是否涵蓋有限資料平均。
- 寬度／覆蓋摘要、檢定力曲線CSV與本次圖：保留新固定種子方法實驗，圖中標示原表未完全吻合。
- 固定程式、公開資料、來源manifest與授權：均在 `reproductions/ppi/`，執行時不連網。

未重蒐集衛星／實地資料、未重訓森林模型。覆蓋率僅為對有限資料平均的再抽樣診斷，不能外推為任何新母體保證。公開loader未附額外資料專屬授權，本專案保留來源，不把程式MIT擴張為第三方資料重新授權。

整合階段獨立閱讀腳本後再執行一次：2026-11-23T00:42:56.935993+00:00，PPI／classical 仍為26／35，公式差為8.33e−17；程序exit0，科學原表比對狀態維持not-reproduced。
