# India rainfall record analysis project report

## Consolidated account of completed work through 3 December 2026

**Project period:** 1901–2024 observational rainfall record analysis  
**Primary study window:** 1991–2024  
**Spatial domain:** 4,528 valid 0.25-degree grid cells within the India analysis mask  
**Project stages covered:** data preparation, national statistics, regional analysis, spatial and temporal robustness, and CMIP6 data inspection

## Executive summary

This report consolidates the analysis outputs retained in the project archive through 3 December 2026. The completed observational work tests whether strict upper rainfall records in 1991–2024 occurred more often than expected under a stationary record process. It covers annual maximum one-day rainfall (RX1), annual maximum three-day rainfall (RX3), and June–September maximum one-day rainfall (JJAS RX1), using baselines beginning in 1901, 1921, and 1951.

The central result is consistent across the nine national index–baseline comparisons: area-weighted upper-record ratios exceed one, ranging from 1.209 to 1.680. Whole-map permutation p-values range from 0.00050 to 0.02149. These results indicate an excess of recent upper records in the analyzed gridded observational product relative to the specified stationary reference. They do not by themselves show a change in rainfall magnitude, identify a cause, or establish anthropogenic attribution.

Three qualifications materially shape interpretation. First, the standardized size of new RX1 records was not unusual in the available margin tests. Second, recent RX1 lower records also exceeded their permutation expectation in separate tests, so the results do not indicate that only upper extremes changed. Third, spatial-block significance is sparse and sensitive near the false discovery rate (FDR) cutoff: under the handbook procedure, three of 286 blocks pass for the 1901 baseline and none for 1951; an alternate random seed removes one of the three. Regional estimates also vary with the baseline.

The archive documents extensive input validation, quality checks, synthetic-method testing, permutation tests, maps, tabular outputs, notebook inventories, and sensitivity analyses. Stage A and the reported Stage B–C computations are complete in the retained outputs. Stage D CMIP6 datasets and boundaries were inspected, and a compatibility script was prepared, but its optional model-based record analysis was not completed. No CMIP6 model result or attribution finding is included here.

## Report scope and evidence convention

The report describes results recorded in the local analysis reports, tables, maps, notebooks, and scripts. It distinguishes computed results from inspection-only work and from interpretation. Numeric values are reported at the precision used in the retained outputs or rounded for readability. Where the archive contains more than one version of a method or output, the version selected for interpretation is identified and the competing version is described as sensitivity evidence.

The handbook supplied with the project is the procedural reference. Project output reports are the evidence for execution and numerical results. The report does not rerun analyses, regenerate missing outputs, or fill gaps by inference. The exact file paths listed in the appendices are relative to `imd_data\analysis` unless otherwise specified.

## Contents

1. Project question and analytical design  
2. Data sources and preparation  
3. Stage A: quality control, spatial mask, and diagnostics  
4. Record definitions and statistical framework  
5. Stage B: national record-frequency results  
6. Supporting national analyses  
7. Stage C: regional and spatial robustness  
8. Interpretation and limitations  
9. Stage D: CMIP6 inspection and deferred analysis  
10. Reproducibility, archive, and recommendations  
Appendix A. Complete national result tables  
Appendix B. Figure catalogue  
Appendix C. Output and code inventory  
Appendix D. Glossary and reporting notes

## 1. Project question and analytical design

The project asks whether very high rainfall events have become more prominent in the recent part of the observational record over India. Instead of focusing only on fixed rainfall thresholds, the main analyses use record events: a year is a record at a grid cell when its value exceeds every value previously observed at that cell since the selected baseline. Record statistics are useful for comparing sequences with different local rainfall scales, but the interpretation depends on assumptions about stationarity, independence, ties, and missing observations.

The observational time series span 1901–2024. The recent period is 1991–2024, comprising the final 34 years. Three starting years are used to examine sensitivity to the length of the reference history: 1901, 1921, and 1951. The principal indices are RX1, RX3, and JJAS RX1. The analysis is spatially explicit at the 0.25-degree grid-cell level, then summarized nationally with cosine-latitude area weights or within regions and one-degree blocks.

Work was organized into four stages. Stage A reconstructed and validated annual data, defined the spatial analysis mask and regions, and calculated spatial diagnostics. Stage B implemented and validated record functions and estimated national record ratios with permutation inference and supporting tests. Stage C examined regional differences, one-degree spatial blocks, temporal blocking, burn-in, and roughness stability. Stage D inspected CMIP6 data availability and boundaries, with model record analysis treated as an optional extension. Stages A–C have retained result outputs; Stage D model results do not.

### 1.1 Main estimand

For each index and baseline, the observed recent record count is compared with the count expected under a stationary continuous independent sequence. At each chronological position (n), the probability of a new record is (1/n); the expected number for the recent positions is the sum of those probabilities. The reported national ratio is the observed area-weighted recent record count divided by its expected weighted count. A ratio above one means that more weighted records occurred than the stationary reference predicts. The ratio is a relative frequency measure and is not a trend in millimetres of rainfall.

### 1.2 Questions addressed by supporting analyses

The additional analyses ask whether the national result appears in regional summaries; whether it is concentrated in individual one-degree blocks; whether conclusions persist when temporal order is perturbed in multi-year blocks; whether excluding early years changes the ratio; whether grid cells with more stable roughness show similar results; whether upper records are accompanied by lower records; and whether new records are unusually large relative to local variability. These are related but distinct estimands. A positive result in one does not automatically answer the others.

## 2. Data sources and preparation

The observational source is the India Meteorological Department (IMD) 0.25-degree daily gridded rainfall product, with annual data prepared for 1901–2024. The archive contains 124 raw annual `.grd` files and 124 year-specific NetCDF files. The analysis grid has 129 latitude positions and 135 longitude positions, or 17,415 grid positions in total. The final analysis mask includes 4,528 complete, positive-rainfall India grid cells.

