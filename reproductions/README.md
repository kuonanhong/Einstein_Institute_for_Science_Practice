# 三篇公開資料分析：兩篇局部重現，一篇保留差異

這裡從作者公開的 **processed source data** 重算可對照原文的數值。不是合成教材測試，也不等於重現原始實驗或整篇研究。

| 研究與 Nature Index 名冊機構 | 主比較 | 執行方式 |
| --- | --- | --- |
| Fang et al., Science (2025)；Harvard `ni2026-012` | Fig. 4D 二維臨界指數，原文 Δ=0.59 | 獨立 SciPy 擬合作者兩尺寸共 28 個實驗點；作者只公開 TeNPy 依賴連結，沒有專用擬合腳本 |
| He et al., Nature Methods (2023 online / 2024 issue)；CAS `ni2026-001`、UCAS `ni2026-003` | 混合、MSC、293F 樣本 ESAI，原文 320%、369%、274% | 由 74,085 筆作者液滴標籤重新計數，執行未修改的作者 `ESAI_celltype` 函式 |

另有 Berkeley PPI 的真實森林資料重跑：1,596 筆資料、2,000 個區間。原表 PPI／classical 為 21／35，本次為 26／35，因此保留 **not-reproduced**，不計入通過篇數。方法、版本與未知種子見 [PPI 說明](ppi/README.md)。全部三筆合併匯出為 `exports/original-reproductions.json`。

從專案根目錄重跑全部三篇（退出碼成功僅表示腳本完整執行；科學驗收狀態見報告）：

```sh
python3 reproductions/run_all.py
```

僅重跑前兩篇：

```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/scripts/reproduce_original_results.py
```

若尚無相同分析環境，可先以 Python 3.9 建立獨立環境並安裝本次實際使用版本（安裝階段需要網路）：

```sh
python3.9 -m venv .venv-reproduction
. .venv-reproduction/bin/activate
python -m pip install -r reproductions/requirements-tested.txt
```

此檔固定直接依賴；作業系統、BLAS 及間接依賴沒有容器化鎖定，跨平台按報告科學容差驗收，不保證所有浮點位元相同。

執行只使用本機 CPU，不連網、不安裝套件、不重訓模型。前兩篇需要 numpy、scipy、pandas、openpyxl、matplotlib；PPI 另需 statsmodels 與 pypdf。實際版本寫入 `reports/original-reproductions.json`。不需要 scanpy 或 TeNPy 執行環境。

腳本先比對輸入 SHA-256，才讀取資料；執行報告另外保存本次真正執行腳本與必要 vendor 函式的 SHA-256。結果包含數值比較、CSV、再分析圖與執行環境。`download-manifest.json` 保存所有下載檔的來源、固定版本與雜湊；檔案總量約 10 MB。

資料與程式先閱讀後執行。為避免引入未使用的 scanpy 模組與頂層副作用，腳本從固定的 SEVtras 原檔中僅擷取 `ESAI_celltype` 的 Python AST，函式內容不改寫；以具有 `obs`／`obsm` 的最小介面傳入原資料。這只計算樣本總體 ESAI，未執行原始 EM 識別或細胞來源 deconvolution。

局部成功的邊界：Harvard 原文 Δ 的 0.09 不確定度未重現，0.005 的點估計容差只來自刊登位數。SEVtras 的兩單獨樣本算術平均與原文 322% 有差異，明列 `unresolvedComparisons`，不計入三個主結果的通過狀態。完整審計見 `docs/original-reproduction-audit.md`。

授權與署名見 [license/NOTICE.md](license/NOTICE.md)。未打包 Science 論文全文；公開資料與官方程式保留各自授權。
