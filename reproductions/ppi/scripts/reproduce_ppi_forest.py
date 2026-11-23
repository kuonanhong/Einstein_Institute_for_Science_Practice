#!/usr/bin/env python3
"""Real-data PPI re-execution; explicitly NOT an exact original-result pass.

MIT-licensed adapter. Upstream unmodified functions and license are in
../vendor/science. No network access, model retraining, or synthetic data.
"""
import ast
import csv
import hashlib
import json
import os
import platform
import re
from datetime import datetime, timezone
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/einstein-ppi-mpl")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
import statsmodels
from scipy.optimize import brentq
from scipy.stats import norm
from statsmodels.stats.weightstats import _zconfint_generic
from pypdf import PdfReader
import pypdf

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "reproductions/ppi"
OUT = BASE / "results"
SELF = "reproductions/ppi/scripts/reproduce_ppi_forest.py"
REVISION = "18e80dc1a46474deb4076c0fcbe65f85733fd0f1"
ALPHA = 0.05
TRIALS = 100
POWER_SEED = 20261123
INTERVAL_SEED = 20261124
MANIFEST = json.loads((BASE / "science-manifest.json").read_text())
BY_PATH = {entry["path"]: entry for entry in MANIFEST}


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def verify(path):
    record = BY_PATH[path]
    if digest(path) != record["sha256"]:
        raise ValueError("Source changed: " + path)
    return {key: record[key] for key in ("path", "url", "sha256")}


def load_functions():
    namespace = {"np": np, "_zconfint_generic": _zconfint_generic}
    for file, names in [
        ("ppi.py", ["ppi_mean_ci", "ppi_mean_pointestimate"]),
        ("baselines.py", ["classical_mean_ci"]),
    ]:
        path = "reproductions/ppi/vendor/science/ppi_py/" + file
        verify(path)
        module = ast.parse((ROOT / path).read_text(), filename=path)
        selected = [node for node in module.body if isinstance(node, ast.FunctionDef) and node.name in names]
        assert len(selected) == len(names)
        # Compile only reviewed functions, with no package imports/top-level I/O.
        # The lhat=None PPI++ branch is never called; every call supplies lhat=1.
        isolated = ast.Module(body=selected, type_ignores=[])
        exec(compile(ast.fix_missing_locations(isolated), path, "exec"), namespace)
    return namespace


