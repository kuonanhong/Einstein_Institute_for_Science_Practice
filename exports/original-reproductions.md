# 原始結果重現紀錄

## 部分原始結果重現

### Harvard：由原始圖表數據重算二維臨界指數

原始論文：Probing critical phenomena in open quantum systems using atom arrays (https://doi.org/10.1126/science.adq0278)
驗收位置：Fig. 4D；arXiv:2402.15376v2，Critical Correlations in 2D；Zenodo 15203442/FIG4d.xlsx
狀態：partial-original-result-reproduced
方法：獨立 SciPy 非線性最小平方法再分析，非執行作者專用程式。讀取兩個實驗 sheet 的全部 28 點，以表內 error 作對角標準差、兩尺寸共用振幅與 Δ；另做無權重敏感度檢查。Guide_Curve 僅用於資料完整性檢查，沒有拿已擬合曲線代替實驗點。作者所指定 TeNPy 依賴原碼已保存並閱讀，但本次沒有重跑 DMRG／TDVP。
範圍：僅重現 Fig. 4D 的 Δ 點估計，並檢查已公開的實驗與 DMRG 表列值一致性；屬作者 processed source data 的局部原結果再分析。

```json
{
  "target": {
    "locator": "Fig. 4D；arXiv:2402.15376v2，Critical Correlations in 2D；Zenodo 15203442/FIG4d.xlsx",
    "description": "7×7 與 9×9 bulk 實驗相關函數同時以 C(r)=A r^(−2Δ) 擬合，核對原文點估計 Δ=0.59。",
    "expected": {
      "delta": 0.59,
      "publishedOneSigmaUncertainty": 0.09
    },
    "tolerance": {
      "roundingTolerance": 0.005
    },
    "toleranceReason": "Δ 點估計以兩位小數刊登，因此以半個末位數 0.005 驗收；0.09 為原文總體一標準差，未用作放寬點估計容差。",
    "uncertaintyNotReproduced": true
  },
  "observed": {
    "delta": 0.5890374130264011,
    "amplitude": 0.18019069732303353,
    "absoluteDeltaDifference": 0.0009625869735988557,
    "pointsByArray": {
      "7x7_Bulk_Data": 12,
      "9x9_Bulk_Data": 16
    },
    "weightedResidualChiSquare": 9.443506272350703,
    "nominalDegreesOfFreedom": 26,
    "diagonalOnlyFitStandardError": 0.029038825115576292,
    "unweightedSensitivityDelta": 0.5890552689280453,
    "guideCurveDeltaIntegrityDiagnostic": 0.5900000000000005,
    "maxExperimentalDMRGDifferenceInPublishedErrorUnits": 0.6733901419328462,
    "uncertaintyNotReproduced": true
  },
  "checks": {
    "input_sha256_matches_manifest": true,
    "all_28_experimental_points_used": true,
    "radii_and_errors_strictly_positive": true,
    "delta_matches_published_rounding": true,
    "guide_curve_has_published_exponent": true,
    "all_experimental_points_within_one_published_error_of_dmrg": true
  },
  "unresolvedComparisons": []
}
```

程式來源（dependency-only）：https://github.com/tenpy/tenpy
固定版本：b5408eaf11d3f3ed8fc71de96a8b681c8e4c7c04
授權：Apache-2.0
作者 simulation_code_links.txt 指向 TeNPy 通用框架；v1.0.6 僅為本次保存的可核對快照，非作者聲明的原研究版本，亦未在本次執行。作者專用分析／擬合程式未公開。

本機執行程式：
- reproductions/scripts/reproduce_original_results.py：c21e3dea94f0015cd3245d95cbf0e6c522d7396d65a3373bb0b825210e81b63b

- 資料：https://zenodo.org/api/records/15203442/files/FIG4d.xlsx/content
  檔案：reproductions/data/open-quantum-15203442/FIG4d.xlsx
  SHA-256：3f459a99784c6bddb03fc55bac764cfac4f8dcf9a21a0b050bc38ca66ef6c205
- 資料：https://zenodo.org/api/records/15203442/files/simulation_code_links.txt/content
  檔案：reproductions/data/open-quantum-15203442/simulation_code_links.txt
  SHA-256：81485cfb8280cc9304e05a5ab46e3546f230e77690a391006172dd9c81df2d2f

重跑：
```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/scripts/reproduce_original_results.py
```

執行：2026-11-23T00:10:24.450838+00:00

實際環境：
```json
{
  "python": "3.9.12",
  "system": "Darwin",
  "machine": "x86_64",
  "numpy": "1.26.1",
  "scipy": "1.11.3",
  "pandas": "1.4.2",
  "openpyxl": "3.0.9",
  "matplotlib": "3.5.1",
  "device": "CPU",
  "networkDuringExecution": false
}
```

限制：Raw atom logicals 須向作者索取，未公開取得；未重做原子實驗、postselection、bootstrap、跨距離協方差或 DMRG。對角擬合標準誤不是原文 0.09，不能宣稱重現原文不確定度。加權、共同振幅為透明的獨立分析選擇，作者未提供專用擬合腳本。
產物：reproductions/results/harvard-figure4d-points.csv, reproductions/results/harvard-figure4d-reanalysis.png

### CAS／UCAS：由原始液滴標籤重算三樣本 ESAI

原始論文：SEVtras delineates small extracellular vesicles at droplet resolution from single-cell transcriptomes (https://doi.org/10.1038/s41592-023-02117-1)
驗收位置：Results: Deconvoluting sEV secretion activity across various cell types；Fig. 3；來源表 Extend. 6b，交叉核對 Fig. 3a/3b、Extend. 6a
狀態：partial-original-result-reproduced
方法：執行作者固定 commit 的 ESAI_celltype 原函式。先閱讀原檔，僅用 AST 編譯該函式；將來源表 74,085 筆原始圖表液滴標籤分為 sEV 與 cell，保留樣本欄位並以單一 aggregate stratum 計算樣本 ESAI。obs／obsm 是最小相容資料介面；沒有重新推論細胞來源、訓練模型或生成合成資料。另以不同 source sheets 交叉核對計數。
範圍：僅重現三個樣本 ESAI 的計數比率主結果；原文單獨樣本平均 322% 明列未重現。這是公開 processed source data 與作者計算函式的局部原結果重現。

```json
{
  "target": {
    "locator": "Results: Deconvoluting sEV secretion activity across various cell types；Fig. 3；來源表 Extend. 6b，交叉核對 Fig. 3a/3b、Extend. 6a",
    "description": "從逐液滴已處理標籤重新計數，以作者函式計算樣本 ESAI=100×sEV droplets/cell droplets；主驗收為 MSC 369%、293F 274%、混合 320%。",
    "expected": {
      "ESAI_percent": {
        "MSCcell": 369,
        "293Fcell": 274,
        "MSCF1": 320
      }
    },
    "tolerance": {
      "absolutePercentagePoints": 0.5
    },
    "toleranceReason": "原文三個樣本比率均刊登為整數百分比，因此容差為 0.5 個百分點；兩個單獨樣本平均 322% 另外列為未重現比較。"
  },
  "observed": {
    "ESAI_percent": {
      "MSCcell": 368.7856870955462,
      "293Fcell": 273.5385144429161,
      "MSCF1": 319.57936147677407
    },
    "counts": {
      "MSCcell": {
        "sEVContainingDroplets": 19376,
        "cellContainingDroplets": 5254
      },
      "293Fcell": {
        "sEVContainingDroplets": 15909,
        "cellContainingDroplets": 5816
      },
      "MSCF1": {
        "sEVContainingDroplets": 21121,
        "cellContainingDroplets": 6609
      }
    },
    "absoluteDifferencesPercentagePoints": {
      "MSCcell": 0.21431290445377726,
      "293Fcell": 0.46148555708390404,
      "MSCF1": 0.4206385232259322
    },
    "meanOfTwoSingleSampleESAI_percent": 321.1621007692312,
    "sourceRows": 74085,
    "upstreamFunction": "SEVtras/functional.py:140-162 ESAI_celltype (unmodified AST)"
  },
  "checks": {
    "input_sha256_matches_manifest": true,
    "official_function_extracted_without_modification": true,
    "all_74085_source_rows_accounted_for": true,
    "independent_figure3a_counts_agree": true,
    "independent_mixture_sheets_agree": true,
    "MSCcell_matches_published_rounding": true,
    "293Fcell_matches_published_rounding": true,
    "MSCF1_matches_published_rounding": true
  },
  "unresolvedComparisons": [
    {
      "locator": "Results 同段：兩個單獨樣本 ESAI 平均值",
      "expected": {
        "mean_ESAI_percent": 322
      },
      "observed": {
        "mean_ESAI_percent": 321.1621007692312,
        "absoluteDifferencePercentagePoints": 0.8378992307688122
      },
      "tolerance": {
        "absolutePercentagePoints": 0.5
      },
      "reason": "公開計數的兩比率算術平均未落於 322% 的整數四捨五入區間。若先取整為 369%、274%，再平均 321.5% 並取整會得到 322%；這只是可能解釋，原文未明示此流程，仍不算已驗證，未用該假說取代原始計數結果。",
      "status": "not-reproduced"
    }
  ]
}
```

程式來源（author-implementation）：https://github.com/bioinfo-biols/SEVtras
固定版本：dfd2c7f2db3bfdf9b47e9a7592920dc1269c4313
授權：AGPL-3.0
執行官方 functional.py 的 ESAI_celltype 原函式，依公開來源液滴標籤建立最小 obs／obsm 介面；未安裝或執行完整 scanpy／EM pipeline。

本機執行程式：
- reproductions/scripts/reproduce_original_results.py：c21e3dea94f0015cd3245d95cbf0e6c522d7396d65a3373bb0b825210e81b63b
- reproductions/vendor/sevtras/SEVtras/functional.py：d5506d062000d0fbe4be8b3f5987571cfe7467f854d46e91b082ad06450d38d4

- 資料：https://static-content.springer.com/esm/art%3A10.1038%2Fs41592-023-02117-1/MediaObjects/41592_2023_2117_MOESM6_ESM.xlsx
  檔案：reproductions/data/sevtras/41592_2023_2117_MOESM6_ESM.xlsx
  SHA-256：29021c588d4f125bb45ee9656823c83eb1170705a85a2ed4cb14400cb76ac79a

重跑：
```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/scripts/reproduce_original_results.py
```

執行：2026-11-23T00:10:24.450838+00:00

實際環境：
```json
{
  "python": "3.9.12",
  "system": "Darwin",
  "machine": "x86_64",
  "numpy": "1.26.1",
  "scipy": "1.11.3",
  "pandas": "1.4.2",
  "openpyxl": "3.0.9",
  "matplotlib": "3.5.1",
  "device": "CPU",
  "networkDuringExecution": false
}
```

限制：從作者完成標註的液滴資料起算，未從 FASTQ／原始 UMI 重跑 EM 識別、UMAP、細胞來源 deconvolution 或 ESAI_c，也不驗證臨床預測。公開來源可支持三個樣本比率，不能補足未公開中間步驟或解釋平均值差異。
產物：reproductions/results/sevtras-esai-recomputed.csv, reproductions/results/sevtras-esai-reanalysis.png

### Berkeley：真實森林資料的 PPI 校正估計與區間重跑，原表尚未完全一致

原始論文：Prediction-powered inference (https://doi.org/10.1126/science.adi6000)
驗收位置：arXiv:2301.09633v4 Table 2 row D、Section 3.4；作者 examples/forest.ipynb 的 power experiment
狀態：not-reproduced
方法：在1596筆公開真實Y/Yhat上，AST載入已閱讀的官方統計函式，以lhat=1計算校正均值與95% CI。先做10種n各100次獨立記錄的抽樣，再以另一固定種子產生100個共同排列、同一排列互斥前後段，照作者brentq流程求80%檢定力門檻。每個PPI區間與論文公式獨立實作核對；另外核對原PDF確定性真值及imputed baseline，後兩項不當作PPI結果通過依據。
範圍：已實際重跑原PPI校正估計與CI方法的真實資料實驗；通過數值公式一致性與資料/基線核對，但未精確重現原表的PPI標籤數，不列為已重現論文。

```json
{
  "target": {
    "locator": "arXiv:2301.09633v4 Table 2 row D、Section 3.4；作者 examples/forest.ipynb 的 power experiment",
    "description": "以原始 λ=1 PPI 校正均值／信賴區間，對 H0: deforestation≤0 取得80%經驗檢定力所需的標籤數；原表 PPI 21、classical 35。",
    "expected": {
      "PPI_sample_size": 21,
      "Classical_sample_size": 35
    },
    "tolerance": {
      "exactIntegerMatch": 0
    },
    "toleranceReason": "目標是特定已刊登整數結果，未以任意容差把新隨機切分的差異包成成功；原抽樣種子未保存，故方法運算正確也不等於原結果精確重現。"
  },
  "observed": {
    "datasetN": 1596,
    "deforestationEvents": 242,
    "finiteDataMean": 0.15162907268170425,
    "predictionMean": 0.15410409631808944,
    "imputed95PercentCI": [
      0.06513944558558496,
      0.0915021584244401
    ],
    "imputedBaselineDefinition": "classical_mean_ci(Yhat > 0.5, alpha=0.05); hard-label mean, not mean(Yhat)",
    "imputedHardLabelMean": 0.07832080200501253,
    "authorVectorFigureDiagnostics": {
      "truth": 0.15162907351924082,
      "imputedCI": [
        0.06513944647299255,
        0.09150215876141338
      ],
      "coordinatePrecisionAbsoluteTolerance": 1e-8,
      "scope": "僅核對作者圖的確定性真值／imputed baseline；不代表 PPI 校正區間已重現。"
    },
    "powerRootSampleSizes": {
      "PPI_lambda1": 26,
      "Classical": 35
    },
    "empiricalPowerAtOriginalPPIN21": 0.76,
    "empiricalPowerAtOriginalClassicalN35": 0.8,
    "maxAuthorFunctionVsOriginalEquationCIErr": 8.326672684688674e-17,
    "resamplingSummary": [
      {
        "method": "PPI_lambda1",
        "n": 50,
        "meanWidth": 0.16738779823721375,
        "empiricalCoverage": 0.94
      },
      {
        "method": "Classical",
        "n": 50,
        "meanWidth": 0.194779021714292,
        "empiricalCoverage": 0.93
      },
      {
        "method": "PPI_lambda1",
        "n": 100,
        "meanWidth": 0.11859169156443543,
        "empiricalCoverage": 0.94
      },
      {
        "method": "Classical",
        "n": 100,
        "meanWidth": 0.1373490345287229,
        "empiricalCoverage": 0.94
      },
      {
        "method": "PPI_lambda1",
        "n": 150,
        "meanWidth": 0.0969930573507235,
        "empiricalCoverage": 0.93
      },
      {
        "method": "Classical",
        "n": 150,
        "meanWidth": 0.11313354601297934,
        "empiricalCoverage": 0.93
      },
      {
        "method": "PPI_lambda1",
        "n": 200,
        "meanWidth": 0.08620121515262821,
        "empiricalCoverage": 0.96
      },
      {
        "method": "Classical",
        "n": 200,
        "meanWidth": 0.09787469737182324,
        "empiricalCoverage": 0.94
      },
      {
        "method": "PPI_lambda1",
        "n": 250,
        "meanWidth": 0.07838174150669902,
        "empiricalCoverage": 0.99
      },
      {
        "method": "Classical",
        "n": 250,
        "meanWidth": 0.08839269386755735,
        "empiricalCoverage": 0.97
      },
      {
        "method": "PPI_lambda1",
        "n": 300,
        "meanWidth": 0.07179565097048173,
        "empiricalCoverage": 0.96
      },
      {
        "method": "Classical",
        "n": 300,
        "meanWidth": 0.0809690128928392,
        "empiricalCoverage": 0.95
      },
      {
        "method": "PPI_lambda1",
        "n": 350,
        "meanWidth": 0.06753888057866543,
        "empiricalCoverage": 0.98
      },
      {
        "method": "Classical",
        "n": 350,
        "meanWidth": 0.07489395319766745,
        "empiricalCoverage": 0.95
      },
      {
        "method": "PPI_lambda1",
        "n": 400,
        "meanWidth": 0.06391762117340899,
        "empiricalCoverage": 0.98
      },
      {
        "method": "Classical",
        "n": 400,
        "meanWidth": 0.06999546188915468,
        "empiricalCoverage": 0.97
      },
      {
        "method": "PPI_lambda1",
        "n": 450,
        "meanWidth": 0.061201067220667114,
        "empiricalCoverage": 0.99
      },
      {
        "method": "Classical",
        "n": 450,
        "meanWidth": 0.06629764478629116,
        "empiricalCoverage": 0.97
      },
      {
        "method": "PPI_lambda1",
        "n": 500,
        "meanWidth": 0.05883892006291375,
        "empiricalCoverage": 1
      },
      {
        "method": "Classical",
        "n": 500,
        "meanWidth": 0.0629627639126539,
        "empiricalCoverage": 0.98
      }
    ],
    "parameters": {
      "alpha": 0.05,
      "trials": 100,
      "lambda": 1,
      "powerSeed": 20261123,
      "intervalSeed": 20261124,
      "unlabeledSelection": "same permutation complement",
      "brentqXtol": 1
    }
  },
  "checks": {
    "source_hashes_verified": true,
    "real_author_labels_and_predictions_not_synthetic": true,
    "labeled_and_unlabeled_are_disjoint": true,
    "original_lambda1_equations_match_author_function": true,
    "finite_data_mean_matches_author_vector_figure": true,
    "imputed_baseline_matches_author_vector_figure": true,
    "ppi_sample_size_matches_original_table2": false,
    "classical_sample_size_matches_original_table2": true,
    "original_random_split_state_available": false
  },
  "unresolvedComparisons": [
    {
      "expected": {
        "PPI_n": 21
      },
      "observed": {
        "PPI_n": 26
      },
      "status": "not-reproduced",
      "reason": "沒有原抽樣RNG state，公開Notebook本身保存22/32而非論文21/35；此快照又已採PPI++預設且舊未標註索引未套rand_idx。本次依原論文固定λ=1與互斥split，不能據此判定論文理論錯誤，也不能宣稱重現原表。"
    }
  ]
}
```

程式來源（author-implementation）：https://github.com/aangelopoulos/ppi_py
固定版本：18e80dc1a46474deb4076c0fcbe65f85733fd0f1
授權：MIT
2023-11-04 官方快照，執行未修改 ppi_mean_pointestimate/ppi_mean_ci/classical_mean_ci 函式。明確 lhat=1 固定原始 PPI，不使用預設 PPI++。使用論文互斥抽樣設計修正該快照 Notebook 的未標註索引問題；不是原Notebook逐格無修改重播。

本機執行程式：
- reproductions/ppi/scripts/reproduce_ppi_forest.py：94ea00f1a2e4abf32fc1f2bd344f9cb48fedadfd222064fd4b0522df3b2126b7
- reproductions/ppi/vendor/science/ppi_py/ppi.py：05878ad9e02cf00b984f2216908cf5dfb4d1599ed4b1e6378f33475a9dc3ab89
- reproductions/ppi/vendor/science/ppi_py/baselines.py：87b97d4c452a11592ff22b9de35b11e1d9953065c64df2a8ce9363942bf6f163

- 資料：https://drive.google.com/uc?export=download&id=1Vqi1wSmVnWh_2lLQuDwrhkGcipvoWBc0
  檔案：reproductions/ppi/data/forest.npz
  SHA-256：9708f3be14850a55d03f88dad235c87b4a3b6c6e8cb81173cc580de8f7386ade
- 資料：https://raw.githubusercontent.com/aangelopoulos/ppi_py/18e80dc1a46474deb4076c0fcbe65f85733fd0f1/examples/plots/forest.pdf
  檔案：reproductions/ppi/vendor/science/examples/plots/forest.pdf
  SHA-256：02957401da8fb5206506f4448459b36bbb04c36da508769cc881e0591e2e8d4f

重跑：
```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/ppi/scripts/reproduce_ppi_forest.py
```

執行：2026-11-23T00:42:56.935993+00:00

實際環境：
```json
{
  "python": "3.9.12",
  "system": "Darwin",
  "machine": "x86_64",
  "numpy": "1.26.1",
  "scipy": "1.11.3",
  "statsmodels": "0.13.2",
  "matplotlib": "3.5.1",
  "pypdf": "6.21.4",
  "device": "CPU",
  "networkDuringExecution": false
}
```

限制：新固定種子不是原作者種子。100次經驗檢定力有Monte Carlo誤差，brentq作用於離散非單調函數不保證全域最小n。未重訓森林模型、未重新蒐集衛星/實地標籤；覆蓋率是對此有限資料平均的再抽樣診斷，不能當作新母體覆蓋保證。
產物：reproductions/ppi/results/intervals.csv, reproductions/ppi/results/width-coverage-summary.csv, reproductions/ppi/results/power-curve.csv, reproductions/ppi/results/ppi-forest-attempt.png

