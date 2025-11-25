# Baseline LLM Autoscaler (Threshold-Based)

This project implements a **simple rule-based autoscaler** for LLM inference workloads using:

- Threshold-based scaling (scale-up / scale-down)
- Synthetic LLM workload (generated from my Project 1 simulator)
- Cost model
- Latency model
- SLA violation detection

This is the **baseline** for my research on:
> Learning-based auto-scaling and cost optimization for LLM inference.

---

---

## Autoscaling Logic

### Scale Up  
If tokens_per_minute > 20,000 → add 1 GPU

### Scale Down  
If tokens_per_minute < 8,000 → remove 1 GPU

### Latency Model  
Simple linear model:


### Cost Model  


### SLA  
SLA = 500 ms  
If latency > 500 → violation

---

## How to Run

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1     # Windows
pip install -r requirements.txt

python autoscaler.py


