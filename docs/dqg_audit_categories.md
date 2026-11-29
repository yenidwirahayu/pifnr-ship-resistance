# Data Quality Gate — Audit Categories (NB00 v1.4.6)

## DQG Flag Reference

| Flag | Description |
|---|---|
| CHECK_NUMERIC_PARSING | Numeric parsing failed or ambiguous |
| CHECK_DECIMAL_SEPARATOR | Comma used as decimal separator |
| CHECK_THOUSAND_SEPARATOR | Thousand separator detected |
| CHECK_DECIMAL_POINT_LOSS | Decimal point loss suspected |
| CHECK_LWL_EXTREME | LWL > 400 m (extreme value) |
| CHECK_COLUMN_SHIFT | Column shift detected (VM > 20) |
| CHECK_SCHEMA_VARIANT | Schema variant row detected |
| CHECK_RS_PE_COLUMN_SWAP | RS/PE column swap suspected |
| SUSPECTED_RS_PE_SWAP | High-confidence RS/PE swap |
| SUSPECTED_COMPLEX_COLUMN_ANOMALY | Complex column anomaly |
| CHECK_UNRESOLVED_PE_ANOMALY | PE anomaly unresolved |
| CHECK_UNIT_SCALE_MISMATCH | Unit scale mismatch |
| CHECK_COEFFICIENT_SCALE_AMBIGUOUS | Coefficient scale ambiguous |
| CHECK_COEFFICIENT_SCALE_INVALID | Coefficient scale invalid |
| CHECK_JUNK_ROW | Junk or non-numeric row |
| CHECK_MISSING_TARGET | RS and RM both missing |
| CHECK_PARTIAL_EMPTY_COLUMNS | Partial empty columns |
| CHECK_PE_CONSISTENCY | PE inconsistent with RS × VS |
| CHECK_PE_MONOTONICITY | PE non-monotonic with speed |
| CHECK_NEAR_DUPLICATE_HULL_VARIANT | Near-duplicate hull geometry |
| CHECK_EXTREME_TRIM | Extreme trim ratio > 0.30 |
| TRIM_DETECTOR_INACTIVE_EVEN_KEEL_DATASET | Even-keel dataset |
| ROUNDED_FROM_FLOAT_ARTIFACT | Speed rounded from float |
| CHECK_SEQUENTIAL_INDEX_LEAK | Sequential index leak detected |
| CHECK_NEGATIVE_CRES | Negative residual resistance |
| CHECK_SEVERE_NEGATIVE_CRES | Severe negative CRES |
| CHECK_HIGH_FR | Froude number > 0.45 |
| CHECK_COEFFICIENT_PHYSICAL_BOUND_EXCEEDED | Coefficient out of physical range |
| CHECK_RM_SCALE_ANOMALY | RM scale anomaly (IQR 3×) |

## Manifest Status

| Status | Meaning |
|---|---|
| PASS | No critical flags |
| PASS_WITH_DATA_CAVEAT | Critical flags present but pipeline may proceed |
| CHECK_MANUAL_HULL_REVIEW | Manual review required |
| BLOCKED_CRITICAL_DATA_QUALITY | Pipeline blocked |

## Domain Expert Locks (NB00 v1.4.6)

| Lock | Aspect | Status |
|---|---|---|
| LOCK-04 | Form factor 1+K range | PENDING |
| LOCK-05 | Correlation allowance CA | PENDING |
| LOCK-06 | WSA scale (model vs full-scale) | PENDING |

*Note: LOCK-04/05/06 are preserved as explicit domain caveats.*
*CTS/RTS extrapolation is disabled until all locks are resolved.*
