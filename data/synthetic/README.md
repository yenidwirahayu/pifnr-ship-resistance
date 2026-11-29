# Synthetic Data

This folder contains a schema-compatible synthetic dataset for verifying
the PIFNR pipeline without exposing restricted vessel records.

## Column Schema (matches NB00 canonical columns)

| Column | Unit | Description |
|---|---|---|
| LWL | m | Waterline length |
| B | m | Beam |
| TA | m | Aft draft |
| TF | m | Fore draft |
| Disp | Ton | Displacement |
| WSA | m² | Wetted surface area |
| CB | — | Block coefficient |
| CM | — | Midship coefficient |
| CP | — | Prismatic coefficient |
| VS | knots | Service speed |
| RS | kN | Full-scale total resistance (target) |

## Important

This synthetic data does NOT represent real vessel geometries or resistance
measurements. It is provided solely for code verification purposes.
