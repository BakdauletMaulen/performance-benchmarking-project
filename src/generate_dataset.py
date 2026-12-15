
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def generate_dataset():
    rng = np.random.default_rng(42)

    n = 10_000

    df = pd.DataFrame({
        "id": range(1, n + 1),
        "timestamp": pd.date_range(
            start="2026-10-14 10:00:00",
            periods=n,
            freq="min"
        ),
        "transaction_amount": np.round(
            rng.uniform(100, 15000, n), 2
        ),
        "category": rng.choice(
            ["A", "B", "C"], size=n
        ),
        "processing_flag": rng.integers(
            0, 2, size=n
        )
    })

    output_path = ROOT / "data" / "sample" / "test_data_10000.csv"

    df.to_csv(output_path, index=False)

    print("Dataset generated successfully.")
    print("Number of rows:", len(df))
    print("Saved to:", output_path)


if __name__ == "__main__":
    generate_dataset()
