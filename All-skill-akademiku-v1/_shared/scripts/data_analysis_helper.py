#!/usr/bin/env python3
"""Reproducible quantitative data inspection, assumption checking, hypothesis testing
(t-test, Mann-Whitney, Wilcoxon, ANCOVA, N-Gain, Cronbach's alpha), and colorblind-safe plots.
Uses Python stdlib + numpy/scipy/matplotlib (no pandas dependency).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any

import numpy as np
from scipy import stats


PII_HEADER_HINTS = {
    "name", "nama", "full_name", "nama_lengkap", "email", "e-mail",
    "phone", "hp", "telp", "nim", "nis", "nisn", "nik", "address", "alamat",
}


def read_csv_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = list(reader.fieldnames or [])
        rows = list(reader)
    return headers, rows


def to_float(val: Any) -> float | None:
    if val is None:
        return None
    s = str(val).strip()
    if s == "" or s.lower() in {"na", "nan", "null", "none", "-"}:
        return None
    try:
        return float(s.replace(",", ".") if s.count(",") == 1 and "." not in s else s)
    except ValueError:
        return None


def inspect_dataset(path: Path) -> dict[str, Any]:
    headers, rows = read_csv_rows(path)
    pii_warnings = [h for h in headers if h.strip().lower() in PII_HEADER_HINTS]

    col_stats: list[dict[str, Any]] = []
    for h in headers:
        raw_vals = [r.get(h, "") for r in rows]
        missing = sum(1 for v in raw_vals if v is None or str(v).strip() == "")
        nums = [x for x in (to_float(v) for v in raw_vals) if x is not None]
        if len(nums) >= max(1, (len(rows) - missing) * 0.8):
            arr = np.array(nums, dtype=float)
            q1, q3 = float(np.percentile(arr, 25)), float(np.percentile(arr, 75))
            iqr = q3 - q1
            outliers = int(np.sum((arr < q1 - 1.5 * iqr) | (arr > q3 + 1.5 * iqr)))
            col_stats.append({
                "column": h,
                "type": "numeric",
                "n_valid": int(len(arr)),
                "missing": missing,
                "mean": round(float(np.mean(arr)), 4),
                "sd": round(float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0, 4),
                "min": round(float(np.min(arr)), 4),
                "median": round(float(np.median(arr)), 4),
                "max": round(float(np.max(arr)), 4),
                "iqr_outliers": outliers,
            })
        else:
            unique_vals = sorted({str(v).strip() for v in raw_vals if str(v).strip() != ""})
            col_stats.append({
                "column": h,
                "type": "categorical",
                "n_valid": len(rows) - missing,
                "missing": missing,
                "unique_count": len(unique_vals),
                "sample_values": unique_vals[:8],
            })

    return {
        "rows": len(rows),
        "columns": len(headers),
        "pii_header_warnings": pii_warnings,
        "privacy_gate": "BLOCKED" if pii_warnings else "PASS",
        "column_summary": col_stats,
    }


def normality_shapiro(arr: np.ndarray) -> dict[str, Any]:
    if len(arr) < 3:
        return {"stat": None, "p": None, "normal": None, "note": "n < 3"}
    if len(arr) > 5000:
        stat, p = stats.kstest((arr - np.mean(arr)) / np.std(arr, ddof=1), "norm")
        test_name = "Kolmogorov-Smirnov"
    else:
        stat, p = stats.shapiro(arr)
        test_name = "Shapiro-Wilk"
    return {
        "test": test_name,
        "stat": round(float(stat), 4),
        "p": round(float(p), 4),
        "normal_alpha_0_05": bool(p > 0.05),
    }


def compare_two_groups(
    path: Path,
    group_col: str,
    score_col: str,
    pretest_col: str | None = None,
    max_score: float = 100.0,
    plot_out: Path | None = None,
) -> dict[str, Any]:
    headers, rows = read_csv_rows(path)
    if group_col not in headers or score_col not in headers:
        raise ValueError(f"Columns not found. Available: {headers}")

    groups: dict[str, list[float]] = {}
    pre_groups: dict[str, list[float]] = {}
    for r in rows:
        g = str(r.get(group_col, "")).strip()
        val = to_float(r.get(score_col))
        if not g or val is None:
            continue
        groups.setdefault(g, []).append(val)
        if pretest_col and pretest_col in headers:
            pval = to_float(r.get(pretest_col))
            if pval is not None:
                pre_groups.setdefault(g, []).append(pval)

    if len(groups) != 2:
        raise ValueError(f"Expected exactly 2 groups in '{group_col}', got {list(groups.keys())}")

    g_names = sorted(groups.keys())
    a = np.array(groups[g_names[0]], dtype=float)
    b = np.array(groups[g_names[1]], dtype=float)

    norm_a = normality_shapiro(a)
    norm_b = normality_shapiro(b)
    lev_stat, lev_p = stats.levene(a, b)
    t_stat, t_p = stats.ttest_ind(a, b, equal_var=(lev_p > 0.05))
    u_stat, u_p = stats.mannwhitneyu(a, b, alternative="two-sided")

    pooled_sd = math.sqrt(((len(a) - 1) * np.var(a, ddof=1) + (len(b) - 1) * np.var(b, ddof=1)) / (len(a) + len(b) - 2))
    cohens_d = (float(np.mean(a)) - float(np.mean(b))) / pooled_sd if pooled_sd > 0 else 0.0

    ngain_summary: dict[str, Any] = {}
    if pretest_col:
        for gn in g_names:
            pre_arr = np.array(pre_groups.get(gn, []), dtype=float)
            post_arr = np.array(groups[gn], dtype=float)
            if len(pre_arr) == len(post_arr) and len(pre_arr) > 0:
                denom = max_score - pre_arr
                valid = denom > 0
                gains = (post_arr[valid] - pre_arr[valid]) / denom[valid]
                mean_gain = float(np.mean(gains))
                cat = "High" if mean_gain >= 0.7 else ("Medium" if mean_gain >= 0.3 else "Low")
                ngain_summary[gn] = {"n_gain_mean": round(mean_gain, 4), "criteria": cat}

    if plot_out:
        _plot_group_comparison(g_names, [a, b], score_col, plot_out)

    return {
        "groups": {
            g_names[0]: {"n": int(len(a)), "mean": round(float(np.mean(a)), 4), "sd": round(float(np.std(a, ddof=1)), 4), "normality": norm_a},
            g_names[1]: {"n": int(len(b)), "mean": round(float(np.mean(b)), 4), "sd": round(float(np.std(b, ddof=1)), 4), "normality": norm_b},
        },
        "levene_homogeneity": {"stat": round(float(lev_stat), 4), "p": round(float(lev_p), 4), "homogeneous_alpha_0_05": bool(lev_p > 0.05)},
        "parametric_ttest": {"equal_var_assumed": bool(lev_p > 0.05), "t": round(float(t_stat), 4), "p": round(float(t_p), 6), "cohens_d": round(cohens_d, 4)},
        "nonparametric_mann_whitney": {"u": round(float(u_stat), 4), "p": round(float(u_p), 6)},
        "n_gain": ngain_summary,
    }


def paired_test(path: Path, pre_col: str, post_col: str, max_score: float = 100.0) -> dict[str, Any]:
    headers, rows = read_csv_rows(path)
    if pre_col not in headers or post_col not in headers:
        raise ValueError(f"Columns not found. Available: {headers}")
    pre_vals: list[float] = []
    post_vals: list[float] = []
    for r in rows:
        x, y = to_float(r.get(pre_col)), to_float(r.get(post_col))
        if x is not None and y is not None:
            pre_vals.append(x)
            post_vals.append(y)
    pre = np.array(pre_vals, dtype=float)
    post = np.array(post_vals, dtype=float)
    diff = post - pre
    norm_diff = normality_shapiro(diff)
    t_stat, t_p = stats.ttest_rel(post, pre)
    w_stat, w_p = stats.wilcoxon(diff) if np.any(diff != 0) else (0.0, 1.0)
    sd_diff = float(np.std(diff, ddof=1)) if len(diff) > 1 else 0.0
    dz = float(np.mean(diff)) / sd_diff if sd_diff > 0 else 0.0
    denom = max_score - pre
    valid = denom > 0
    ngain = float(np.mean((post[valid] - pre[valid]) / denom[valid])) if np.any(valid) else None
    return {
        "n": int(len(pre)),
        "pre": {"mean": round(float(np.mean(pre)), 4), "sd": round(float(np.std(pre, ddof=1)), 4)},
        "post": {"mean": round(float(np.mean(post)), 4), "sd": round(float(np.std(post, ddof=1)), 4)},
        "diff_normality": norm_diff,
        "paired_ttest": {"t": round(float(t_stat), 4), "p": round(float(t_p), 6), "cohens_dz": round(dz, 4)},
        "wilcoxon": {"stat": round(float(w_stat), 4), "p": round(float(w_p), 6)},
        "n_gain_mean": round(ngain, 4) if ngain is not None else None,
    }


def ancova_two_group(path: Path, group_col: str, cov_col: str, dv_col: str) -> dict[str, Any]:
    headers, rows = read_csv_rows(path)
    pts: list[tuple[str, float, float]] = []
    for r in rows:
        g = str(r.get(group_col, "")).strip()
        cov = to_float(r.get(cov_col))
        dv = to_float(r.get(dv_col))
        if g and cov is not None and dv is not None:
            pts.append((g, cov, dv))
    g_names = sorted({p[0] for p in pts})
    if len(g_names) != 2:
        raise ValueError(f"ANCOVA helper requires 2 groups, found {g_names}")
    g_code = np.array([1.0 if p[0] == g_names[1] else 0.0 for p in pts])
    cov_arr = np.array([p[1] for p in pts])
    y = np.array([p[2] for p in pts])

    # Full model: y ~ 1 + cov + group
    X_full = np.column_stack([np.ones(len(y)), cov_arr, g_code])
    beta_full, *_ = np.linalg.lstsq(X_full, y, rcond=None)
    ss_res_full = float(np.sum((y - X_full @ beta_full) ** 2))

    # Reduced model: y ~ 1 + cov
    X_red = np.column_stack([np.ones(len(y)), cov_arr])
    beta_red, *_ = np.linalg.lstsq(X_red, y, rcond=None)
    ss_res_red = float(np.sum((y - X_red @ beta_red) ** 2))

    ss_group = ss_res_red - ss_res_full
    df_group = 1
    df_err = len(y) - 3
    ms_group = ss_group / df_group
    ms_err = ss_res_full / df_err
    f_val = ms_group / ms_err if ms_err > 0 else 0.0
    p_val = float(1.0 - stats.f.cdf(f_val, df_group, df_err))
    partial_eta_sq = ss_group / (ss_group + ss_res_full) if (ss_group + ss_res_full) > 0 else 0.0

    return {
        "n": len(y),
        "groups": g_names,
        "df_group": df_group,
        "df_error": df_err,
        "ss_group": round(ss_group, 4),
        "ss_error": round(ss_res_full, 4),
        "F": round(f_val, 4),
        "p": round(p_val, 6),
        "partial_eta_squared": round(partial_eta_sq, 4),
    }


def cronbach_alpha(path: Path, cols: list[str]) -> dict[str, Any]:
    headers, rows = read_csv_rows(path)
    missing_cols = [c for c in cols if c not in headers]
    if missing_cols:
        raise ValueError(f"Missing columns: {missing_cols}")
    mat_rows: list[list[float]] = []
    for r in rows:
        vals = [to_float(r.get(c)) for c in cols]
        if all(v is not None for v in vals):
            mat_rows.append([float(v) for v in vals if v is not None])
    mat = np.array(mat_rows, dtype=float)
    k = mat.shape[1]
    item_vars = np.var(mat, axis=0, ddof=1)
    total_var = np.var(np.sum(mat, axis=1), ddof=1)
    alpha = (k / (k - 1)) * (1.0 - float(np.sum(item_vars)) / float(total_var)) if total_var > 0 and k > 1 else 0.0
    return {"n_complete": int(mat.shape[0]), "n_items": k, "cronbach_alpha": round(alpha, 4)}


def _plot_group_comparison(names: list[str], arrays: list[np.ndarray], ylabel: str, out_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    # Colorblind-safe Okabe-Ito high-contrast palette + hatching
    colors = ["#0072B2", "#D55E00"]
    hatches = ["", "//"]
    means = [float(np.mean(a)) for a in arrays]
    sds = [float(np.std(a, ddof=1)) for a in arrays]

    fig, ax = plt.subplots(figsize=(6, 4.2), dpi=200)
    bars = ax.bar(names, means, yerr=sds, capsize=6, color=colors, edgecolor="#111111", linewidth=1.2)
    for bar, h, sd in zip(bars, hatches, sds):
        if h:
            bar.set_hatch(h)
        height = bar.get_height()
        ax.annotate(
            f"{height:.2f}",
            xy=(bar.get_x() + bar.get_width() / 2, height + sd),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_title(f"Comparison of {ylabel} (Mean ± SD)", fontsize=12)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_ylim(0, max(m + s for m, s in zip(means, sds)) * 1.25)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out_path, dpi=200)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description="Reproducible quantitative analysis helper.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ins = sub.add_parser("inspect", help="Inspect CSV structure, outliers, and PII headers")
    p_ins.add_argument("csv_file", type=Path)

    p_cmp = sub.add_parser("compare", help="Two-group comparison + assumptions + Cohen's d + optional N-Gain")
    p_cmp.add_argument("csv_file", type=Path)
    p_cmp.add_argument("--group-col", required=True)
    p_cmp.add_argument("--score-col", required=True)
    p_cmp.add_argument("--pretest-col", default=None)
    p_cmp.add_argument("--max-score", type=float, default=100.0)
    p_cmp.add_argument("--plot-out", type=Path, default=None)

    p_pair = sub.add_parser("paired", help="Paired pretest-posttest comparison")
    p_pair.add_argument("csv_file", type=Path)
    p_pair.add_argument("--pre-col", required=True)
    p_pair.add_argument("--post-col", required=True)
    p_pair.add_argument("--max-score", type=float, default=100.0)

    p_anc = sub.add_parser("ancova", help="One-way two-group ANCOVA with pretest covariate")
    p_anc.add_argument("csv_file", type=Path)
    p_anc.add_argument("--group-col", required=True)
    p_anc.add_argument("--cov-col", required=True)
    p_anc.add_argument("--dv-col", required=True)

    p_rel = sub.add_parser("reliability", help="Compute Cronbach's Alpha")
    p_rel.add_argument("csv_file", type=Path)
    p_rel.add_argument("--cols", nargs="+", required=True)

    args = parser.parse_args()
    if args.cmd == "inspect":
        res = inspect_dataset(args.csv_file)
    elif args.cmd == "compare":
        res = compare_two_groups(args.csv_file, args.group_col, args.score_col, args.pretest_col, args.max_score, args.plot_out)
    elif args.cmd == "paired":
        res = paired_test(args.csv_file, args.pre_col, args.post_col, args.max_score)
    elif args.cmd == "ancova":
        res = ancova_two_group(args.csv_file, args.group_col, args.cov_col, args.dv_col)
    elif args.cmd == "reliability":
        res = cronbach_alpha(args.csv_file, args.cols)
    else:
        raise ValueError(f"Unknown command: {args.cmd}")

    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