The prepared annual dataset contains seven variables: RX1, RX3, JJAS RX1, JJAS total rainfall, annual total rainfall, wet-day count, and day of the RX1 maximum. The Stage A report records annual file structure and variable-level QA/QC before the record analyses. The data branch also retains combined and derived NetCDF products, state boundary components, and earlier Stage B outputs. Those products are not interchangeable with the final 4,528-cell analysis table; each analytical report should be read with its stated mask and period.

### 2.1 Annual completeness and grid dimensions

The annual-file check found 124 files, no missing years, and a consecutive 1901–2024 sequence. The reconstructed combined dataset contains 124 years on the 129 by 135 grid. Each of the seven variables has 2,159,460 possible year–grid values before masking. The original full-grid reports show 1,543,924 missing values for each variable, consistent with the common land/domain support used in the archive; the missing pattern was identical across years and across all seven variables.

### 2.2 India mask construction

The mask report records 40 boundary features in EPSG:4326. Of 17,415 grid centers, 4,651 were inside the India boundary. Of those, 4,628 were complete for RX1 across the 124-year period, and 4,528 were complete and positive. The final record-analysis mask therefore includes 4,528 grid cells. A further 273 complete positive cells were outside the India spatial boundary and excluded. Mask choice matters: a center-in-polygon rule and the subsequent complete-positive requirement define the estimand's spatial support.

### 2.3 Derived spatial categories and weights

The final region file assigns each selected grid cell to Central India (CI), Northeast (NE), Northwest (NW), or Southern Peninsula (SP). The classification report confirms that regional counts match the preceding inspection step and that the saved NetCDF passed verification. The national analyses use cosine-latitude weights normalized to sum to one, as recorded in the statistical input and national result reports. This approximates area weighting on a regular latitude–longitude grid. The regional tests use the region definitions stored in the archive; their estimates should not be interpreted as independent national contributions because neighboring cells and common years remain dependent.

## 3. Stage A: quality control, spatial mask, and diagnostics

### 3.1 Final variable QA/QC

The final QA/QC report checks 561,472 values per variable (4,528 cells by 124 years), for 3,930,304 values across seven variables. No variable has missing, infinite, or negative values within the final analysis mask. All variables pass the report's finite, negative-value, and range checks. Zero values occur in JJAS RX1 (24 values), JJAS total (24), and wet days (186 values); zeros are retained as valid observations rather than automatically treated as errors. RX1 has an analysis-mask mean of 86.658 mm and a maximum of 979.145 mm; RX3 has a mean of 147.400 mm and a maximum of 2,514.754 mm. JJAS RX1 mean is 79.964 mm; annual total mean is 1,118.156 mm; JJAS total mean is 845.058 mm; wet days mean is 65.719; and day-of-RX1 mean is 214.490. These are pooled descriptive summaries over the selected cell-years, not regional or temporal trend estimates.

The Stage A verification is important because record functions need consistent time support: a missing year can change which earlier value is considered the record, while silently filling or dropping cells can change the national weights. The archived checks establish complete time series for the final mask. They do not establish that the gridded estimates are unbiased or that their observational uncertainty is constant over time.

### 3.2 Region counts

| Region | Cells | Share of final mask |
|---|---:|---:|
| Central India (CI) | 1,522 | 33.613% |
| Northeast (NE) | 689 | 15.216% |
| Northwest (NW) | 1,468 | 32.420% |
| Southern Peninsula (SP) | 849 | 18.750% |
| **Total** | **4,528** | **100.000%** |

These cell counts are relevant for regional precision and spatial aggregation. The smaller NE region has fewer selected grid cells than the other three regions. The later permutation and FDR procedures work with region or block-level statistics; raw counts alone do not describe effective sample size under spatial dependence.

### 3.3 Spatial roughness

Spatial roughness was calculated as a relative difference between neighboring RX1 grid cells and summarized annually. The mean annual roughness over 1901–2024 is 0.249633, with an annual minimum of 0.181490 and maximum of 0.301087. Selected decadal means are 0.215822 for the 1901s, 0.253869 for the 1951s, 0.273854 for the 1981s, 0.283537 for the 1991s, 0.247286 for the 2011s, and 0.265621 for 2021–2024. This non-monotone series is a diagnostic description of the gridded field, not a direct observation of gauge-network density or a correction for changing measurement practices.

The lag-1 autocorrelation diagnostic for RX1 across cells gives mean (r_1=0.094154), median (0.079839), 5th percentile (-0.089712), and 95th percentile (0.335591). Approximately 18.1% of selected cells have (r_1>0.2); the range is (-0.227046) to (0.662480). This variability signals that temporal dependence is not identical across the grid. The stationarity and permutation analyses should therefore be interpreted with the specific temporal null design in view.

### 3.4 Roughness validation and an unresolved lineage discrepancy

Step 8A reports 4,476 valid roughness cells out of 4,528 and 52 cells missing for every year. The missing cells have no valid western or southern neighbor under the original directional calculation. Step 8D independently compares the original west/south-neighbor calculation and reports close agreement on 555,024 common values: maximum absolute difference (2.03\times10^{-7}), mean absolute difference (8.63\times10^{-9}). This supports the numerical implementation where the method is defined.

There is a separate lineage inconsistency: the S14b roughness-stability report says that all 4,528 cells are complete for 1951–2024 for all three indices and reports zero exclusions. The Stage A roughness validation says 52 roughness cells are persistently missing. The archive does not establish whether S14b used an alternative roughness surface, a different neighbor rule, or a filled version. Therefore S14b is reported as its own retained sensitivity output, but its cell-level linkage to the validated Stage A roughness surface should be confirmed before making it a definitive roughness robustness claim.

![Stage A spatial roughness trend across the analysis period.](../01_Stage_A_Data_Preparation/05_Spatial_Roughness/India_RX1_Spatial_Roughness_Trend.png)

![Distribution of cell-level lag-1 autocorrelation for RX1.](../01_Stage_A_Data_Preparation/06_Autocorrelation/India_RX1_Lag1_Autocorrelation_Distribution.png)

