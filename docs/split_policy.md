# Hull-Disjoint Split Policy (NB01 v1.4.4)

## Primary Split: Reviewer-Safe (v1.2)

- Type: Hull-disjoint, stratified by median RS per hull
- Train: 360 rows / 36 hulls
- Validation: 81 rows / 9 hulls
- Test: 125 rows / 12 unseen hulls
- Main claim: **YES**

## Supporting Split: Domain-Bounded (v1.4)

- Post-split constraints applied (no extrapolation in test, no tiny RS)
- Main claim: **NO** (supporting analysis only)

## Physics Reference

- ν_S = 1.188×10⁻⁶ m²/s (seawater 15°C, ITTC 1978) — CORRECTED from v1.4.1
- ITTC_RF_kN is an independent ship-scale friction estimate, NOT RTM × Λ³
- ITTC_RF_kN_SS_based requires Lambda column (currently unavailable)

## Scaler Policy

- Scalers are fitted on training split only
- features_RS.npz and features_RS_reviewer_safe.npz use DIFFERENT scalers
- Do NOT cross-apply scalers

## LOHO Diagnostics

- 57-fold leave-one-hull-out across all hull groups
- val_type = hull_level (~10% hulls per fold)
- Not used for main claim; diagnostic only
