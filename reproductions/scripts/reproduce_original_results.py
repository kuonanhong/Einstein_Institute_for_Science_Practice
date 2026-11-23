#!/usr/bin/env python3
"""Reanalyse two published source-data results; no network or model training.

SEVtras ESAI_celltype is loaded verbatim from an audited, pinned AGPL-3.0
upstream file. This adapter is provided under AGPL-3.0-or-later; see
../vendor/sevtras/LICENSE. The quantum fit is an independent reanalysis.
"""
import ast
import csv
import hashlib
import json
import os
import platform
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/einstein-original-mpl")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
import pandas as pd
import scipy
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reproductions/results"
SELF = "reproductions/scripts/reproduce_original_results.py"
MANIFEST = json.loads((ROOT / "reproductions/download-manifest.json").read_text())
MANIFEST_BY_PATH = {item["path"]: item for item in MANIFEST}
EXECUTED_AT = datetime.now(timezone.utc).isoformat()
ENVIRONMENT = {
    "python": platform.python_version(),
    "system": platform.system(),
    "machine": platform.machine(),
    "numpy": np.__version__,
    "scipy": scipy.__version__,
    "pandas": pd.__version__,
    "openpyxl": openpyxl.__version__,
    "matplotlib": matplotlib.__version__,
    "device": "CPU",
    "networkDuringExecution": False,
}
COMMAND = "OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/scripts/reproduce_original_results.py"