## 4. Record definitions and statistical framework

### 4.1 Upper and lower records

An upper record at a grid cell is a value strictly greater than every earlier value since the baseline start. A value tied with the previous maximum is not counted as a new upper record. A lower record is defined analogously as a value strictly below every earlier value. The first observation in a sequence is conventionally counted as both an upper and a lower record in the Foster–Stuart full-sequence statistic. Recent-period record counts apply to 1991–2024, with the baseline-specific expected count adjusted for each year's chronological position.

### 4.2 Expected record counts and observed-to-expected ratios

For a continuous independent stationary sequence, the probability that observation (n) is a new upper record is (1/n). The expected count in the 1991–2024 positions is therefore the sum of (1/n) over those positions. This same expectation applies to lower records under the symmetric continuous stationary reference. The national ratio compares the observed weighted count with that expectation. An expected weighted count is less than one because the weights sum to one; it is a weighted average per cell, not the total event count over all 4,528 cells.

### 4.3 Whole-map permutation tests

The main Stage B national procedure shuffles complete annual spatial maps across time. Each permutation moves every selected cell's value for a given year together, preserving the observed spatial field for each annual map while changing map order. The test asks whether the recent record count is unusually high relative to the shuffled temporal ordering. The national runs use 2,000 permutations and seed 20261118. The plus-one p-value is ((1 + \text{number of null statistics at least as large as observed})/2001). With 2,000 draws, the smallest possible reported one-sided p-value is approximately 0.00050. Permutation inference is conditional on the observed set of annual maps and the exchangeability implied by shuffling them.

### 4.4 Multiple testing

Regional FDR families are defined separately by baseline across four regions, at alpha 0.10. The handbook spatial-block procedure defines 286 eligible blocks per baseline and applies Benjamini–Hochberg correction separately by baseline at alpha 0.10. The national Step 10C output instead pools nine tests (three indices by three baselines) at alpha 0.05 and marks all nine significant, but its own report says this family is provisional. The handbook does not specify that pooled family. This report presents the raw national permutation results as primary and the pooled FDR as supplemental pending a project-level decision on the inferential family.

### 4.5 Simulation-based method checks

Stage B includes seven synthetic-function checks, all reported as passing. A synthetic no-trend experiment with 124 years and 500 independent cells produced a mean record count of 5.4028 against an expected 5.4015; the recent-to-expected ratio was 0.9978. Under an imposed upward trend, the corresponding ratio was 1.4852. The validation report also notes that spatially correlated fields have a substantially wider null range than independent cells (15.17 times in the reported comparison). This supports using whole-map rather than cell-independent resampling for aggregate inference. Simulation checks validate implementation behavior under the chosen synthetic setups; they do not prove that the observational data satisfy the stationary null assumptions.

## 5. Stage B: national record-frequency results

### 5.1 Overview

All nine national observed-to-expected ratios exceed one. The largest ratio is JJAS RX1 with the 1901 baseline (1.679939); the smallest is RX3 with the 1951 baseline (1.208768). The ratio decreases as the baseline begins later for each index, consistent with the larger denominator in the expected recent record count when fewer pre-1991 positions are available. Each baseline estimates a distinct comparison, so this pattern should not be read as evidence of a single monotone baseline effect without a formal contrast.

| Index | Baseline | Observed weighted count | Expected weighted count | Ratio | Permutation p |
|---|---:|---:|---:|---:|---:|
| RX1 | 1901 | 0.516484 | 0.318953 | 1.619308 | 0.000500 |
| RX1 | 1921 | 0.584648 | 0.393570 | 1.485500 | 0.000500 |
| RX1 | 1951 | 0.785267 | 0.609479 | 1.288423 | 0.001000 |
| RX3 | 1901 | 0.483190 | 0.318953 | 1.514925 | 0.000500 |
| RX3 | 1921 | 0.543052 | 0.393570 | 1.379812 | 0.001499 |
| RX3 | 1951 | 0.736719 | 0.609479 | 1.208768 | 0.021489 |
| JJAS RX1 | 1901 | 0.535822 | 0.318953 | 1.679939 | 0.000500 |
| JJAS RX1 | 1921 | 0.610962 | 0.393570 | 1.552359 | 0.000500 |
| JJAS RX1 | 1951 | 0.807712 | 0.609479 | 1.325250 | 0.000500 |

The map below was prepared by the project author to show annual rainfall record values over 1991–2024. It provides spatial context alongside the record-frequency results; the map's color scale represents annual rainfall values and should not be interpreted as a map of permutation significance. The supplied image does not state the units or aggregation statistic represented by the legend, so those should be added to the final map notes if available.

![Author-prepared map titled Annual Rainfall Record (1991–2024); legend values are shown in the supplied map.](Annual_Rainfall_Record_1991_2024_User_Map.png)

The corresponding national null means are close to the expected counts, ranging around 0.318 for the 1901 baseline, 0.394 for 1921, and 0.608–0.609 for 1951. Observed ratios for all nine comparisons exceed the null 95th percentile in the archived output. RX3 under the 1951 baseline has the weakest permutation evidence (42 of 2,000 null statistics at least as large as observed; (p=0.021489)); the other tests have zero, one, or two exceedances. As p-values are Monte Carlo estimates, their resolution and variability are bounded by the number of permutations.

![Area-weighted annual RX1 record trend and recent-period context.](../06_Figures_Maps/Stage_B_Annual_Weighted_Record_Trends/RX1_Annual_Weighted_Record_Trend.png)

![Area-weighted annual RX3 record trend and recent-period context.](../06_Figures_Maps/Stage_B_Annual_Weighted_Record_Trends/RX3_Annual_Weighted_Record_Trend.png)

![Area-weighted annual JJAS RX1 record trend and recent-period context.](../06_Figures_Maps/Stage_B_Annual_Weighted_Record_Trends/JJAS_RX1_Annual_Weighted_Record_Trend.png)