def reference_figure():
    """Extract deterministic diagnostic targets from the author's vector PDF.

    Axis tick marks at 0.1 and 0.2 calibrate the x coordinates. Colors are
    those of the author's make_plots function: orange dashed truth, gold CI.
    This cannot recover the random samples behind the green PPI intervals.
    """
    path = "reproductions/ppi/vendor/science/examples/plots/forest.pdf"
    verify(path)
    stream = PdfReader(ROOT / path).pages[0].get_contents().get_data().decode()
    ticks = re.findall(r"([\d.]+) 47\.96 m\n[\d.]+ 44\.46 l", stream)
    x01, x02 = map(float, ticks[:2])
    truth = re.search(r"0\.968627451 0\.6823529412 0\.4862745098 RG /DeviceRGB cs\n([\d.]+) 47\.96 m", stream)
    gold = re.search(r"5 w 1 0\.9176470588 0\.8 RG\n([\d.]+) 61\.445217 m\n([\d.]+) 61\.445217 l", stream)
    assert truth and gold and x02 > x01
    convert = lambda x: 0.1 + 0.1 * (float(x) - x01) / (x02 - x01)
    return {
        "truth": convert(truth.group(1)),
        "imputedCI": [convert(x) for x in gold.groups()],
        "coordinatePrecisionAbsoluteTolerance": 1e-8,
        "scope": "僅核對作者圖的確定性真值／imputed baseline；不代表 PPI 校正區間已重現。",
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat()
    data_path = "reproductions/ppi/data/forest.npz"
    inputs = [verify(data_path), verify("reproductions/ppi/vendor/science/examples/plots/forest.pdf")]
    with np.load(ROOT / data_path, allow_pickle=False) as data:
        y, prediction = data["Y"], data["Yhat"]
    assert y.shape == prediction.shape == (1596,)
    assert np.isfinite(y).all() and np.isfinite(prediction).all()
    assert set(np.unique(y)) == {0.0, 1.0}
    funcs = load_functions()
    ppi = funcs["ppi_mean_ci"]
    classical = funcs["classical_mean_ci"]
    true_theta = float(y.mean())
    figure = reference_figure()
    imputed_ci = tuple(float(v) for v in classical(prediction > 0.5, alpha=ALPHA))
    # New, documented randomness; never represented as the author's missing RNG state.
    rng = np.random.RandomState(INTERVAL_SEED)
    rows, summaries = [], []
    max_formula_difference = 0.0
    z = norm.ppf(1 - ALPHA / 2)
    for n in np.linspace(50, 500, 10).astype(int):
        group = []
        for trial in range(TRIALS):
            order = rng.permutation(len(y))
            labeled, unlabeled = order[:n], order[n:]
            assert len(np.intersect1d(labeled, unlabeled)) == 0
            response, pred_l, pred_u = y[labeled], prediction[labeled], prediction[unlabeled]
            ci_ppi = ppi(response, pred_l, pred_u, alpha=ALPHA, lhat=1)
            ci_classical = classical(response, alpha=ALPHA)
            # Independent equation (1)/(2) implementation, ddof=0 matches upstream.
            estimate = pred_u.mean() + (response - pred_l).mean()
            se = np.sqrt(pred_u.var() / len(pred_u) + (response - pred_l).var() / n)
            formula = np.array([estimate - z * se, estimate + z * se])
            max_formula_difference = max(max_formula_difference, float(np.max(np.abs(formula - ci_ppi))))
            for method, ci in [("PPI_lambda1", ci_ppi), ("Classical", ci_classical)]:
                row = {"method": method, "n": int(n), "N": int(len(unlabeled)), "trial": trial,
                       "lower": float(ci[0]), "upper": float(ci[1]), "width": float(ci[1] - ci[0]),
                       "coversFiniteDataMean": bool(ci[0] <= true_theta <= ci[1])}
                rows.append(row)
                group.append(row)
        for method in ["PPI_lambda1", "Classical"]:
            values = [r for r in group if r["method"] == method]
            summaries.append({"method": method, "n": int(n),
                              "meanWidth": float(np.mean([r["width"] for r in values])),
                              "empiricalCoverage": float(np.mean([r["coversFiniteDataMean"] for r in values]))})

    power_rng = np.random.RandomState(POWER_SEED)
    permutations = [power_rng.permutation(len(y)) for _ in range(TRIALS)]
    cache = {}

    def power(n, method):
        n = int(n)
        if (method, n) in cache:
            return cache[method, n]
        hits = 0
        for order in permutations:
            labeled, unlabeled = order[:n], order[n:]
            if method == "PPI_lambda1":
                ci = ppi(y[labeled], prediction[labeled], prediction[unlabeled], alpha=ALPHA, lhat=1)
            else:
                ci = classical(y[labeled], alpha=ALPHA)
            hits += bool(ci[0] > 0)
        cache[method, n] = hits / TRIALS
        return cache[method, n]

    # Match the author's root-search convention, even though finite Monte Carlo
    # power is a discrete, potentially nonmonotone function of n.
    root_n = {
        "PPI_lambda1": int(brentq(lambda n: power(n, "PPI_lambda1") - 0.8, 5, 500, xtol=1)),
        "Classical": int(brentq(lambda n: power(n, "Classical") - 0.8, 10, 500, xtol=1)),
    }
    power_rows = [{"method": method, "n": n, "empiricalPower": power(n, method)}
                  for method in root_n for n in range(5, 61)]
    for filename, values in [("intervals.csv", rows), ("width-coverage-summary.csv", summaries), ("power-curve.csv", power_rows)]:
        with (OUT / filename).open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(values[0]))
            writer.writeheader()
            writer.writerows(values)
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    for method, color in [("PPI_lambda1", "#18815a"), ("Classical", "#626b73")]:
        values = [r for r in summaries if r["method"] == method]
        axes[0].plot([r["n"] for r in values], [r["meanWidth"] for r in values], "o-", label=method, color=color)
        values = [r for r in power_rows if r["method"] == method]
        axes[1].plot([r["n"] for r in values], [r["empiricalPower"] for r in values], label=method, color=color)
    axes[0].set(xlabel="Labeled n", ylabel="Mean 95% CI width", title="New seeded resampling of author data")
    axes[1].axhline(0.8, color="black", ls="--", lw=1)
    axes[1].set(xlabel="Labeled n", ylabel="Empirical rejection probability", title="Original Table 2 target not fully matched")
    axes[0].legend()
    axes[1].legend()
    fig.savefig(OUT / "ppi-forest-attempt.png", dpi=170)
    plt.close(fig)
    observed = {
        "datasetN": len(y), "deforestationEvents": int(y.sum()), "finiteDataMean": true_theta,
        "predictionMean": float(prediction.mean()), "imputed95PercentCI": imputed_ci,
        "imputedBaselineDefinition": "classical_mean_ci(Yhat > 0.5, alpha=0.05); hard-label mean, not mean(Yhat)",
        "imputedHardLabelMean": float((prediction > 0.5).mean()),
        "authorVectorFigureDiagnostics": figure,
        "powerRootSampleSizes": root_n,
        "empiricalPowerAtOriginalPPIN21": power(21, "PPI_lambda1"),
        "empiricalPowerAtOriginalClassicalN35": power(35, "Classical"),
        "maxAuthorFunctionVsOriginalEquationCIErr": max_formula_difference,
        "resamplingSummary": summaries,
        "parameters": {"alpha": ALPHA, "trials": TRIALS, "lambda": 1, "powerSeed": POWER_SEED,
                       "intervalSeed": INTERVAL_SEED, "unlabeledSelection": "same permutation complement", "brentqXtol": 1},
    }
    checks = {
        "source_hashes_verified": True,
        "real_author_labels_and_predictions_not_synthetic": len(y) == 1596,
        "labeled_and_unlabeled_are_disjoint": True,
        "original_lambda1_equations_match_author_function": max_formula_difference < 1e-12,
        "finite_data_mean_matches_author_vector_figure": abs(true_theta - figure["truth"]) < 1e-8,
        "imputed_baseline_matches_author_vector_figure": bool(np.max(np.abs(np.array(imputed_ci) - figure["imputedCI"])) < 1e-8),
        "ppi_sample_size_matches_original_table2": root_n["PPI_lambda1"] == 21,
        "classical_sample_size_matches_original_table2": root_n["Classical"] == 35,
        "original_random_split_state_available": False,
    }
    local_paths = [SELF, "reproductions/ppi/vendor/science/ppi_py/ppi.py", "reproductions/ppi/vendor/science/ppi_py/baselines.py"]
    record = {
        "id": "OR-BERKELEY-2023-PPI-ATTEMPT", "title": "Berkeley：真實森林資料的 PPI 校正估計與區間重跑，原表尚未完全一致",
        "paper": {"title": "Prediction-powered inference", "url": "https://doi.org/10.1126/science.adi6000", "doi": "10.1126/science.adi6000", "year": 2023},
        "institutionIds": ["ni2026-025"],
        "sourceCode": {"url": "https://github.com/aangelopoulos/ppi_py", "revision": REVISION, "license": "MIT", "role": "author-implementation",
                       "note": "2023-11-04 官方快照，執行未修改 ppi_mean_pointestimate/ppi_mean_ci/classical_mean_ci 函式。明確 lhat=1 固定原始 PPI，不使用預設 PPI++。使用論文互斥抽樣設計修正該快照 Notebook 的未標註索引問題；不是原Notebook逐格無修改重播。"},
        "dataSources": inputs,
        "localCode": [{"path": path, "sha256": digest(path)} for path in local_paths],
        "target": {"locator": "arXiv:2301.09633v4 Table 2 row D、Section 3.4；作者 examples/forest.ipynb 的 power experiment",
                   "description": "以原始 λ=1 PPI 校正均值／信賴區間，對 H0: deforestation≤0 取得80%經驗檢定力所需的標籤數；原表 PPI 21、classical 35。",
                   "expected": {"PPI_sample_size": 21, "Classical_sample_size": 35},
                   "tolerance": {"exactIntegerMatch": 0},
                   "toleranceReason": "目標是特定已刊登整數結果，未以任意容差把新隨機切分的差異包成成功；原抽樣種子未保存，故方法運算正確也不等於原結果精確重現。"},
        "method": "在1596筆公開真實Y/Yhat上，AST載入已閱讀的官方統計函式，以lhat=1計算校正均值與95% CI。先做10種n各100次獨立記錄的抽樣，再以另一固定種子產生100個共同排列、同一排列互斥前後段，照作者brentq流程求80%檢定力門檻。每個PPI區間與論文公式獨立實作核對；另外核對原PDF確定性真值及imputed baseline，後兩項不當作PPI結果通過依據。",
        "commands": ["OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/ppi/scripts/reproduce_ppi_forest.py"],
        "environment": {"python": platform.python_version(), "system": platform.system(), "machine": platform.machine(),
                        "numpy": np.__version__, "scipy": scipy.__version__, "statsmodels": statsmodels.__version__,
                        "matplotlib": matplotlib.__version__, "pypdf": pypdf.__version__, "device": "CPU", "networkDuringExecution": False},
        "observed": observed, "checks": {key: bool(value) for key, value in checks.items()},
        "unresolvedComparisons": [{"expected": {"PPI_n": 21}, "observed": {"PPI_n": root_n["PPI_lambda1"]}, "status": "not-reproduced",
                                  "reason": "沒有原抽樣RNG state，公開Notebook本身保存22/32而非論文21/35；此快照又已採PPI++預設且舊未標註索引未套rand_idx。本次依原論文固定λ=1與互斥split，不能據此判定論文理論錯誤，也不能宣稱重現原表。"}],
        "scope": "已實際重跑原PPI校正估計與CI方法的真實資料實驗；通過數值公式一致性與資料/基線核對，但未精確重現原表的PPI標籤數，不列為已重現論文。",
        "limitations": "新固定種子不是原作者種子。100次經驗檢定力有Monte Carlo誤差，brentq作用於離散非單調函數不保證全域最小n。未重訓森林模型、未重新蒐集衛星/實地標籤；覆蓋率是對此有限資料平均的再抽樣診斷，不能當作新母體覆蓋保證。",
        "status": "not-reproduced", "executedAt": started,
        "artifacts": ["reproductions/ppi/results/intervals.csv", "reproductions/ppi/results/width-coverage-summary.csv", "reproductions/ppi/results/power-curve.csv", "reproductions/ppi/results/ppi-forest-attempt.png"],
    }
    report = {"schemaVersion": 1, "executedAt": started, "records": [record]}
    (ROOT / "reports/ppi-reproduction.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": record["status"], "observedPowerN": root_n, "checks": checks, "formulaError": max_formula_difference}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
