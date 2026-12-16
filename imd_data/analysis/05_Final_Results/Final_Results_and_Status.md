# India Rainfall Record Analysis Results and Status

## Main finding

Across 4,528 valid India grid cells, recent-period upper rainfall records (1991–2024) are more frequent than expected under a stationary climate for RX1, RX3, and monsoon RX1. The whole-year spatial permutation tests preserve spatial dependence by shuffling annual maps together. Across all three indices, the observed-to-expected record ratio exceeds one for each tested baseline (1901, 1921, and 1951). Raw permutation p-values are 0.00050–0.02149. A pooled Benjamini–Hochberg correction across the nine comparisons also rejects all nine, but the handbook does not define this pooled family; treat that correction as supplemental pending approval of the inferential family.

## National results

| Index | Baseline | Observed / expected ratio | Permutation p |
|---|---:|---:|---:|
| RX1 | 1901 | 1.619 | 0.00050 |
| RX1 | 1921 | 1.486 | 0.00050 |
| RX1 | 1951 | 1.288 | 0.00100 |
| RX3 | 1901 | 1.515 | 0.00050 |
| RX3 | 1921 | 1.380 | 0.00150 |
| RX3 | 1951 | 1.209 | 0.02149 |
| Monsoon RX1 | 1901 | 1.680 | 0.00050 |
| Monsoon RX1 | 1921 | 1.552 | 0.00050 |
| Monsoon RX1 | 1951 | 1.325 | 0.00050 |

Tests used 2,000 permutations and a plus-one p-value correction. The results are from `02_Stage_B_National_Statistical_Analysis/04_Observed_Expected_Record_Statistics/Step_10A_Observed_Expected_Record_Report.txt`, `05_Permutation_Test/Step_10B_Permutation_Test_Report.txt`, and `06_FDR_Correction/Step_10C_FDR_Correction_Report.txt`.

## Interpretation and robustness

- RX1 remains elevated under three-year block permutation: ratio 1.619, empirical p = 0.00050. Burn-in analyses also report ratios above one for the tested 10-, 20-, and 30-year burn-ins.
- Regional RX1 results vary with the baseline. With a 1901 baseline, all four reported regions pass the regional FDR threshold of 0.10. With a 1951 baseline, Central India and Southern Peninsula pass; Northeast and Northwest do not.
- The handbook-prescribed spatial-block analysis uses seed 5 and alpha=0.10 separately within each baseline; it reports 3 significant blocks for 1901 and 0 for 1951. A later seed-20261119 rerun reports 2 and 0. Two blocks are significant in both runs; the third is near the FDR threshold and sensitive to Monte Carlo draws. Use the seed-5 output as primary and report the alternate seed as sensitivity. See `FDR_and_Spatial_Block_Methods_Resolution.md`.
- The RX1 record-margin permutation tests are not significant (p = 0.147 for the 1901 baseline; p = 0.771 for 1951). The evidence supports more frequent records, not larger record-breaking margins.
- Recent RX1 lower records are also above their permutation expectation (ratios 1.553 and 1.218; p = 0.00050 and 0.01749 after the reported two-test FDR procedure). Therefore, the results do not support a conclusion that only upper extremes shifted. Lower-record results for other indices vary by index and roughness group.
- Roughness-stability sensitivity results retain elevated upper-record ratios for all three indices in the tested groups. Roughness is a proxy for spatial sampling changes, not a direct gauge-count record.

These are observational statistical results. They do not by themselves attribute the changes to human-caused climate change. The pooled national FDR family remains a methods decision because the handbook specifies raw national p-values but does not define that pooled correction.

## Completion status