### 5.2 Decadal distribution of record shares

The archived S7 decadal maps show the spatial distribution of recent record shares for RX1, RX3, and JJAS RX1 under each of the three baseline starts, for nine index–baseline map combinations. They provide descriptive geographic context to the national ratios. Because a record is defined relative to each cell's previous history, record-share patterns are not directly comparable to maps of absolute rainfall amount. The maps should be read with their baseline label, index label, and decadal denominator; they are not tests of significance unless paired with a stated inferential procedure.

The three annual weighted-trend plots and the nine decadal record-share maps together show the temporal and spatial summaries retained for the Stage B S7–S8 work. Full-resolution figures are included in the figure appendix. The main numerical inference remains the nine whole-map permutation tests summarized above.

### 5.3 National FDR output

The supplementary Step 10C table pools all nine national p-values and applies Benjamini–Hochberg at 0.05. In that provisional family, adjusted p-values range from 0.00075 to 0.021489, and all nine comparisons are marked significant. This adjustment does not alter the ratios or raw p-values. Because the handbook procedure did not define the pooled nine-test family, the report does not use this correction as a confirmatory headline result. Before manuscript submission, the intended family should be agreed and stated consistently in the methods, tables, and figures.

## 6. Supporting national analyses

### 6.1 Foster–Stuart upper-minus-lower statistic

The Foster–Stuart analysis compares the full-period weighted upper-record count (U) with the lower-record count (L), using (d=U-L), with complete annual maps shuffled together. For the 1901 baseline, (d=0.687985), with (p=0.020490); the result passes the reported two-test BH correction at 0.05 (adjusted p=0.04098). For the 1951 baseline, (d=0.499497), with raw (p=0.052974), and the adjusted p remains 0.052974, so it does not pass 0.05. These results provide evidence of a positive upper-minus-lower imbalance for the longer baseline, but the shorter-baseline test is inconclusive at the conventional 0.05 threshold. The test's full-period estimand differs from the recent-window ratio estimand.

### 6.2 Size of recent RX1 record margins

The record-margin analysis standardizes each recent upper-record exceedance by the cell's sample standard deviation over its baseline, then computes the area-weighted mean across recent record events. The mean standardized margin is 1.143481 for the 1901 baseline ((p=0.147426)) and 1.019257 for the 1951 baseline ((p=0.771114)). Neither is significant in its reported upper-tail permutation test. Thus the archive supports an increased frequency of records relative to the stationary reference, but does not show that the new records were unusually large standardized jumps over the previous maxima.

The margin result should not be translated into a claim that rainfall extremes did not intensify: it tests a different quantity with a particular standardization and event conditioning. It does, however, limit stronger phrasing that the record events themselves became more exceptional in magnitude.

### 6.3 Recent RX1 lower records

The lower-record analysis uses the same 1991–2024 recent window and area weighting. For the 1901 baseline, the observed-to-expected lower-record ratio is 1.553397 ((p=0.000500)); for 1951 it is 1.218094 ((p=0.017491)). Both pass the two-test BH adjustment reported in the lower-record FDR output (adjusted p-values 0.001 and 0.017491). This result reinforces the need to avoid describing the observational signal as an increase limited to upper-tail events.

The upper and lower record tests are separate tests against their respective null expectations. The project has not performed a direct inferential contrast between the upper-record and lower-record excesses in the recent period. Foster–Stuart (d) offers a related balance statistic for the full period, but is not a direct recent-period ratio difference.

### 6.4 Actual count-function validation

The Step 9C actual-data validation reports unweighted event totals and cell counts for each baseline and index. For RX1, total recent events are 2,348 (1,797 cells; mean 0.518551) under 1901, 2,653 (1,985 cells; mean 0.585910) under 1921, and 3,548 (2,412 cells; mean 0.783569) under 1951; the maximum event count in any single cell is six, six, and seven, respectively. For RX3, the corresponding totals are 2,188, 2,456, and 3,320, involving 1,699, 1,879, and 2,332 cells; the means are 0.483216, 0.542403, and 0.733216, with a maximum of six per cell. For JJAS RX1, totals are 2,438, 2,774, and 3,656, involving 1,820, 2,015, and 2,461 cells; mean counts are 0.538428, 0.612633, and 0.807420, with a maximum of six per cell. These are raw, unweighted validation summaries and therefore differ slightly from the area-weighted estimands in the primary table.

## 7. Stage C: regional and spatial robustness

### 7.1 Regional RX1 results

The four-region analysis evaluates RX1 for the 1901 and 1951 baselines. Each baseline is corrected separately across four regions using Benjamini–Hochberg at alpha 0.10. For the 1901 baseline, all four adjusted p-values are below 0.10. For 1951, Central India and Southern Peninsula pass, while Northeast and Northwest do not. The ratios range from 0.928 in Northeast under 1951 to 1.733 in Central India under 1901.

| Baseline | Region | Ratio | Raw p | Adjusted p | Pass at 0.10 |
|---:|---|---:|---:|---:|:---:|
| 1901 | CI | 1.733136 | 0.000500 | 0.001000 | Yes |
| 1901 | NE | 1.298518 | 0.076462 | 0.076462 | Yes |
| 1901 | NW | 1.601192 | 0.006497 | 0.008662 | Yes |
| 1901 | SP | 1.694569 | 0.000500 | 0.001000 | Yes |
| 1951 | CI | 1.442280 | 0.001000 | 0.002999 | Yes |
| 1951 | NE | 0.928460 | 0.674163 | 0.674163 | No |
| 1951 | NW | 1.187341 | 0.101449 | 0.135266 | No |
| 1951 | SP | 1.453426 | 0.001499 | 0.002999 | Yes |

The regional pattern is not uniform, and inferential support depends on baseline choice. The 1901 NE result is near the alpha 0.10 cutoff after correction; the 1951 NW ratio is above one but does not pass correction. These are region-level tests, not formal tests that the region-specific effects differ from one another.

