# Performance Benchmarking of Data Processing Algorithms

## Research Metadata

- **Project Title:** Performance Benchmarking of Data Processing Algorithms
- **Author:** Bakdaulet Maulen
- **Institution:** Narxoz University
- **Repository:** https://github.com/BakdauletMaulen/performance-benchmarking-project

## Abstract

This project presents an empirical benchmarking framework for comparing two Pandas data aggregation methods. The experiment evaluates execution latency, throughput, memory usage, and error rate.

A synthetic dataset containing 10,000 transaction records was generated using a reproducible Python script. Both methods were tested using 100 evaluation runs, with 5 warm-up runs per method.

The results show that the optimized method achieved approximately **1.29x speedup** and reduced median latency by **22.4%** compared with the baseline method. The optimized implementation also demonstrated higher measured throughput, while both methods maintained a 0% observed error rate.

## Research Question

To what extent can an optimized Pandas aggregation method reduce execution latency compared with a baseline implementation while maintaining reliable processing performance?

## Project Structure

```text
performance-benchmarking-project/
│
├── configs/
│   └── config.yaml
│
├── data/
│   ├── raw/
│   │   └── test_run.jsonl
│   ├── processed/
│   │   └── metrics_summary.csv
│   └── sample/
│       ├── test_data.csv
│       └── test_data_10000.csv
│
├── docs/
│   └── domain_model.md
│
├── notebooks/
│   └── 01_data_analysis.ipynb
│
├── reports/
│   └── figures/
│       ├── fig1_latency_vs_load.png
│       ├── fig1_latency_vs_load.pdf
│       ├── fig2_distribution_boxplot.png
│       └── fig2_distribution_boxplot.pdf
│
├── src/
│   ├── generate_dataset.py
│   ├── benchmark.py
│   ├── process_data.py
│   └── visualize.py
│
├── .gitignore
├── Dockerfile
├── LICENSE
├── requirements.txt
└── README.md
```

## Experimental Methodology

The experiment compares two data aggregation implementations:

1. **Baseline Method:** Uses Pandas `groupby()` with separate aggregation operations followed by `concat()`.
2. **Optimized Method:** Uses Pandas `groupby()` with the `.agg()` function to calculate multiple statistics in one operation.

### Dataset

The experiment uses a synthetic transaction dataset generated with Python and NumPy.

- Number of records: 10,000
- Number of columns: 5
- Grouping variable: `category`
- Numerical variable: `transaction_amount`
- Random seed: 42

The dataset is generated locally using `src/generate_dataset.py`. This makes the experiment reproducible without relying on external datasets or personal information.

### Experimental Configuration

| Parameter | Value |
|---|---:|
| Dataset size | 10,000 rows |
| Total measurements | 210 |
| Warm-up measurements | 10 |
| Evaluation measurements | 200 |
| Baseline evaluations | 100 |
| Optimized evaluations | 100 |
| Warm-up runs per method | 5 |
| Bootstrap iterations | 2,000 |
| Confidence level | 95% |
| Random seed | 42 |

Warm-up measurements are excluded from the final statistical analysis. Only successful evaluation measurements are used to calculate the performance metrics.

## Performance Metrics

- **Latency (ms):** Time required to complete one benchmark execution.
- **Throughput (RPS):** Throughput reported by the benchmark implementation.
- **Memory Usage (MB):** Average peak memory usage during execution.
- **Error Rate (%):** Percentage of failed benchmark executions.
- **Speedup:** Ratio of baseline median latency to optimized median latency.
- **95% Confidence Interval:** Bootstrap confidence interval for median latency.

## Results and Discussion

### 1. Statistical Summary

The following table presents the results from 200 successful evaluation measurements, with 100 observations for each method.

| Metric | Baseline Method | Optimized Method |
|---|---:|---:|
| Observations | 100 | 100 |
| Mean Latency (ms) | 2.6316 | 2.0823 |
| Median Latency (ms) | 2.5710 | 1.9952 |
| Standard Deviation (ms) | 0.3498 | 0.2565 |
| P95 Latency (ms) | 3.2265 | 2.4361 |
| P99 Latency (ms) | 3.7997 | 3.2609 |
| Throughput (RPS) | 3,086.25 | 3,883.86 |
| Memory Usage (MB) | 0.0148 | 0.0122 |
| Error Rate (%) | 0.0 | 0.0 |

The optimized method achieved lower mean and median execution latency than the baseline implementation. It also showed lower standard deviation, indicating more consistent execution times in the observed benchmark runs.

