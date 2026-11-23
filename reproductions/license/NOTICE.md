# 原始結果重現：授權與來源

本目錄保存公開來源資料、必要的官方原碼與獨立再分析。研究作者不對本專案的再分析或結論背書。

## Fang et al. (2025)

- 論文：*Probing critical phenomena in open quantum systems using atom arrays*，Science，DOI [10.1126/science.adq0278](https://doi.org/10.1126/science.adq0278)。未在專案打包論文全文。
- 作者資料：[Zenodo 15203442, version 1](https://zenodo.org/records/15203442)，DOI 10.5281/zenodo.15203442，依記錄授權為 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。XLSX 與 `simulation_code_links.txt` 保持下載原樣；原紀錄 metadata 及所有檔案 SHA-256 保存在本目錄。
- 資料作者為 Fang Fang 等研究團隊；完整 contributor metadata 見 `data/open-quantum-15203442/record-metadata.json`。新增 CSV、PNG 與統計是本專案衍生再分析，有清楚標記，並非作者原始圖檔。
- 作者連結的 TeNPy 是數值依賴，並不是作者專用分析程式。本專案保存 TeNPy `v1.0.6`、commit `b5408eaf11d3f3ed8fc71de96a8b681c8e4c7c04` 的相關檔案供核查，未執行它，也不宣稱此版本即論文使用版本。完整 Apache-2.0 授權見 `vendor/tenpy/LICENSE`；上游 [tenpy/tenpy](https://github.com/tenpy/tenpy)。原檔未修改。

## He, Zhu, Ji & Zhao (2023 online / 2024 issue)

- 論文：*SEVtras delineates small extracellular vesicles at droplet resolution from single-cell transcriptomes*，Nature Methods，DOI [10.1038/s41592-023-02117-1](https://doi.org/10.1038/s41592-023-02117-1)。作者／機構及 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授權可由 [PMC 全文記錄](https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/) 核對。未在本專案打包論文全文。
- 工作簿 `41592_2023_2117_MOESM6_ESM.xlsx` 為該論文的官方 Figures 3–5 source data，下載檔未修改；本專案的再計數 CSV 與圖為衍生結果。
- 作者原碼：[bioinfo-biols/SEVtras](https://github.com/bioinfo-biols/SEVtras)，commit `dfd2c7f2db3bfdf9b47e9a7592920dc1269c4313`，完整 AGPL-3.0 授權見 `vendor/sevtras/LICENSE`。原檔未修改。
- 本次只編譯並執行 `functional.py` 中未修改的 `ESAI_celltype` 函式；完整原檔、授權及原始碼可在此取得。本專案 `scripts/reproduce_original_results.py` 適配與再分析腳本以 AGPL-3.0-or-later 提供。可用同一授權文字取得、修改與再散布該腳本；其餘專案檔案的授權不由本通知改變。

來源 URL、固定 revision、下載檔大小與 SHA-256 詳見 `download-manifest.json`。不同項目之授權以各自原始來源為準。