### 7.2 One-degree spatial block procedure

The handbook-aligned S13 procedure partitions the grid into one-degree blocks. Blocks with at least eight valid cells are tested, with 286 eligible blocks per baseline. The validation output reports 341 spatial blocks in the grid partition, 55 blocks excluded for having fewer than eight cells, 4,343 cells in eligible blocks, and 185 cells in excluded blocks. Each eligible block contains 8–16 cells (mean 15.185). All 4,528 final-mask cells are assigned to a block, and the block masks match the final India mask. Regional cell counts represented among eligible blocks are CI 1,483; NE 649; NW 1,403; and SP 808.

For each eligible block, observed recent records are compared to the block-specific stationary expectation. The primary handbook run uses 2,000 whole-map permutations, seed 5, and BH separately for each baseline at alpha 0.10. At the 1901 baseline, 177 of 286 block ratios exceed one (61.9%), mean block ratio 1.614316, and three blocks pass FDR: 25_90, 34_78, and 35_79. At 1951, 174 of 286 ratios exceed one (60.8%), the mean ratio is 1.277533, and no block passes FDR. The ratio-above-one count is descriptive and does not indicate block-level significance.

![One-degree RX1 spatial block result for the 1901 baseline using the handbook seed.](../03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_Map_1901.png)

![One-degree RX1 spatial block result for the 1951 baseline using the handbook seed.](../03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_Map_1951.png)

### 7.3 Spatial-block Monte Carlo sensitivity

A later S13 run used seed 20261119, retaining 2,000 permutations and the same alpha 0.10. Two 1901-baseline blocks (25_90 and 34_78) remained significant; block 35_79 did not. Its q-value changed from 0.07146 with seed 5 to 0.10720 with the alternate seed. No 1951 block passed in either run. At alpha 0.05, the alternate run found no FDR-significant blocks for either baseline. The selected primary result remains the seed-5 procedure because it matches the handbook; the alternate is evidence that block 35_79 is sensitive to Monte Carlo draws near the threshold. The two persistently significant blocks are more stable across these runs, but still depend on the specified procedure and testing family.

The two sets of spatial maps are retained separately. Maps or tables should identify the seed and correction threshold; combining the seed-5 and alternate-seed maps would create a result that was not produced by either analysis.

### 7.4 Temporal block permutation and burn-in checks

The S14 temporal sensitivity analysis shuffles 42 contiguous three-year blocks for RX1 under the 1901 baseline, with 2,000 permutations and seed 3. The observed ratio is 1.619308; the null mean is 1.005927, standard deviation 0.140755, and 95% null interval 0.755214–1.297132. No null draw equals or exceeds the observed ratio; the plus-one p-value is 0.00049975. This indicates that the observed ratio is unusual under this particular three-year block permutation design. It is a sensitivity analysis, not a comprehensive model of every possible temporal dependence structure.

Burn-in sensitivity calculations exclude the first 10, 20, or 30 years and then reassess the RX1 ratio through 2024. Ratios are 1.281135 for 1911–2024, 1.346819 for 1921–2024, and 1.389540 for 1931–2024. All are above one. These values show that the descriptive ratio persists across these start dates; the burn-in table is not itself a permutation significance test.

### 7.5 Roughness-stability checks

S14b compares roughness in 1951–1980 with 1991–2024 and tests all cells, cells with absolute relative roughness change at most 20%, and cells with change at most 10%. The recent record period is 1991–2024; the whole-map permutation uses 1,000 draws and seed 1. Across all three groups, the reported upper-record ratios exceed one for all three indices. For RX1, ratios are 1.288423 (4,528 cells), 1.313557 (2,577 cells), and 1.365050 (1,385 cells), each with p=0.000999. RX3 upper ratios are 1.208768, 1.221358, and 1.287480, with p=0.023976, 0.030969, and 0.011988. JJAS RX1 upper ratios are 1.325250, 1.357271, and 1.391744, each with p=0.000999.

Lower-record evidence differs by index and group. RX1 lower ratios are 1.218094 (p=0.004995), 1.145234 (p=0.057942), and 1.140994 (p=0.070929). RX3 lower ratios range from 1.347484 to 1.375953, all with p at or below 0.003996. JJAS RX1 lower ratios range from 1.056738 to 1.089284 and are not significant in the reported tests (p=0.161838–0.267732). The report compares each group to its own permutation null; it does not test whether effects differ between roughness groups. Further, the missing-cell discrepancy in Section 3.4 must be reconciled before interpreting S14b as a direct robustness-to-measurement-change analysis.

## 8. Integrated interpretation and limitations

### 8.1 What the completed analyses support

Across three rainfall indices and three baseline choices, the 1991–2024 area-weighted count of strict upper records is larger than the stationary 1/n expectation. Whole-map permutation tests show that this excess is unusual under the recorded map-shuffling null for all nine comparisons. Regional and sensitivity outputs retain positive ratios in several alternative subsets and temporal designs. The results are strongest as evidence of an excess frequency of records in the selected gridded observational series, under the reported methods.

### 8.2 What the results do not establish

The analyses do not establish that the magnitude of new records increased: the standardized margin tests are not significant. They do not establish that only upper records changed: recent lower RX1 records also exceed expectation under separate tests. They do not establish a uniform spatial increase: regional and one-degree results vary by region, baseline, and testing threshold. They do not attribute the observed pattern to anthropogenic climate change or any other cause. No completed model-based counterfactual or attribution analysis exists in the archive.

### 8.3 Statistical assumptions and dependence

The 1/n expectation is exact for independent draws from a continuous stationary distribution. Gridded rainfall can include ties, temporal persistence, nonstationarity, and spatially dependent estimation errors. Ties are treated as non-records, which is explicit in the record definition. The whole-map shuffle preserves within-year spatial patterns but randomizes temporal order; this assumes annual maps are exchangeable under the null. The three-year block shuffle relaxes the unit of permutation but retains its own assumptions and one selected block length. The local lag-1 diagnostics show heterogeneous temporal correlation. No single check proves all cells or indices are independent or exchangeable.

