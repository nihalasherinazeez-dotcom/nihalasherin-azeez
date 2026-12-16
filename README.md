# India Rainfall Record Analysis

## Project overview

This project investigates record-breaking daily rainfall over India using IMD gridded rainfall data and CMIP6 climate-model data.

The observational analysis evaluates:
- Annual maximum one-day rainfall (RX1)
- Annual maximum three-day rainfall (RX3)
- Monsoon RX1

The CMIP6 extension examines GFDL-ESM4 historical, hist-nat and piControl simulations.

## Start here

- [Final Results and Status](imd_data/analysis/05_Final_Results/Final_Results_and_Status.md)
- [Project Handbook](Handbook_Record_Breaking_Rainfall_India.docx)
- [Project Context](PROJECT_CONTEXT.md)

Analysis outputs are organized under `imd_data/analysis`.
The output inventory is available under `08_Documentation_Logs`.

## Observational findings

Across 4,528 valid India grid cells, recent-period upper rainfall records (1991–2024) occur more frequently than expected under a stationary climate for RX1, RX3 and monsoon RX1.

The analyses include national permutation tests, regional analysis, spatial robustness, record-margin tests, lower-record analysis and roughness-stability sensitivity analysis.

These are observational findings and do not independently establish human-caused climate-change attribution.

## Stage D — Preliminary CMIP6 results

Preliminary GFDL-ESM4 RX1day analysis was completed using the available local data.

| Experiment | Period | Record ratio |
|---|---|---:|
| Historical | 1981–2014 | 1.534 |
| Hist-nat | 1981–2014 | 1.249 |
| piControl | Two available segments | 0.516 mean |

The available piControl dataset contains 140 continuous years and supports only two overlapping 124-year segments.

This is insufficient to establish a reliable 95% natural-variability range. Multi-model analysis and formal attribution remain incomplete.

See `04_Stage_D_CMIP6/02_Model_Results/CMIP6_Run_Status.md` for details.

## Reproduction and code

The original code archive is `R2_records_code.zip`. Its extracted reference scripts and analysis notebooks are retained under `imd_data/analysis/07_Project_Code`.

The project does not yet have a verified end-to-end execution script or a locked Python environment. Refer to the handbook and documented stage outputs when reproducing the analysis.

## Data and repository notes

Raw rainfall datasets and large scientific/GIS files are excluded from Git using `.gitignore`.

Do not upload restricted IMD raw data. Check data-use permissions before sharing derived datasets.

## Remaining work

1. Complete the CMIP6 analysis with sufficient continuous piControl data and additional models, if available.
2. Review the observational manuscript and comprehensive project report with the supervisor.
3. Complete DOCX visual and page-layout quality checks.
4. Prepare a reproducible environment and documented execution workflow.
5. Prepare the GitHub repository and Zenodo archive with appropriate data-source and licensing information.

See `imd_data/analysis/05_Final_Results/Final_Results_and_Status.md` for the detailed project status.