def sha256(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def source(path):
    item = MANIFEST_BY_PATH[path]
    if sha256(path) != item["sha256"]:
        raise ValueError("Input checksum mismatch: " + path)
    return {key: item[key] for key in ("url", "sha256", "path")}


def code_hashes(paths):
    return [{"path": path, "sha256": sha256(path)} for path in paths]


def sheet_rows(path, name):
    workbook = openpyxl.load_workbook(ROOT / path, data_only=True, read_only=True)
    rows = list(workbook[name].values)
    workbook.close()
    return rows


def quantum_result():
    data_path = "reproductions/data/open-quantum-15203442/FIG4d.xlsx"
    code_links = "reproductions/data/open-quantum-15203442/simulation_code_links.txt"
    inputs = [source(data_path), source(code_links)]
    # The target is the printed point estimate, not the much broader 1-sigma band.
    expected_delta, rounding_tolerance = 0.59, 0.005
    datasets = {}
    for name in ("7x7_Bulk_Data", "9x9_Bulk_Data"):
        rows = sheet_rows(data_path, name)
        assert rows[0] == ("delta_mn", "correlation_value", "error")
        datasets[name] = np.array(rows[1:], dtype=float)
    values = np.concatenate(list(datasets.values()), axis=0)
    radius, correlation, error = values.T
    assert np.all(radius > 0) and np.all(error > 0)

    def power_law(r, amplitude, delta):
        return amplitude * r ** (-2 * delta)

    # Equal amplitude and shared exponent for the two sizes. The published
    # processed error bars define diagonal weights; cross-distance covariance
    # and atom-shot bootstrap data are not available in the source workbook.
    popt, pcov = curve_fit(
        power_law, radius, correlation, p0=[0.18, 0.6],
        sigma=error, absolute_sigma=True, bounds=([0, 0], [np.inf, np.inf]),
        maxfev=20000,
    )
    unweighted, _ = curve_fit(power_law, radius, correlation, p0=[0.18, 0.6])
    prediction = power_law(radius, *popt)
    residual = (correlation - prediction) / error
    chi2 = float(np.sum(residual ** 2))
    dof = len(radius) - 2
    guide = np.array(sheet_rows(data_path, "Guide_Curve")[1:], dtype=float)
    # A separate data-integrity diagnostic, never a fitted experimental result.
    guide_delta = float(-np.polyfit(np.log(guide[:, 0]), np.log(guide[:, 1]), 1)[0] / 2)
    differences = []
    dmrg = np.array(sheet_rows(data_path, "DMRG_Data")[1:], dtype=float)
    for data in datasets.values():
        for r, y, e in data:
            position = np.where(np.isclose(dmrg[:, 0], r, rtol=0, atol=1e-12))[0]
            assert len(position) == 1
            differences.append(abs(y - dmrg[position[0], 1]) / e)

    with (OUT / "harvard-figure4d-points.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["array", "distance_in_lattice_units", "correlation", "published_error", "independent_fit"])
        for name, data in datasets.items():
            for r, y, e in data:
                writer.writerow([name, r, y, e, power_law(r, *popt)])
    fig, ax = plt.subplots(figsize=(7, 4.8), layout="constrained")
    for name, data in datasets.items():
        ax.errorbar(data[:, 0], data[:, 1], yerr=data[:, 2], fmt="o", capsize=2,
                    label=name.replace("_Bulk_Data", "") + " published data")
    grid = np.geomspace(min(radius), max(radius), 200)
    ax.plot(grid, power_law(grid, *popt), label=f"Independent fit: Delta={popt[1]:.6f}")
    ax.set(xscale="log", yscale="log", xlabel="Bond separation / lattice spacing",
           ylabel="Bulk correlation", title="Fang et al. (2025), Fig. 4D: processed-data reanalysis")
    ax.legend(fontsize=8)
    fig.savefig(OUT / "harvard-figure4d-reanalysis.png", dpi=170)
    plt.close(fig)
    observed = {
        "delta": float(popt[1]),
        "amplitude": float(popt[0]),
        "absoluteDeltaDifference": float(abs(popt[1] - expected_delta)),
        "pointsByArray": {key: len(value) for key, value in datasets.items()},
        "weightedResidualChiSquare": chi2,
        "nominalDegreesOfFreedom": dof,
        "diagonalOnlyFitStandardError": float(np.sqrt(pcov[1, 1])),
        "unweightedSensitivityDelta": float(unweighted[1]),
        "guideCurveDeltaIntegrityDiagnostic": guide_delta,
        "maxExperimentalDMRGDifferenceInPublishedErrorUnits": float(max(differences)),
        "uncertaintyNotReproduced": True,
    }
    checks = {
        "input_sha256_matches_manifest": True,
        "all_28_experimental_points_used": len(values) == 28,
        "radii_and_errors_strictly_positive": bool(np.all(radius > 0) and np.all(error > 0)),
        "delta_matches_published_rounding": abs(popt[1] - expected_delta) <= rounding_tolerance,
        "guide_curve_has_published_exponent": abs(guide_delta - expected_delta) < 1e-12,
        "all_experimental_points_within_one_published_error_of_dmrg": max(differences) <= 1,
    }
    tenpy_commit = json.loads((ROOT / "reproductions/vendor/tenpy/commit.json").read_text())["sha"]
    return {
        "id": "OR-HARVARD-2025-FIG4D",
        "title": "Harvard：由原始圖表數據重算二維臨界指數",
        "paper": {
            "title": "Probing critical phenomena in open quantum systems using atom arrays",
            "url": "https://doi.org/10.1126/science.adq0278",
            "doi": "10.1126/science.adq0278", "year": 2025,
        },
        "institutionIds": ["ni2026-012"],
        "sourceCode": {
            "url": "https://github.com/tenpy/tenpy",
            "revision": tenpy_commit,
            "license": "Apache-2.0",
            "role": "dependency-only",
            "note": "作者 simulation_code_links.txt 指向 TeNPy 通用框架；v1.0.6 僅為本次保存的可核對快照，非作者聲明的原研究版本，亦未在本次執行。作者專用分析／擬合程式未公開。",
        },
        "dataSources": inputs,
        "localCode": code_hashes([SELF]),
        "target": {
            "locator": "Fig. 4D；arXiv:2402.15376v2，Critical Correlations in 2D；Zenodo 15203442/FIG4d.xlsx",
            "description": "7×7 與 9×9 bulk 實驗相關函數同時以 C(r)=A r^(−2Δ) 擬合，核對原文點估計 Δ=0.59。",
            "expected": {"delta": 0.59, "publishedOneSigmaUncertainty": 0.09},
            "tolerance": {"roundingTolerance": 0.005},
            "toleranceReason": "Δ 點估計以兩位小數刊登，因此以半個末位數 0.005 驗收；0.09 為原文總體一標準差，未用作放寬點估計容差。",
            "uncertaintyNotReproduced": True,
        },
        "method": "獨立 SciPy 非線性最小平方法再分析，非執行作者專用程式。讀取兩個實驗 sheet 的全部 28 點，以表內 error 作對角標準差、兩尺寸共用振幅與 Δ；另做無權重敏感度檢查。Guide_Curve 僅用於資料完整性檢查，沒有拿已擬合曲線代替實驗點。作者所指定 TeNPy 依賴原碼已保存並閱讀，但本次沒有重跑 DMRG／TDVP。",
        "commands": [COMMAND], "environment": ENVIRONMENT, "observed": observed,
        "checks": {key: bool(value) for key, value in checks.items()},
        "scope": "僅重現 Fig. 4D 的 Δ 點估計，並檢查已公開的實驗與 DMRG 表列值一致性；屬作者 processed source data 的局部原結果再分析。",
        "limitations": "Raw atom logicals 須向作者索取，未公開取得；未重做原子實驗、postselection、bootstrap、跨距離協方差或 DMRG。對角擬合標準誤不是原文 0.09，不能宣稱重現原文不確定度。加權、共同振幅為透明的獨立分析選擇，作者未提供專用擬合腳本。",
        "status": "partial-original-result-reproduced" if all(checks.values()) else "not-reproduced",
        "executedAt": EXECUTED_AT,
        "artifacts": ["reproductions/results/harvard-figure4d-points.csv", "reproductions/results/harvard-figure4d-reanalysis.png"],
    }


def sevtras_result():
    data_path = "reproductions/data/sevtras/41592_2023_2117_MOESM6_ESM.xlsx"
    vendor_path = "reproductions/vendor/sevtras/SEVtras/functional.py"
    inputs = [source(data_path)]
    source(vendor_path)
    # Published whole-percent point targets; actual ratio may exceed 100%.
    expected = {"MSCcell": 369.0, "293Fcell": 274.0, "MSCF1": 320.0}
    rounding_tolerance = 0.5  # percentage points, not relative percent.
    rows = sheet_rows(data_path, "Extend. 6b")
    assert rows[0] == ("UMAP0", "UMAP1", "plate", "Sample", "Celltype")
    label_counts = Counter((row[3], row[4]) for row in rows[1:])
    assert all(row[3] in expected for row in rows[1:])
    assert all(row[4] in {"sEVs", "MSCcell", "293Fcell", "MSC_293F"} for row in rows[1:])
    ev_rows, cell_rows = [], []
    for row in rows[1:]:
        sample, annotation = row[3], row[4]
        # Group the observed droplets by sample only. This is sample ESAI;
        # using a single aggregate stratum does NOT redo cell-of-origin inference.
        if annotation == "sEVs":
            ev_rows.append({"sample": sample, "type": "all_observed_cells"})
        else:
            cell_rows.append({"batch": sample, "celltype": "all_observed_cells"})
    adata_ev = SimpleNamespace(obsm={"source": pd.DataFrame(ev_rows)})
    adata_cell = SimpleNamespace(obs=pd.DataFrame(cell_rows))
    # Review/sandbox boundary: parse the pinned file and compile ONLY the
    # already-reviewed, unmodified ESAI_celltype FunctionDef. No import of the
    # upstream package, no arbitrary module top-level code, no scanpy, no I/O.
    upstream = (ROOT / vendor_path).read_text()
    module = ast.parse(upstream, filename=vendor_path)
    candidates = [node for node in module.body if isinstance(node, ast.FunctionDef) and node.name == "ESAI_celltype"]
    assert len(candidates) == 1
    isolated = ast.Module(body=candidates, type_ignores=[])
    namespace = {"pd": pd}
    exec(compile(ast.fix_missing_locations(isolated), vendor_path, "exec"), namespace)
    result = namespace["ESAI_celltype"](adata_ev, adata_cell)
    percentages = {sample: float(result.loc[sample, "all_observed_cells"] * 100) for sample in expected}
    counts = {}
    for sample in expected:
        ev_count = sum(n for (s, typ), n in label_counts.items() if s == sample and typ == "sEVs")
        cell_count = sum(n for (s, typ), n in label_counts.items() if s == sample and typ != "sEVs")
        counts[sample] = {"sEVContainingDroplets": ev_count, "cellContainingDroplets": cell_count}
        assert abs(percentages[sample] - 100 * ev_count / cell_count) < 1e-12
    # Separate source sheets must independently agree on the counts.
    original_counts = Counter((row[2], row[3]) for row in sheet_rows(data_path, "Fig. 3a")[1:])
    original_match = all(label_counts[key] == count for key, count in original_counts.items())
    mixture_ev_sheet_n = len(sheet_rows(data_path, "Fig. 3b")) - 1
    mixture_cell_sheet_n = len(sheet_rows(data_path, "Extend. 6a")) - 1
    mean_of_single_samples = (percentages["MSCcell"] + percentages["293Fcell"]) / 2
    with (OUT / "sevtras-esai-recomputed.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sample", "sEV_droplets", "cell_droplets", "observed_ESAI_percent", "published_ESAI_percent", "absolute_difference_percentage_points"])
        for sample in expected:
            writer.writerow([sample, counts[sample]["sEVContainingDroplets"], counts[sample]["cellContainingDroplets"], percentages[sample], expected[sample], abs(percentages[sample] - expected[sample])])
    fig, ax = plt.subplots(figsize=(7, 4.8), layout="constrained")
    labels = list(expected)
    x = np.arange(len(labels))
    ax.bar(x - 0.17, [percentages[s] for s in labels], width=0.34, label="Recomputed from droplet labels")
    ax.bar(x + 0.17, [expected[s] for s in labels], width=0.34, label="Published rounded target")
    ax.set(xticks=x, xticklabels=["MSC", "293F", "MSC + 293F"], ylabel="ESAI (%)",
           title="He et al. (2023/2024): original sample-ESAI count reanalysis")
    ax.legend(fontsize=8)
    fig.savefig(OUT / "sevtras-esai-reanalysis.png", dpi=170)
    plt.close(fig)
    checks = {
        "input_sha256_matches_manifest": True,
        "official_function_extracted_without_modification": True,
        "all_74085_source_rows_accounted_for": sum(label_counts.values()) == 74085,
        "independent_figure3a_counts_agree": original_match,
        "independent_mixture_sheets_agree": mixture_ev_sheet_n == counts["MSCF1"]["sEVContainingDroplets"] and mixture_cell_sheet_n == counts["MSCF1"]["cellContainingDroplets"],
    }
    checks.update({sample + "_matches_published_rounding": abs(percentages[sample] - expected[sample]) <= rounding_tolerance for sample in expected})
    observed = {
        "ESAI_percent": percentages,
        "counts": counts,
        "absoluteDifferencesPercentagePoints": {s: abs(percentages[s] - expected[s]) for s in expected},
        "meanOfTwoSingleSampleESAI_percent": mean_of_single_samples,
        "sourceRows": sum(label_counts.values()),
        "upstreamFunction": "SEVtras/functional.py:140-162 ESAI_celltype (unmodified AST)",
    }
    commit = json.loads((ROOT / "reproductions/vendor/sevtras/commit.json").read_text())["sha"]
    return {
        "id": "OR-SEVTRAS-2023-ESAI",
        "title": "CAS／UCAS：由原始液滴標籤重算三樣本 ESAI",
        "paper": {
            "title": "SEVtras delineates small extracellular vesicles at droplet resolution from single-cell transcriptomes",
            "url": "https://doi.org/10.1038/s41592-023-02117-1",
            "doi": "10.1038/s41592-023-02117-1", "year": 2023,
            "publicationNote": "2023-12-04 online；Nature Methods 21, 259–266 (2024) issue",
        },
        "institutionIds": ["ni2026-001", "ni2026-003"],
        "sourceCode": {
            "url": "https://github.com/bioinfo-biols/SEVtras", "revision": commit,
            "license": "AGPL-3.0", "role": "author-implementation",
            "note": "執行官方 functional.py 的 ESAI_celltype 原函式，依公開來源液滴標籤建立最小 obs／obsm 介面；未安裝或執行完整 scanpy／EM pipeline。",
        },
        "dataSources": inputs, "localCode": code_hashes([SELF, vendor_path]),
        "target": {
            "locator": "Results: Deconvoluting sEV secretion activity across various cell types；Fig. 3；來源表 Extend. 6b，交叉核對 Fig. 3a/3b、Extend. 6a",
            "description": "從逐液滴已處理標籤重新計數，以作者函式計算樣本 ESAI=100×sEV droplets/cell droplets；主驗收為 MSC 369%、293F 274%、混合 320%。",
            "expected": {"ESAI_percent": expected},
            "tolerance": {"absolutePercentagePoints": rounding_tolerance},
            "toleranceReason": "原文三個樣本比率均刊登為整數百分比，因此容差為 0.5 個百分點；兩個單獨樣本平均 322% 另外列為未重現比較。",
        },
        "method": "執行作者固定 commit 的 ESAI_celltype 原函式。先閱讀原檔，僅用 AST 編譯該函式；將來源表 74,085 筆原始圖表液滴標籤分為 sEV 與 cell，保留樣本欄位並以單一 aggregate stratum 計算樣本 ESAI。obs／obsm 是最小相容資料介面；沒有重新推論細胞來源、訓練模型或生成合成資料。另以不同 source sheets 交叉核對計數。",
        "commands": [COMMAND], "environment": ENVIRONMENT, "observed": observed,
        "checks": {key: bool(value) for key, value in checks.items()},
        "unresolvedComparisons": [{
            "locator": "Results 同段：兩個單獨樣本 ESAI 平均值",
            "expected": {"mean_ESAI_percent": 322.0},
            "observed": {"mean_ESAI_percent": mean_of_single_samples, "absoluteDifferencePercentagePoints": abs(mean_of_single_samples - 322.0)},
            "tolerance": {"absolutePercentagePoints": 0.5},
            "reason": "公開計數的兩比率算術平均未落於 322% 的整數四捨五入區間。若先取整為 369%、274%，再平均 321.5% 並取整會得到 322%；這只是可能解釋，原文未明示此流程，仍不算已驗證，未用該假說取代原始計數結果。",
            "status": "not-reproduced",
        }],
        "scope": "僅重現三個樣本 ESAI 的計數比率主結果；原文單獨樣本平均 322% 明列未重現。這是公開 processed source data 與作者計算函式的局部原結果重現。",
        "limitations": "從作者完成標註的液滴資料起算，未從 FASTQ／原始 UMI 重跑 EM 識別、UMAP、細胞來源 deconvolution 或 ESAI_c，也不驗證臨床預測。公開來源可支持三個樣本比率，不能補足未公開中間步驟或解釋平均值差異。",
        "status": "partial-original-result-reproduced" if all(checks.values()) else "not-reproduced",
        "executedAt": EXECUTED_AT,
        "artifacts": ["reproductions/results/sevtras-esai-recomputed.csv", "reproductions/results/sevtras-esai-reanalysis.png"],
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    records = [quantum_result(), sevtras_result()]
    report = {"schemaVersion": 1, "executedAt": EXECUTED_AT, "records": records}
    target = ROOT / "reports/original-reproductions.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    for record in records:
        (OUT / (record["id"].lower() + ".json")).write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
        print(record["id"], record["status"], json.dumps(record["observed"], ensure_ascii=False), flush=True)
    if not all(record["status"] == "partial-original-result-reproduced" for record in records):
        sys.exit(1)


if __name__ == "__main__":
    main()
