# PIFNR: Data-Quality-Gated Physics-Informed Neural Regression
## for Ship Resistance Prediction from Real Towing-Tank Archives

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

Official implementation for:

> **Data-Quality-Gated Physics-Informed Neural Regression for Ship Resistance
> Prediction from Real Towing-Tank Archives**
> Wulandari et al., *Ocean Engineering* (under review)

---

## Pipeline Overview

```
NB00: Data Quality Audit (DQG v1.4.6)
  └─► 671 master records → 623 primary RS candidates → 566 modelling-eligible
NB01: Cache & Hull-Disjoint Split (v1.4.4)
  └─► 360 train / 81 val / 125 test (12 unseen hulls)
NB02: PIFNR Model Training & Evaluation
  └─► MAPE 17.3%, R²=0.8605 on 125 test records
NB03: Evidence Export
```

---

## Key Results

| Metric | Value |
|---|---|
| Test MAPE (5-member ensemble) | 17.3% |
| Test MAE | 38.2 kN |
| Test RMSE | 76.4 kN |
| Test R² | 0.8605 |
| Hull groups (test) | 12 unseen hulls |

---

## Repository Structure

```
pifnr-ship-resistance/
├── notebooks/                  # NB00–NB03 pipeline notebooks
├── src/
│   ├── dqg/                    # Data Quality Gate (NB00)
│   ├── model/                  # PIFNR architecture & loss functions
│   ├── training/               # Training loop (NB02)
│   └── evaluation/             # Metrics & diagnostics (NB02–NB03)
├── data/
│   └── synthetic/              # Schema-compatible synthetic data ONLY
├── reports/                    # Audit reports (structure only, no data)
├── outputs/                    # Cache & split manifests (structure only)
└── results/figures/            # Paper figures (Figures 1–4)
```

---

## Data Availability

The original towing-tank dataset is restricted institutional data from
**Laboratorium Hidrodinamika Indonesia, BRIN, Surabaya** and is **not included**
in this repository. A synthetic schema-compatible dataset is provided in
`data/synthetic/` for verifying code execution and pipeline logic only.

Raw data access is subject to institutional approval from BRIN.

---

## Physics Reference (ITTC-1957)

PIFNR uses a nominal seawater kinematic viscosity of
ν_S = 1.188×10⁻⁶ m²/s at 15°C (ITTC 1978) as a soft regularizer.
This is a reference value, not a measured facility-water property.

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/pifnr-ship-resistance.git
cd pifnr-ship-resistance
pip install -r requirements.txt
```

---

## Citation

```bibtex
@article{wulandari2026pifnr,
  title   = {Data-Quality-Gated Physics-Informed Neural Regression for
             Ship Resistance Prediction from Real Towing-Tank Archives},
  author  = {Wulandari, Amalia Ika and Indiaryanto, Mahendra and
             Rahayu, Yeni Dwi and {Khairunnisa'} and Syahab, Husein},
  journal = {Ocean Engineering},
  year    = {2026},
  note    = {Under review}
}
```

---

## License

MIT License — see [LICENSE](LICENSE) for details.
