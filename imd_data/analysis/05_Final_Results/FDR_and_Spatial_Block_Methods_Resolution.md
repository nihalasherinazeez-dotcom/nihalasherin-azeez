# FDR and spatial-block methods resolution

## Decision basis

The handbook is the project's reference protocol. Its S13 code fixes 1-degree blocks, a minimum of 8 valid cells per tested block, 2,000 whole-year map permutations, NumPy seed 5, and separate Benjamini–Hochberg families for each baseline at alpha 0.10. The supplied local reference script `07_Project_Code/02_Reference_Code_Archive/s13_map.py` contains these same settings.

## Spatial-block result to use as primary

The local Step 15A report records the handbook's seed (5), 2,000 permutations, 286 tested blocks, and alpha 0.10. Its primary result is 3 significant blocks for the 1901 baseline and 0 for the 1951 baseline. The three 1901 blocks are 25_90, 34_78, and 35_79. Use this report/table/map set as the protocol-conformant result:

- `03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_FDR_Report.txt`
- `03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_Block_Results.csv`
- `03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_Block_Summary.csv`

## Alternate-seed rerun

The later S13 pipeline used seed 20261119, still with 2,000 permutations and alpha 0.10. It finds 2 significant 1901-baseline blocks and 0 for 1951. Blocks 25_90 and 34_78 remain significant. Block 35_79 changes from raw p=0.00050 and adjusted q=0.07146 under seed 5 to raw p=0.00150 and adjusted q=0.10720 under seed 20261119. The result is near the FDR cutoff and sensitive to Monte Carlo permutation draws. Preserve this as an alternate-seed sensitivity result; do not merge its map with the seed-5 table.

Relevant alternate-seed outputs are in `03_Stage_C_Regional_Spatial_Robustness/03_Spatial_Record_Ratio_Analysis/`, especially `S13_Step4_Spatial_Block_Permutation_Report.txt`, `S13_Step5_Spatial_Block_FDR_Report_Alpha010.txt`, and `S13_Step5_Spatial_Block_FDR_Results_Alpha010.csv`.

## National FDR family

The handbook's national S7–S8 procedure specifies nine runs, 2,000 whole-map permutations per run, and a raw one-sided permutation p-value per run. It does not prescribe a pooled FDR correction across the nine combinations of index and baseline. Local Step 10C adds a Benjamini–Hochberg correction over those nine results at alpha 0.05 and itself labels the testing family provisional. Keep the raw p-values and null ranges as the handbook-aligned national results. If Step 10C is reported, label it a supplementary pooled correction and state its family explicitly; do not describe it as a handbook-prespecified confirmatory analysis.

## Remaining methods decision

Before manuscript submission, confirm whether the nine national comparisons are a single inferential family or separate planned comparisons. The answer affects how Step 10C is framed, not the underlying ratios or permutation p-values. Any map, table, and prose must identify the permutation seed and corresponding output version.