The plus-one correction prevents a zero Monte Carlo p-value. With 2,000 draws, p=0.00050 represents the resolution floor, not a precise estimate near zero. Block-level FDR adds Monte Carlo variation across 286 p-values; block 35_79 demonstrates this issue. Increasing draws could better characterize borderline adjusted values, but would be a new analysis.

### 8.4 Gridded-product limitations

The analysis uses gridded estimates rather than direct station records. Spatial roughness is a diagnostic proxy for differences between neighboring grid estimates and cannot be interpreted as a direct gauge-count time series. The archive does not document a cell-year gauge-contribution count for each analyzed value. Changes in interpolation, station density, observing practices, and data processing may affect gridded extremes. The current checks characterize some spatial consistency issues but do not quantify total observational uncertainty.

### 8.5 Multiple comparisons and interpretation thresholds

National pooled FDR is provisional because the testing family is not specified in the handbook. Regional and block procedures use their own explicit families and thresholds. Reported significance should always include the family, correction method, alpha, and permutation seed. The 0.10 threshold in the handbook's regional/block analyses is less stringent than 0.05 and should remain visible when results are described.

### 8.6 Baselines and temporal coverage

The baseline changes both which years can qualify as records and the expected count for 1991–2024. Ratios therefore differ across 1901, 1921, and 1951 without necessarily representing a change in a single common effect. The archive ends in 2024, and no later rainfall year is included. Any later extension would require rebuilding consistent annual indices, repeating QA/QC, and updating the record-position expectation.

## 9. Stage D: CMIP6 inspection and deferred model analysis

Stage D material includes inspection of a GFDL-ESM4 historical dataset, catalogue availability for historical-natural and pre-industrial control experiments, and comparisons of administrative boundary inputs. The inspected historical daily dataset spans 1850–2014, with 60,225 no-leap daily steps on a 180 by 288 grid and precipitation flux units of kg m−2 s−1. The historical-natural dataset inspected spans 1850–2020 (62,415 daily steps), while the piControl inspection covers years 1–500 (182,500 daily steps). Catalogue availability is not the same as a completed analysis result.

Boundary inspection compared a 40-feature state boundary, 742 district features, 4,723 subdistrict features, and a 36-feature Admin2 boundary. Some input geometries required repair for inspection (one state feature and eight district features); the union geometry was valid after repair. An exploratory coverage comparison found approximately 99.8434% overlap and 99.6885% intersection-over-union for the Admin2-to-state/district comparison, with roughly 5,120.8 km² outside one boundary representation and 5,082.1 km² inside the other. This was boundary QA only and is not a rainfall result.

The handbook-based GFDL-ESM4 model script was not completed. The original attempt reached the Pangeo catalogue/Zarr data but failed while constructing the India mask because the installed regionmask rasterization path was incompatible with affine. A compatibility version was prepared to select the Shapely backend, but its retry was stopped when the project chose to skip the optional Stage D extension. No completed model summary CSV exists. Accordingly, this report makes no CMIP6 record comparison, model–observation comparison, forcing attribution, or causal claim.

## 10. Reproducibility, archive, and recommended handoff

### 10.1 Retained project structure

The archive is organized into raw and annual data, Stage A preparation, Stage B national analysis, Stage C regional/spatial robustness, Stage D inspection, final reporting, figures, project code, and documentation logs. The review inventory recorded approximately 645 files and 3.26 GB for `imd_data` at the time it was compiled; the analysis branch held approximately 362 files and 0.17 GB, while the data branch held approximately 283 files and 3.09 GB. File counts are an archive snapshot and may change as deliverables are added.

The analysis branch contains retained NetCDF, GeoTIFF, CSV, text, PNG, Python, NPZ, and notebook files. The output inventory records 141 GeoTIFFs, 133 NetCDF files, 110 CSV tables, 45 text reports/logs, 21 PNGs across the project tree, 20 Python files, 18 NPZ permutation/null outputs, and seven Jupyter notebooks. The analysis subtree specifically contains 19 PNG figures. These counts document the archive rather than the number of independent analyses.

### 10.2 Notebook and code provenance

The seven original notebooks contain 224 cells total, including 223 code cells; 212 code cells have execution counts and 11 do not. The notebook review lists 37 flagged records in its error/path inspection. The reported stored error categories include AttributeError (6), DataSourceError (1), FileNotFoundError (3), ImportError (3), ModuleNotFoundError (2), NameError (2), SyntaxError (6), TypeError (6), and ValueError (5), plus three raw-path flags. These are archive review findings, not a claim that all final outputs failed: later outputs and scripts may have superseded exploratory notebook cells. The original notebooks and 17 reference Python scripts are retained for provenance. The project status does not identify a verified single end-to-end runner.

Two retained environment records report different SciPy versions (1.17.1 and 1.9.3). This discrepancy should be reconciled before an exact rerun. Reproducibility would also benefit from a pinned environment file, explicit working-directory configuration, a single ordered run guide, data-source and licensing notes, and an output manifest linking every report figure/table to the script and input version that produced it.

### 10.3 Priority handoff actions

1. Confirm the intended inferential family for the nine national tests and update the manuscript's FDR description accordingly.
2. Keep the seed-5 S13 block analysis as the protocol-conformant primary output; identify seed 20261119 as the sensitivity run and describe block 35_79 as borderline.
3. Reconcile the Stage A roughness 52-cell missingness with the S14b claim of 4,528 complete cells, including the exact roughness surface and mask used.
4. Preserve the non-attribution interpretation and explain the different estimands for upper-record counts, lower records, margins, Foster–Stuart balance, and block maps.
5. Review the observational manuscript and report with the supervisor, then format them to the required institutional template.
6. If Stage D is later resumed, run it as a distinct optional extension and do not merge its model results with the observational findings until data conversion, spatial masking, and validation are documented.

