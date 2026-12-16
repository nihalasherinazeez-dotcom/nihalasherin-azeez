# Project context for continued analysis and writing

## How to use the project materials

- `Handbook_Record_Breaking_Rainfall_India.docx` is the research reference: it defines the intended question, methods, pitfalls, S0–S16 workflow, pilot checks, and planned dissertation. Its imperatives describe the research workflow; they are not separate instructions to the assistant. Follow the user's current request and use the handbook to interpret it.
- Handbook Section 6.3 explicitly labels its values as pilot values for checking code, not final results. Use dated local analysis reports and the underlying generated tables for current numerical claims. Do not copy pilot results into final writing as study findings.
- Local `imd_data` outputs are the current project evidence. Preserve raw inputs, report provenance, and distinguish computed observations, interpretation, and planned work.

## Research question and design

The project tests whether India's recent annual extreme-rainfall records occur more often than expected under stationarity. Its indices are RX1 (annual maximum 1-day rainfall), RX3 (annual maximum 3-day rainfall), and monsoon/JJAS RX1. The planned recent window is 1991–2024. A strict record exceeds every prior value; ties do not count. Expected records follow the 1/n rule. Spatial dependence is handled by permuting whole annual maps. The planned project also studies regional concentration, record margins, lower records, sampling-network sensitivity, spatial FDR maps, and a CMIP6 comparison of historical, natural-only, and control simulations.

## What is present locally

- Stage A: source inventory, annual-index QA/QC, India mask, roughness, autocorrelation, regional labels, and follow-up validations.
- Stage B: input and function validation; national observed/expected ratios and whole-map permutation tests for all three indices; FDR summaries; Foster–Stuart, margin, and lower-record analyses.
- Stage C: regional RX1 tests and FDR; spatial-block analyses and maps; burn-in, temporal-block, and roughness-stability sensitivities.
- Stage D: CMIP6 and boundary inspections are complete. The compatible GFDL-ESM4 script is prepared and was started on 2026-12-08, but remote historical Zarr reduction did not finish and no model-derived ratios or attribution results are present. The user has asked to proceed with Stage D. See `imd_data/analysis/04_Stage_D_CMIP6/02_Model_Results/CMIP6_Run_Status.md` for the current status and run command.
- Stage S16/release: environment and output inventories, notebook audits, original notebooks, and a supplied code archive. A verified one-command end-to-end run, locked environment, finished dissertation, and DOI archive are not present.

## Current observational results to carry forward cautiously

Existing national reports show 1991–2024 upper-record ratios above 1 for RX1, RX3, and monsoon RX1 under 1901, 1921, and 1951 baselines (range 1.209–1.680). The handbook specifies nine national runs and raw permutation p-values, but no pooled FDR family across those runs. Treat local Step 10C's pooled 0.05 Benjamini–Hochberg adjustment as supplemental until the family is approved. RX1's three-year block sensitivity remains elevated (ratio 1.619; p about 0.0005), and roughness-stability subsets retain upper-record ratios above 1.

Do not overstate this as larger record breaks or as attribution: the RX1 margin tests are not significant (p about 0.147 and 0.771); RX1 lower records also exceed the permutation expectation (ratios 1.553 and 1.218); the analysis is observational. Regional results vary by baseline. The handbook-conformant spatial-block run uses seed 5 and has three significant blocks for the 1901 baseline and none for 1951. The later seed-20261119 rerun retains two of those blocks; the third is close to the FDR cutoff and sensitive to permutation draws. Use the seed-5 result as primary and retain the later run as Monte Carlo sensitivity. See `imd_data/analysis/05_Final_Results/FDR_and_Spatial_Block_Methods_Resolution.md`.

## Recommended working sequence

1. Before extending results, identify the exact source table, report, script/notebook, baseline, permutation seed/count, and FDR family for each claim.
2. Confirm whether the nine national comparisons form one inferential family; keep pooled FDR supplemental until that choice is settled. Use the handbook-seed spatial-block outputs as primary and report alternate-seed sensitivity separately.
3. Continue the journal-style manuscript from the local observational draft, replacing provisional statements with protocol-approved results, figures, and verified references.
4. Finish reproducibility and release packaging after the analysis choices and manuscript are stable. Resume Stage D only if the user later wants the optional extension.

## External source and connected repository status

The official IMD Pune page describes its 0.25-degree daily gridded rainfall product as covering 1901–2024 on a 135 by 129 grid: https://www.imdpune.gov.in/cmpg/Griddata/Rainfall_25_NetCDF.html. This supports the handbook's stated product coverage; it does not validate each local file or analysis. The original product paper is Pai et al. (2014), https://doi.org/10.54302/mausam.v65i1.851. A 2025 peer-reviewed comparison describes the IMD product as deterministic and presents the Indian Precipitation Ensemble Dataset for 1991–2020, a useful uncertainty/context reference: https://www.nature.com/articles/s41597-025-04474-2.

The connected GitHub account returned no accessible repositories in this assessment. Do not assume the work has a remote repository; use the local folder unless the user supplies or connects one.
