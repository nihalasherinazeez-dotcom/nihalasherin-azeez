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

**Latest version:** 1.0.1

**Version-specific DOI (v1.0.1):** https://doi.org/10.5281/zenodo.25300456

**Concept DOI (all versions):** https://doi.org/10.5281/zenodo.25297358

Please cite the Concept DOI when referring to the project as a whole.

## Code Organization and Execution Guidance

### Original notebook backups

The following notebooks are preserved as research-development records:

| Notebook | Identified purpose |
|---|---|
| Untitled6.ipynb | IMD data inspection and validation |
| Untitled9.ipynb | Area-weight calculation and data loading |
| Untitled10.ipynb | S7/S8 permutation result inspection |
| Untitled11.ipynb | Regional-label and package checks |
| Untitled13.ipynb | Stage A data and quality-control checks |
| Untitled17.ipynb | India boundary and geometry inspection |
| Untitled18.ipynb | Stage B annual weighted record-trend plots |

### Reference scripts

The `02_Reference_Code_Archive` directory contains scripts for data loading, rainfall indices, quality control, regional analysis, national record tests, spatial analysis, sensitivity analysis and CMIP6 comparison.

The Stage D S15 analysis script is:
`imd_data/analysis/04_Stage_D_CMIP6/02_Model_Results/s15_cmip6_compat.py`

### Execution guidance

These files are archived research code, not a verified end-to-end software pipeline. Their original file paths and intermediate input requirements may need adjustment for another computer.

For independent reproduction:
1. Obtain the original IMD and CMIP6 input datasets from their providers.
2. Set up the Python environment using the supplied requirements and environment records.
3. Inspect the relevant scripts and notebooks for their required input files and output paths.
4. Reproduce the stages using the documented research methods.
5. Compare regenerated outputs with the archived results.

A complete clean-environment, sequential reproduction test has not yet been completed.