## Appendix A. National result and supporting test tables

### A1. Permutation details

The primary national test used 2,000 whole-map permutations and seed 20261118 for each of nine comparisons. Null standard deviations range from 0.035021 to 0.057594 in the area-weighted record-count scale. The largest reported 99th percentile is 0.757568 for RX3 under the 1951 baseline; its observed weighted count is 0.736719, with 42 exceedances and p=0.021489. All remaining observed counts exceed their corresponding 99th-percentile values in the retained report. The strongest resolution-floor results have no exceedances and p=0.000500.

### A2. National auxiliary findings

| Test | Baseline | Estimate | p-value | Interpretation in this report |
|---|---:|---:|---:|---|
| Foster–Stuart (U-L) | 1901 | 0.687985 | 0.020490; BH 0.040980 | Positive full-period imbalance; passes reported 0.05 correction |
| Foster–Stuart (U-L) | 1951 | 0.499497 | 0.052974 | Does not pass 0.05 after reported adjustment |
| Mean standardized upper-record margin | 1901 | 1.143481 | 0.147426 | Not significant |
| Mean standardized upper-record margin | 1951 | 1.019257 | 0.771114 | Not significant |
| Lower-record ratio | 1901 | 1.553397 | 0.000500; BH 0.001000 | Above stationary expectation |
| Lower-record ratio | 1951 | 1.218094 | 0.017491; BH 0.017491 | Above stationary expectation |

### A3. Roughness-stability estimates

| Index | Group | Cells | Upper ratio | Upper p | Lower ratio | Lower p |
|---|---|---:|---:|---:|---:|---:|
| RX1 | All | 4,528 | 1.288423 | 0.000999 | 1.218094 | 0.004995 |
| RX1 | Stable ≤20% | 2,577 | 1.313557 | 0.000999 | 1.145234 | 0.057942 |
| RX1 | Stable ≤10% | 1,385 | 1.365050 | 0.000999 | 1.140994 | 0.070929 |
| RX3 | All | 4,528 | 1.208768 | 0.023976 | 1.375953 | 0.000999 |
| RX3 | Stable ≤20% | 2,577 | 1.221358 | 0.030969 | 1.347484 | 0.002997 |
| RX3 | Stable ≤10% | 1,385 | 1.287480 | 0.011988 | 1.355048 | 0.003996 |
| JJAS RX1 | All | 4,528 | 1.325250 | 0.000999 | 1.089284 | 0.161838 |
| JJAS RX1 | Stable ≤20% | 2,577 | 1.357271 | 0.000999 | 1.069178 | 0.223776 |
| JJAS RX1 | Stable ≤10% | 1,385 | 1.391744 | 0.000999 | 1.056738 | 0.267732 |

These are independent group-versus-null tests using the stated output, not pairwise comparisons across roughness groups. Values come from 1,000 permutations; 0.000999 is the minimum plus-one p-value at that resolution.

## Appendix B. Figure catalogue

The following figures are retained in the analysis archive and accompany the quantitative sections above. The 19 analysis PNGs are catalogued below; the author-prepared 1991–2024 annual rainfall map appears in Section 5.1.

### B1. Stage A diagnostics

![Figure B1. RX1 spatial roughness trend.](../01_Stage_A_Data_Preparation/05_Spatial_Roughness/India_RX1_Spatial_Roughness_Trend.png)

![Figure B2. RX1 lag-one autocorrelation distribution.](../01_Stage_A_Data_Preparation/06_Autocorrelation/India_RX1_Lag1_Autocorrelation_Distribution.png)

### B2. Annual weighted record trends

![Figure B3. Annual weighted RX1 record trend.](../06_Figures_Maps/Stage_B_Annual_Weighted_Record_Trends/RX1_Annual_Weighted_Record_Trend.png)

![Figure B4. Annual weighted RX3 record trend.](../06_Figures_Maps/Stage_B_Annual_Weighted_Record_Trends/RX3_Annual_Weighted_Record_Trend.png)

![Figure B5. Annual weighted JJAS RX1 record trend.](../06_Figures_Maps/Stage_B_Annual_Weighted_Record_Trends/JJAS_RX1_Annual_Weighted_Record_Trend.png)

### B3. Decadal record-share maps

![Figure B6. RX1 record share by decade, 1901 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_rx1_1901.png)

![Figure B7. RX1 record share by decade, 1921 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_rx1_1921.png)

![Figure B8. RX1 record share by decade, 1951 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_rx1_1951.png)

![Figure B9. RX3 record share by decade, 1901 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_rx3_1901.png)

![Figure B10. RX3 record share by decade, 1921 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_rx3_1921.png)

![Figure B11. RX3 record share by decade, 1951 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_rx3_1951.png)

![Figure B12. JJAS RX1 record share by decade, 1901 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_jjas_rx1_1901.png)

![Figure B13. JJAS RX1 record share by decade, 1921 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_jjas_rx1_1921.png)

![Figure B14. JJAS RX1 record share by decade, 1951 baseline.](../06_Figures_Maps/Stage_B_S7_Decadal_Record_Share/S7_records_by_decade_jjas_rx1_1951.png)

### B4. Spatial and optional-stage inspection maps

![Figure B15. Handbook-seed one-degree RX1 block map, 1901 baseline.](../03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_Map_1901.png)

![Figure B16. Handbook-seed one-degree RX1 block map, 1951 baseline.](../03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_Map_1951.png)

![Figure B17. S13 spatial map, 1901 baseline (see seed/method metadata in the linked S13 report).](../03_Stage_C_Regional_Spatial_Robustness/03_Spatial_Record_Ratio_Analysis/S13_Spatial_FDR_Maps/S13_Map_RX1_Baseline_1901.png)

![Figure B18. S13 spatial map, 1951 baseline (see seed/method metadata in the linked S13 report).](../03_Stage_C_Regional_Spatial_Robustness/03_Spatial_Record_Ratio_Analysis/S13_Spatial_FDR_Maps/S13_Map_RX1_Baseline_1951.png)