| Component | Status |
|---|---|
| IMD annual rainfall inputs and prepared analysis outputs | Present; 1901–2024 annual files and 4,528-cell analyses are documented |
| National record-frequency analysis | Complete for RX1, RX3, and monsoon RX1 in the available outputs |
| Regional and spatial robustness analyses | Outputs present; handbook-conformant seed-5 result selected as primary, with alternate-seed sensitivity documented |
| CMIP6 inspection | Present |
| CMIP6 model record analysis and attribution | Not present; optional Stage D deferred at the user's direction |
| Manuscript and project report | Observational manuscript drafted in Markdown and DOCX. A comprehensive 30-page report consolidating Stage A–C outputs, figures, validation, sensitivity analyses, and Stage D inspection/deferment is available as `India_Rainfall_Record_Comprehensive_Project_Report_Final.docx` with its Markdown source. Final author/supervisor review remains. |
| DOCX visual QA | Not completed: the bundled renderer and LibreOffice are unavailable in this environment; Word page-layout review could not be completed. |
| Code | Original archive retained and unpacked; notebooks retained, but a verified end-to-end runner and locked environment are not present |

## Next work to complete the full research plan

1. Confirm whether the nine national comparisons form one inferential family; keep the pooled FDR correction supplemental until that choice is approved.
2. Use the handbook-seed spatial-block analysis as primary, report alternate-seed sensitivity separately, and ensure each map/table cites the matching output version.
3. Stage D is optional and deferred; the prepared compatibility script and run notes are retained if the extension is resumed later.
4. Review the observational manuscript with the supervisor, then revise for target journal or dissertation requirements; repeat page-layout QA in an environment with a working DOCX renderer.
5. Build a clean release repository with a pinned environment, one documented execution path, data-source/licensing notes, and a DOI archive.

## Key source outputs

- National observed/expected ratios: `02_Stage_B_National_Statistical_Analysis/04_Observed_Expected_Record_Statistics/Step_10A_Observed_Expected_Record_Report.txt`
- National permutation tests: `02_Stage_B_National_Statistical_Analysis/05_Permutation_Test/Step_10B_Permutation_Test_Report.txt`
- National FDR: `02_Stage_B_National_Statistical_Analysis/06_FDR_Correction/Step_10C_FDR_Correction_Report.txt`
- Record margins: `02_Stage_B_National_Statistical_Analysis/09_Record_Margin_Analysis/Step_12A_Record_Margin_RX1_Report.txt`
- Lower records: `02_Stage_B_National_Statistical_Analysis/11_Lower_Record_Analysis/Step_13A_RX1_Lower_Record_Report.txt`
- Regional FDR: `03_Stage_C_Regional_Spatial_Robustness/02_Regional_RX1_FDR/Step_14B_Regional_RX1_FDR_Report.txt`
- Spatial-block FDR resolution: `FDR_and_Spatial_Block_Methods_Resolution.md`; primary result: `03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_FDR_Report.txt`
- Roughness sensitivity: `03_Stage_C_Spatial_Robustness/03_Sensitivity_Analysis/S14b_Methodology_and_Results_Report.txt`
- CMIP6 inspection: `04_Stage_D_CMIP6/01_Data_Inspection`
- Consolidated project report: `05_Final_Results/India_Rainfall_Record_Comprehensive_Project_Report_Final.docx` and `India_Rainfall_Record_Project_Report.md`
- CMIP6 run status and script: `04_Stage_D_CMIP6/02_Model_Results/CMIP6_Run_Status.md` and `s15_cmip6_compat.py`


## Stage D update – 16 December 2026

Preliminary GFDL-ESM4 CMIP6 RX1day calculations have been completed using the available local data:

- Historical (1981–2014): observed/expected ratio = 1.534.
- Hist-nat (1981–2014): observed/expected ratio = 1.249.
- piControl: mean ratio = 0.516 across two available overlapping 124-year segments.

The historical and hist-nat results match the handbook's pilot values. However, the available 140-year piControl record provides only two segments, which is insufficient to establish the intended 95% natural-variability range.

Therefore, Stage D has preliminary single-model results, but multi-model analysis and formal attribution remain incomplete. This update supersedes the earlier statement that no CMIP6 model-derived record statistics were present. See `04_Stage_D_CMIP6/02_Model_Results/CMIP6_Run_Status.md`.
