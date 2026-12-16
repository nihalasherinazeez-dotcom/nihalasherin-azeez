# Record-Breaking and Record-Shattering Statistics of Daily Rainfall over India (1901–2024)

## Project Overview

This M.Sc. dissertation investigates record-breaking and record-shattering
statistics of daily rainfall over India using the IMD 0.25-degree gridded
rainfall dataset for 1901–2024.

A model-based comparison using CMIP6 precipitation data from GFDL-ESM4
is included as Stage D.

## Project Stages

- Stage A: Data preparation and quality control.
- Stage B: National statistical and record analysis.
- Stage C: Regional and spatial robustness analysis.
- Stage D: CMIP6 model-based comparison and reproducibility archive.

## Data

### Observational data
IMD daily gridded rainfall data, 1901–2024, at 0.25-degree resolution.

### CMIP6 data
- Model: GFDL-ESM4
- Realization: r1i1p1f1
- Variable: Daily precipitation (pr)
- Experiments: historical, hist-nat and piControl

Raw observational and CMIP6 NetCDF data are not included in this repository.
Users must obtain data from the respective providers and follow their data
use and redistribution conditions.

## Code and Documentation

Main analysis directory:
`imd_data/analysis/`

Code archive:
`imd_data/analysis/07_Project_Code/`

Stage D analysis script:
`imd_data/analysis/04_Stage_D_CMIP6/02_Model_Results/s15_cmip6_compat.py`

Environment records:
- `imd_data/analysis/08_Documentation_Logs/environment_summary.txt`
- `imd_data/analysis/08_Documentation_Logs/Stage_D_Environment.txt`

Stage D package list:
`imd_data/analysis/requirements-stage-d.txt`

The code archive contains original notebook backups and reference scripts.
The complete sequential reproduction workflow has not yet been independently
verified. Consult the relevant scripts and documentation before execution.

## Stage D S15 Results

GFDL-ESM4 RX1day record ratios for 1981–2014:

| Experiment | Record ratio |
|---|---:|
| Historical (all forcings) | 1.534 |
| Hist-nat (natural only) | 1.249 |
| piControl (two available segments) | 0.515756 |

The piControl result is descriptive only. It is based on two overlapping
124-year segments and should not be interpreted as a robust natural-variability
range or as formal attribution evidence.

Only one model and realization were analysed. Formal attribution conclusions
are therefore not supported.

## Reproducibility Notes

- Preserve the random seeds used in the analysis scripts.
- Record Python and package versions.
- Do not upload raw IMD or CMIP6 data without permission.
- The analysis outputs and scripts should be checked against the documented
  methods before independent reproduction.

## Repository Status

The public GitHub release (v1.0.0) and Zenodo archive are published.

This repository contains analysis code, archived notebooks, documentation and selected derived results.

A complete clean-environment reproduction test and independent sequential reproduction have not yet been completed.
## Research Archive and DOI

The project source code, documentation, and selected research outputs are archived on Zenodo.

**Version:** 1.0.0  
**DOI:** https://doi.org/10.5281/zenodo.25297358

Please cite this archived project using its DOI.