![Figure B19. Exploratory CMIP6 boundary difference map; boundary inspection only, not model rainfall results.](../04_Stage_D_CMIP6/01_Data_Inspection/Step_25_8D_Boundary_Difference_Map.png)

## Appendix C. Analysis output and code inventory

| Project area | Retained material and key evidence |
|---|---|
| Stage A raw inventory and QA/QC | `01_Stage_A_Data_Preparation/01_Raw_Data_Inventory/`; `02_QA_QC/`; annual completeness, common missingness, grid dimensions, and all-variable final QA reports |
| Stage A mask and regions | `04_Valid_Grid_Mask/`; `07_Final_Data_Verification/`; `08_Regional_Classification/`; mask report and verified four-region NetCDF |
| Stage A diagnostics | `05_Spatial_Roughness/`; `06_Autocorrelation/`; `09_Roughness_Validation/`; annual and decadal summaries, raster outputs, neighbor diagnostics, and validation comparisons |
| Stage B national analysis | `02_Stage_B_National_Statistical_Analysis/`; input validation, synthetic checks, actual record counts, observed/expected ratios, whole-map permutations, FDR, Foster–Stuart, margins, and lower records |
| Stage C regional analysis | `03_Stage_C_Regional_Spatial_Robustness/01_Regional_RX1_Analysis/` and `02_Regional_RX1_FDR/`; four-region RX1 results and corrections |
| Stage C spatial block analysis | `03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/` and `03_Spatial_Record_Ratio_Analysis/`; primary Step 15A and alternate S13 tables, nulls, maps, and QA |
| Stage C temporal and roughness sensitivities | `03_Stage_C_Spatial_Robustness/03_Sensitivity_Analysis/`; S14 temporal-block/burn-in report and S14b roughness stability outputs |
| Stage D inspection | `04_Stage_D_CMIP6/01_Data_Inspection/`; historical dataset and experiment inspection, boundary repair/comparison/coverage reports, difference map |
| Stage D run status | `04_Stage_D_CMIP6/02_Model_Results/`; failed first-run diagnostic, compatibility script, and status note; no completed model summary CSV |
| Figures and maps | `06_Figures_Maps/`; weighted trend plots, nine decadal record-share maps, 124 annual and 13 decadal roughness rasters, summary rasters; additional QA maps reside with their relevant stages |
| Code and notebooks | `07_Project_Code/`; seven notebook backups, notebook inventory/error review, and 17 archived reference Python scripts |
| Logs and environment | `08_Documentation_Logs/`; output inventory, environment summary, setup log, and package verification |
| Final documents | `05_Final_Results/`; this consolidated report, results/status summary, methods-resolution note, and observational manuscript draft |

Key report names include `Step_2_Annual_Data_QA_QC_Report.txt`, `Step_4_Diagnostic_Report.txt`, `Step_5C_India_Mask_Report.txt`, `Step_5_All_Variables_QA_QC_Report.txt`, `Step_7B_Final_Regional_Classification_Report.txt`, `Step_8A_Roughness_Missing_Cell_Report.txt`, `Step_8D_Original_Method_Verification_Report.txt`, `Step_9B_Record_Function_Validation_Report.txt`, `Step_10A_Observed_Expected_Record_Report.txt`, `Step_10B_Permutation_Test_Report.txt`, `Step_10C_FDR_Correction_Report.txt`, `Step_11A_Foster_Stuart_Report.txt`, `Step_12A_Record_Margin_RX1_Report.txt`, `Step_13A_RX1_Lower_Record_Report.txt`, `Step_14B_Regional_RX1_FDR_Report.txt`, `Step_15A_RX1_1Degree_FDR_Report.txt`, `S14_Methodology_and_Results_Report.txt`, and `S14b_Methodology_and_Results_Report.txt`.

## Appendix D. Glossary and reporting notes

| Term | Meaning in this project |
|---|---|
| RX1 | Annual maximum one-day rainfall at a grid cell |
| RX3 | Annual maximum consecutive three-day rainfall at a grid cell |
| JJAS RX1 | Maximum one-day rainfall within June–September |
| Upper record | Value strictly greater than every previous value since the baseline start |
| Lower record | Value strictly below every previous value since the baseline start |
| Record ratio | Observed weighted record count divided by the stationary expected weighted count |
| Whole-map permutation | Randomization that reorders complete annual spatial maps together across time |
| FDR | False discovery rate adjustment; the tested family and alpha are specified alongside each result |
| Spatial roughness | Relative difference diagnostic between neighboring gridded rainfall values; proxy only |
| Baseline | First year used to define prior history and record positions |
| Recent window | 1991–2024, the final 34 years of the observational series |

For final academic submission, state the record tie rule, mask definition, cosine-latitude weighting, permutation count and seed, p-value correction, spatial/temporal test design, and exact FDR family for every family of tests. Keep the distinction between statistical evidence and physical attribution explicit.

## References

1. India Meteorological Department, Climate Research and Services, Pune. Daily Gridded Rainfall: 0.25° NetCDF data. https://www.imdpune.gov.in/cmpg/Griddata/Rainfall_25_NetCDF.html
2. Pai, D. S., Rajeevan, M., Sreejith, O. P., Mukhopadhyay, B., & Satbha, N. S. (2014). Development of a new high spatial resolution daily gridded rainfall data set over India. *Mausam, 65*(1), 1–18. https://doi.org/10.54302/mausam.v65i1.851
3. Arnold, B. C., Balakrishnan, N., & Nagaraja, H. N. (1998). *Records*. Wiley.
4. Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300.
5. Foster, F. G., & Stuart, A. (1954). Distribution-free tests in time-series based on the breaking of records. *Journal of the Royal Statistical Society: Series B, 16*(1), 1–13.
6. Lehmann, J., Coumou, D., & Frieler, K. (2015). Increased record-breaking precipitation events under global warming. *Climatic Change, 132*, 501–515.
