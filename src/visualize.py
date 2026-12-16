
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

sns.set_theme(style="whitegrid")

PALETTE = sns.color_palette("colorblind", 2)

METHOD_LABELS = {
    "baseline_method": "Baseline",
    "optimized_method": "Optimized"
}


def generate_plots(summary_csv_path, raw_jsonl_path, output_dir):

    # -----------------------------------
    # LOAD DATA
    # -----------------------------------

    summary = pd.read_csv(summary_csv_path)

    # Read JSONL safely, ignoring empty lines
    raw = pd.read_json(
        raw_jsonl_path,
        lines=True,
        encoding="utf-8"
    )

    # Keep only successful evaluation measurements
    raw = raw[
        (raw["phase"] == "evaluation") &
        (raw["success"] == True)
    ].copy()

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Check required columns
    required_summary_columns = [
        "method",
        "latency_median_ms",
        "median_ci_lower_ms",
        "median_ci_upper_ms"
    ]

    required_raw_columns = [
        "method",
        "latency_ms",
        "phase",
        "success"
    ]

    missing_summary = [
        col for col in required_summary_columns
        if col not in summary.columns
    ]

    missing_raw = [
        col for col in required_raw_columns
        if col not in raw.columns
    ]

    if missing_summary:
        raise ValueError(
            f"Missing columns in summary CSV: {missing_summary}"
        )

    if missing_raw:
        raise ValueError(
            f"Missing columns in raw JSONL: {missing_raw}"
        )

    # Use readable method labels
    summary["method_label"] = summary["method"].map(
        METHOD_LABELS
    ).fillna(summary["method"])

    raw["method_label"] = raw["method"].map(
        METHOD_LABELS
    ).fillna(raw["method"])

    methods = summary["method_label"].tolist()

    # -----------------------------------
    # FIGURE 1: Median Latency with 95% CI
    # -----------------------------------

    fig, ax = plt.subplots(figsize=(8, 6))

    x_positions = range(len(methods))

    medians = summary["latency_median_ms"].values

    lower_errors = (
        medians - summary["median_ci_lower_ms"].values
    )

    upper_errors = (
        summary["median_ci_upper_ms"].values - medians
    )

    ax.errorbar(
        x_positions,
        medians,
        yerr=[lower_errors, upper_errors],
        fmt="o",
        color=PALETTE[0],
        ecolor=PALETTE[1],
        capsize=7,
        markersize=9,
        elinewidth=2,
        markeredgewidth=1.5
    )

    ax.set_xticks(list(x_positions))
    ax.set_xticklabels(methods)

    ax.set_title(
        "Median Execution Latency with 95% Confidence Interval"
    )

    ax.set_xlabel("Processing Method")
    ax.set_ylabel("Median Latency (ms)")

    ax.grid(True, linestyle="--", alpha=0.5)

    fig.tight_layout()

    fig.savefig(
        output_dir / "fig1_latency_vs_load.png",
        dpi=300,
        bbox_inches="tight"
    )

    fig.savefig(
        output_dir / "fig1_latency_vs_load.pdf",
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    # -----------------------------------
    # FIGURE 2: Latency Distribution Boxplot
    # -----------------------------------

    fig, ax = plt.subplots(figsize=(8, 6))

    sns.boxplot(
        data=raw,
        x="method_label",
        y="latency_ms",
        hue="method_label",
        order=["Baseline", "Optimized"],
        hue_order=["Baseline", "Optimized"],
        palette={
            "Baseline": PALETTE[0],
            "Optimized": PALETTE[1]
        },
        dodge=False,
        showfliers=True,
        legend=False,
        ax=ax
    )

    ax.set_title(
        "Latency Distribution by Processing Method"
    )

    ax.set_xlabel("Processing Method")
    ax.set_ylabel("Latency (ms)")

    ax.grid(
        True,
        axis="y",
        linestyle="--",
        alpha=0.5
    )

    fig.tight_layout()

    fig.savefig(
        output_dir / "fig2_distribution_boxplot.png",
        dpi=300,
        bbox_inches="tight"
    )

    fig.savefig(
        output_dir / "fig2_distribution_boxplot.pdf",
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    print("\nBoth figures generated successfully.")
    print(f"Figures saved to: {output_dir}")

    print("\nData used for visualization:")
    print(summary[[
        "method",
        "latency_median_ms",
        "median_ci_lower_ms",
        "median_ci_upper_ms"
    ]].to_string(index=False))

    print("\nEvaluation observations:")
    print(raw.groupby("method")["latency_ms"].count())


if __name__ == "__main__":

    generate_plots(
        ROOT / "data" / "processed" / "metrics_summary.csv",
        ROOT / "data" / "raw" / "test_run.jsonl",
        ROOT / "reports" / "figures"
    )
