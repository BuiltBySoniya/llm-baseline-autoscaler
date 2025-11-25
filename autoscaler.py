import os
import pandas as pd
import matplotlib.pyplot as plt


WORKLOAD_PATH = "sample_workload/workload_aggregated.csv"
PLOTS_DIR = "plots"

GPU_COST_PER_MIN = 0.12       # cost ($) per GPU per minute (example: ~$7/hour)
MAX_GPUS = 20
MIN_GPUS = 1

# simple scaling thresholds
SCALE_UP_THRESHOLD = 20000     # tokens per minute
SCALE_DOWN_THRESHOLD = 8000    # tokens per minute

# latency model (simple)
BASE_LATENCY_MS = 120
LATENCY_PER_GPU_LOAD_MS = 0.002   # latency increases with tokens load

# SLA
SLA_LATENCY_MS = 500




def load_workload(path):
    df = pd.read_csv(path)
    return df




def baseline_autoscale(df):
    """
    df needs column: total_tokens
    """
    gpu_count = 1
    gpu_history = []
    latency_history = []
    cost_history = []
    sla_violation_history = []

    for idx, row in df.iterrows():
        tokens = row["total_tokens"]

        # 1. scaling decisions
        if tokens > SCALE_UP_THRESHOLD and gpu_count < MAX_GPUS:
            gpu_count += 1
        elif tokens < SCALE_DOWN_THRESHOLD and gpu_count > MIN_GPUS:
            gpu_count -= 1

        # 2. latency simulation
        latency = BASE_LATENCY_MS + (tokens / gpu_count) * LATENCY_PER_GPU_LOAD_MS

        # 3. SLA violation
        sla_violated = 1 if latency > SLA_LATENCY_MS else 0

        # 4. cost accumulation
        cost = gpu_count * GPU_COST_PER_MIN

        gpu_history.append(gpu_count)
        latency_history.append(latency)
        cost_history.append(cost)
        sla_violation_history.append(sla_violated)

    df["gpu_count"] = gpu_history
    df["latency_ms"] = latency_history
    df["cost"] = cost_history
    df["sla_violated"] = sla_viation_history = sla_violation_history

    return df




def plot_metric(df, column, title, ylabel, filename):
    plt.figure(figsize=(10, 4))
    plt.plot(df["minute_bucket"], df[column])
    plt.title(title)
    plt.xlabel("Minute")
    plt.ylabel(ylabel)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, filename))
    plt.close()




def main():
    os.makedirs(PLOTS_DIR, exist_ok=True)

    print("Loading workload...")
    df = load_workload(WORKLOAD_PATH)

    print("Running baseline autoscaling simulation...")
    df = baseline_autoscale(df)

    df.to_csv("autoscaler_results.csv", index=False)
    print("Saved autoscaler_results.csv")

    # plots
    plot_metric(df, "gpu_count", "GPU Count Over Time", "GPUs", "gpu_over_time.png")
    plot_metric(df, "latency_ms", "Latency Over Time", "Latency (ms)", "latency_over_time.png")
    plot_metric(df, "cost", "Cost Per Minute", "Cost ($)", "cost_over_time.png")
    plot_metric(df, "sla_violated", "SLA Violations", "Violation", "sla_violations.png")

    print("\nPlots saved in /plots folder:")
    print(" - gpu_over_time.png")
    print(" - latency_over_time.png")
    print(" - cost_over_time.png")
    print(" - sla_violations.png")


if __name__ == "__main__":
    main()
