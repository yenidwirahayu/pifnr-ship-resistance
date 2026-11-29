"""
generate_synthetic.py

Generates a synthetic schema-compatible dataset for PIFNR pipeline verification.
This does NOT represent real vessel geometries or resistance measurements.

Run:
    python data/synthetic/generate_synthetic.py
"""

import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)
N = 100  # number of synthetic records

# Synthetic hull geometries (plausible ranges for displacement vessels)
LWL  = np.random.uniform(50, 200, N)
B    = LWL / np.random.uniform(5, 8, N)
TA   = B   / np.random.uniform(2.5, 4.0, N)
TF   = TA  * np.random.uniform(0.85, 1.0, N)
CB   = np.random.uniform(0.55, 0.85, N)
CM   = np.random.uniform(0.92, 0.99, N)
CP   = CB / CM
Disp = LWL * B * ((TA + TF) / 2) * CB * 1.025  # approx displacement in Ton
WSA  = 1.025 * LWL * (1.7 * (TA + TF) / 2 + B * CB)  # Denny approximation
VS   = np.random.uniform(8, 18, N)

# Synthetic RS using simplified ITTC-like formula (NOT real physics)
VS_ms = VS * 0.514444
Fr    = VS_ms / np.sqrt(9.80665 * LWL)
RS    = 0.5 * 1025 * VS_ms**2 * WSA * (0.075 / (np.log10(VS_ms * LWL / 1.188e-6) - 2)**2)
RS    = RS / 1000 * (1 + 0.3 * Fr**2)  # rough residual correction, kN

df = pd.DataFrame({
    "LWL": np.round(LWL, 3),
    "B":   np.round(B, 3),
    "TA":  np.round(TA, 3),
    "TF":  np.round(TF, 3),
    "Disp": np.round(Disp, 2),
    "WSA":  np.round(WSA, 2),
    "CB":   np.round(CB, 4),
    "CM":   np.round(CM, 4),
    "CP":   np.round(CP, 4),
    "VS":   np.round(VS, 2),
    "RS":   np.round(RS, 3),
    "hull_id": [f"SYNTH_{i+1:03d}" for i in range(N)],
    "synthetic": True,
})

out_path = Path(__file__).parent / "synthetic_schema_compatible.csv"
df.to_csv(out_path, index=False, encoding="utf-8-sig")
print(f"Synthetic dataset saved: {out_path} ({len(df)} rows)")