### 2. Latency Comparison and Confidence Interval

The median latency was evaluated using bootstrap resampling with 2,000 iterations and a 95% confidence level.

| Method | Median (ms) | 95% Confidence Interval |
|---|---:|---:|
| Baseline | 2.5710 | [2.4898, 2.6311] |
| Optimized | 1.9952 | [1.9659, 2.0156] |

**Latency Comparison Figures:**

- [Open Latency Comparison Plot (PNG)](reports/figures/fig1_latency_vs_load.png)
- [Open Latency Comparison Plot (PDF)](reports/figures/fig1_latency_vs_load.pdf)

The optimized method achieved a lower median execution latency than the baseline method. The bootstrap confidence intervals also indicate a lower median latency for the optimized implementation in this experiment.

### 3. Latency Distribution

The boxplot illustrates the distribution of execution latency across the 100 successful evaluation measurements for each method.

**Latency Distribution Figures:**

- [Open Latency Distribution Plot (PNG)](reports/figures/fig2_distribution_boxplot.png)
- [Open Latency Distribution Plot (PDF)](reports/figures/fig2_distribution_boxplot.pdf)

The optimized method demonstrates a lower median latency and a narrower distribution, indicating more consistent execution times in the observed benchmark runs.

### 4. Performance Improvement

Speedup is calculated using median latency:

```text
Speedup = Baseline Median Latency / Optimized Median Latency

Speedup = 2.5710 / 1.9952

Speedup ≈ 1.2886 ≈ 1.29x
```

The optimized method achieved approximately **1.29x speedup**.

The median latency reduction is:

```text
Reduction = ((2.5710 - 1.9952) / 2.5710) × 100

Reduction ≈ 22.4%
```

The measured throughput increased from approximately 3,086.25 to 3,883.86 RPS. Average memory usage was also slightly lower for the optimized method. Both methods recorded a 0% observed error rate.

Throughput values represent the benchmark's measured in-memory processing operation and should not be interpreted as production web-server request capacity.

### 5. Research Conclusion

The experimental results indicate that the optimized Pandas aggregation method outperformed the baseline implementation under the tested conditions.

The optimized method demonstrated:

- Approximately 1.29x speedup.
- 22.4% lower median latency.
- Higher measured throughput.
- Slightly lower average memory usage.
- A 0% observed error rate.

These findings support the effectiveness of combining aggregation operations using Pandas `.agg()` for this particular dataset and experimental environment.

### 6. Limitations

The experiment has several limitations:

- The dataset is synthetic rather than collected from a real production system.
- Results may vary depending on hardware and software environments.
- The experiment focuses on one dataset size and one aggregation task.
- The findings may not generalize to all Pandas workloads.
- Memory usage differences between the methods were relatively small.

Future research could evaluate larger datasets, additional aggregation methods, and different hardware configurations.

## Reproducibility

### Requirements

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Step 1: Generate the Dataset

```bash
python src/generate_dataset.py
```

The script generates a reproducible synthetic dataset containing 10,000 transaction records.

### Step 2: Run the Benchmark

```bash
python src/benchmark.py
```

This executes both methods and saves raw measurements to `data/raw/test_run.jsonl`.

### Step 3: Process Benchmark Data

```bash
python src/process_data.py
```

This calculates statistical metrics and saves the summary to `data/processed/metrics_summary.csv`.

### Step 4: Generate Visualizations

```bash
python src/visualize.py
```

This generates the benchmark figures in `reports/figures/`.

### Step 5: Data Analysis

Open and run the following Jupyter Notebook:

```text
notebooks/01_data_analysis.ipynb
```

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- JSONL
- CSV

## System Requirements

- Python 3.10 or later
- pip package manager
- Windows, Linux, or macOS
- Dependencies listed in `requirements.txt`

## Quickstart

Clone the repository:

```bash
git clone https://github.com/BakdauletMaulen/performance-benchmarking-project.git

cd performance-benchmarking-project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the complete experiment in the following order:

```bash
python src/generate_dataset.py
python src/benchmark.py
python src/process_data.py
python src/visualize.py
```

For additional statistical analysis, open `notebooks/01_data_analysis.ipynb` in Jupyter Notebook.

## License

This project is distributed under the MIT License.

## Citation

Maulen, B. (2026). *Performance Benchmarking of Data Processing Algorithms*. GitHub repository:

https://github.com/BakdauletMaulen/performance-benchmarking-project
