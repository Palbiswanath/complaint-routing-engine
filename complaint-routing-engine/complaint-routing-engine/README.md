# 🤖 Customer Complaint Classification & Routing Engine

> **TCS & AMD AI Hackathon — AGENTS_004**

Automatically classify incoming customer complaints, prioritize them by severity, and route to the correct team — all with real-time SLA awareness, powered by open-source AI.

---

## 🚀 Demo

```
Input:  "My internet has been down for 2 days. I work from home — this is urgent!"

Output:
  Category   : Network        (confidence: 92%)
  Priority   : High
  SLA        : 2 hours
  Routed to  : Network_Support
  Deadline   : 2024-01-15 11:00
```

---

## 🏗️ Architecture

```
Incoming Complaint
       ↓
[Pre-processing] — normalize, truncate
       ↓
[Zero-Shot LLM Agent]
  Model: facebook/bart-large-mnli (open-source, HuggingFace)
  Runs locally on AMD GPU via ROCm
       ↓
[Category Classifier]  →  [Priority Scorer]  →  [SLA Calculator]
       ↓
[Routing Engine]  →  Team Assignment + Escalation Logic
       ↓
[Live Dashboard]  —  Plotly visualizations
```

---

## 📁 Project Structure

```
complaint-routing-engine/
├── notebooks/
│   └── complaint_routing_agent.ipynb   ← Main submission notebook
├── src/
│   └── complaint_router.py             ← Core routing logic
├── data/
│   ├── complaints_sample.csv           ← 30 labeled sample complaints
│   └── classified_complaints.csv       ← Model outputs (generated)
├── tests/
│   └── test_router.py                  ← Unit tests
├── docs/
│   └── architecture.md
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Run

```bash
# 1. Clone repo
git clone https://github.com/YOUR_USERNAME/complaint-routing-engine.git
cd complaint-routing-engine

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch Jupyter
jupyter lab notebooks/complaint_routing_agent.ipynb
```

---

## 🧠 Model Details

| Component | Details |
|-----------|---------|
| **LLM Model** | `facebook/bart-large-mnli` |
| **Type** | Zero-shot classification (no fine-tuning) |
| **License** | MIT (fully open-source) |
| **GPU Support** | AMD ROCm via PyTorch |
| **Inference** | ~200–400 ms/complaint on CPU, <50 ms on GPU |

---

## 📊 Key Features

- ✅ **Zero-shot classification** — no labeled training data needed
- ✅ **8 complaint categories** with smart routing rules
- ✅ **Priority scoring** (Critical / High / Medium / Low)
- ✅ **Dynamic SLA** calculation based on category × priority
- ✅ **Escalation logic** for Critical cases
- ✅ **AMD GPU ready** — leverages provisioned compute
- ✅ **Live dashboard** — Plotly charts for real-time monitoring
- ✅ **Batch + stream** processing modes

---

## 🏆 Categories & Teams

| Category | Default Team | Base SLA |
|----------|-------------|----------|
| Network | Network_Support | 4 hrs |
| Billing | Billing_Team | 8 hrs |
| Security | Security_Team | 1 hr |
| Technical | Technical_Support | 24 hrs |
| Account | Account_Management | 24 hrs |
| Field_Service | Field_Ops | 8 hrs |
| Cancellation | Retention_Team | 24 hrs |
| Service_Quality | Customer_Care | 12 hrs |

---

## 👥 Team

Built for the **TCS & AMD AI Hackathon** — AGENTS_004 track.
