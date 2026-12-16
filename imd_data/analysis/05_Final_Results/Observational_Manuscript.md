# Recent rainfall records over India

## An observational test against stationary expectations from 1901 to 2024

### Abstract

Whether recent Indian rainfall extremes set records more frequently than expected under a stationary climate can be evaluated without fitting a parametric tail distribution. We analyzed annual maximum one-day rainfall (RX1), annual maximum three-day rainfall (RX3), and June–September RX1 from the India Meteorological Department's 0.25-degree gridded daily rainfall product. For each of 4,528 valid grid cells, strict upper records during 1991–2024 were compared with the stationary expectation, the sum of 1/n over the corresponding observation positions. Whole-year spatial-map permutations retained contemporaneous spatial dependence. Area-weighted observed-to-expected ratios exceeded one for all three indices under baselines beginning in 1901, 1921, and 1951 (1.209–1.680); raw permutation p-values ranged from 0.00050 to 0.02149. An RX1 three-year block permutation and roughness-stability analyses also retained an excess. However, recent RX1 record margins were not significantly larger than their permutation expectation, and recent RX1 lower records also exceeded their stationary expectation. Regional RX1 results depended on the baseline. The handbook-specified one-degree block analysis identified three false-discovery-rate significant blocks for the 1901 baseline and none for 1951; an alternate permutation seed retained two, showing sensitivity near the cutoff. These observational findings indicate more frequent upper records, but do not show larger record-breaking margins, a change limited to the upper tail, or a causal effect of anthropogenic forcing.

**Keywords:** rainfall extremes; record statistics; India; gridded precipitation; spatial dependence; permutation test

## 1. Introduction

Record counts provide a distribution-free test of change in extremes. If annual values are independent draws from an unchanged continuous distribution, the probability that observation n is a new upper record is 1/n, regardless of the distribution's shape. The expected record count over a period is the corresponding harmonic sum [4]. Studies have used record statistics to evaluate changing climate extremes, including precipitation records [5].

Indian rainfall-extreme studies have commonly examined trends in indices such as annual maximum daily rainfall [3, 10]. A complementary question is whether recent annual extremes break previous records more often than expected from a stationary sequence. This question can be tested for annual maximum one-day rainfall (RX1), three-day rainfall (RX3), and monsoon-season RX1. The India Meteorological Department (IMD) daily rainfall grid provides a long record at 0.25-degree resolution [1, 2].

Two features of these data affect inference. First, neighbouring grid cells experience common storms and cannot be treated as independent replicates. Second, changes in the rain-gauge network and interpolation can alter the apparent spatial detail of gridded rainfall. The analyses therefore shuffle complete annual maps to retain spatial dependence, and include baseline, roughness-stability, and temporal-block sensitivity analyses. We address four observational questions: whether recent upper records exceed the stationary expectation nationally; where RX1 excess is concentrated; whether new RX1 records have larger margins; and whether the pattern persists under alternative baselines and sampling-stability restrictions.

## 2. Data and methods

### 2.1 Rainfall data and analysis domain

The analysis uses the IMD 0.25-degree daily gridded rainfall product and covers 1901–2024. The product page describes the 135 by 129 grid, 0.25-degree spacing, millimetre units, and 1901–2024 coverage [1]. At the time of writing, the page's year selector also lists a 2025 file; the present analysis uses the local 1901–2024 files only. The final India mask contains 4,528 valid grid cells. Data-preparation outputs include annual-index quality checks, spatial and temporal diagnostics, a valid-cell mask, and regional labels.

For each grid cell and year, RX1 is the largest one-day rainfall total; RX3 is the largest total over any three consecutive days; and JJAS RX1 is the largest one-day total during June–September. National summaries use normalized cosine-latitude weights to approximate cell area. The final quality-control reports show complete 1951–2024 series for all three indices across the 4,528 cells used in the roughness-stability analysis.

### 2.2 Record definition and stationary expectation

An upper record is a value strictly greater than every earlier value at the same cell. A tie with the previous maximum is not counted as a new record. The first value in each baseline sequence is a record by definition. For a stationary independent and identically distributed continuous sequence, observation n has record probability 1/n [4]. Thus, for a recent window, the expected number of records per cell is the sum of 1/n over the observation positions occupied by the window.

The national record ratio is the area-weighted observed count divided by the corresponding weighted stationary expectation. A ratio greater than one indicates more recent records than expected under the 1/n rule. We evaluated three baseline starts (1901, 1921, and 1951), with the recent window fixed at 1991–2024. The baseline choice changes the expected recent count, so the ratios are interpreted separately by baseline.

### 2.3 National permutation tests

To test whether an observed ratio could arise under a stationary ordering, we permuted complete annual spatial maps. This preserves the spatial pattern among cells for each year while changing the temporal order. We used 2,000 permutations for each combination of index and baseline, with the project's recorded random seed 20261118. The one-sided upper-tail p-value was calculated with the plus-one correction, (1 + exceedances)/(1 + permutations); with 2,000 permutations, the minimum reportable value is approximately 0.00050.

The handbook specifies the nine national runs and a permutation p-value for each but does not define a pooled FDR family across indices and baselines. We therefore treat the nine raw permutation tests as the protocol-aligned national results. A Benjamini–Hochberg adjustment across all nine is available in the project outputs and is reported separately as exploratory, rather than as a pre-specified confirmatory correction.

### 2.4 Regional and spatial-block analyses

Regional RX1 ratios were calculated for Central India (CI), Northeast (NE), Northwest (NW), and Southern Peninsula (SP). Each baseline used 2,000 whole-map permutations. Benjamini–Hochberg correction was applied within the four-region family separately for each baseline at alpha 0.10, consistent with the handbook's regional analysis.

For spatial mapping, cells were grouped into approximately one-degree blocks. Blocks with at least eight valid cells were tested using 2,000 whole-map permutations. The handbook's S13 specification uses seed 5 and applies Benjamini–Hochberg correction separately by baseline at alpha 0.10. This produced 286 eligible blocks. A later rerun using seed 20261119 provides an alternate-seed sensitivity check. The latter is not combined with the seed-5 results.

### 2.5 Record margins, lower records, and sensitivity analyses

For RX1, the record margin is the amount by which a new upper record exceeds the previous maximum, divided by the standard deviation of the baseline series at that cell. National margin statistics were tested with 2,000 whole-map permutations (seed 2). Lower records, defined as values strictly below all earlier values, were analyzed with 2,000 whole-map permutations (seed 3); the reported upper-tail tests assess whether recent lower-record counts exceed the stationary permutation expectation. The Foster–Stuart statistic (upper minus lower record counts) was also evaluated using 2,000 whole-map permutations (seed 1) [8].

Robustness analyses include three-year temporal-block permutations and removal of the first 10, 20, or 30 years of the sequence. A roughness-stability analysis repeated upper- and lower-record tests for cells whose spatial roughness changed by no more than 20% or 10% between the early and recent comparison periods. Roughness is used as a proxy for changes in spatial sampling; it is not a direct measurement of the number of gauges contributing to each cell.

## 3. Results

### 3.1 National upper-record frequency

All nine national observed-to-expected ratios exceeded one (Table 1). Under the 1901 baseline, ratios were 1.619 for RX1, 1.515 for RX3, and 1.680 for JJAS RX1. Ratios were lower but remained above one under the 1951 baseline: 1.288, 1.209, and 1.325, respectively. Raw permutation p-values ranged from 0.00050 to 0.02149.

**Table 1. National record ratios in 1991–2024 by index and baseline.**

| Index | Baseline start | Observed-to-expected ratio | Permutation p |
|---|---:|---:|---:|
| RX1 | 1901 | 1.619 | 0.00050 |
| RX1 | 1921 | 1.486 | 0.00050 |
| RX1 | 1951 | 1.288 | 0.00100 |
| RX3 | 1901 | 1.515 | 0.00050 |
| RX3 | 1921 | 1.380 | 0.00150 |
| RX3 | 1951 | 1.209 | 0.02149 |
| JJAS RX1 | 1901 | 1.680 | 0.00050 |
| JJAS RX1 | 1921 | 1.552 | 0.00050 |
| JJAS RX1 | 1951 | 1.325 | 0.00050 |

An exploratory Benjamini–Hochberg adjustment over the nine national comparisons yields adjusted p-values from 0.00075 to 0.02149; the testing family was not specified in the handbook. The primary national inference is therefore based on the reported raw permutation p-values, with the pooled adjustment retained as a sensitivity summary.

![Figure 1. Annual area-weighted RX1 record counts for 1991–2024 under three baseline starts.](../06_Figures_Maps/Stage_B_Annual_Weighted_Record_Trends/RX1_Annual_Weighted_Record_Trend.png)

### 3.2 Regional concentration

Regional results differed by baseline (Table 2). With a 1901 start, all four regions passed the reported within-baseline FDR correction at alpha 0.10. Ratios ranged from 1.30 in the Northeast to 1.73 in Central India. With a 1951 start, Central India and the Southern Peninsula passed FDR; the Northeast ratio was below one and the Northwest did not pass correction.

**Table 2. Regional RX1 ratios and within-baseline FDR results.**

| Baseline | Region | Ratio | Raw p | FDR-adjusted p | FDR significant at 0.10 |
|---:|---|---:|---:|---:|:---:|
| 1901 | Central India | 1.733 | 0.00050 | 0.00100 | Yes |
| 1901 | Northeast | 1.299 | 0.07646 | 0.07646 | Yes |
| 1901 | Northwest | 1.601 | 0.00650 | 0.00866 | Yes |
| 1901 | Southern Peninsula | 1.695 | 0.00050 | 0.00100 | Yes |
| 1951 | Central India | 1.442 | 0.00100 | 0.00300 | Yes |
| 1951 | Northeast | 0.928 | 0.67416 | 0.67416 | No |
| 1951 | Northwest | 1.187 | 0.10145 | 0.13527 | No |
| 1951 | Southern Peninsula | 1.453 | 0.00150 | 0.00300 | Yes |

### 3.3 Spatial-block results

The handbook-conformant seed-5 analysis found three FDR-significant blocks for the 1901 baseline and none for 1951. The 1901 blocks were 25_90, 34_78, and 35_79. In the alternate-seed rerun, blocks 25_90 and 34_78 remained significant, while 35_79 changed from adjusted q=0.071 under seed 5 to q=0.107 under seed 20261119. Thus, the third block is close to the alpha 0.10 threshold and its significance depends on the permutation draw.

![Figure 2. RX1 record ratios on one-degree blocks for the 1901 baseline and 1991–2024 recent window. Black dots mark blocks significant under the handbook's seed-5 FDR procedure at alpha 0.10.](../03_Stage_C_Regional_Spatial_Robustness/03_Spatial_1Degree_FDR_Maps/Step_15A_RX1_1Degree_Map_1901.png)

### 3.4 Record margins and lower records

RX1 record margins were not significantly larger than their permutation expectations. The mean standardized margin was 1.143 under the 1901 baseline (p=0.147) and 1.019 under the 1951 baseline (p=0.771). These results do not support an increase in the size of record-breaking increments.

Recent RX1 lower records were also more frequent than expected. The lower-record ratios were 1.553 for the 1901 baseline (p=0.00050) and 1.218 for 1951 (p=0.01749); both passed the reported two-test Benjamini–Hochberg correction at 0.05. The Foster–Stuart upper-minus-lower statistic was positive for both baselines (0.688, p=0.0205 for 1901; 0.499, p=0.0530 for 1951). These separate tests do not constitute a direct test that the upper-tail change is larger than the lower-tail change.

### 3.5 Sensitivity analyses

The RX1 ratio under a 1901 baseline remained 1.619 under a three-year temporal-block permutation (2,000 permutations; p=0.00050). Ratios also remained above one after removing the first 10, 20, and 30 years, at 1.281, 1.347, and 1.390, respectively.

Under the 1951 baseline, upper-record ratios remained above one in all roughness-stability groups. For RX1, ratios were 1.288 across all 4,528 cells, 1.314 in the 2,577 cells with roughness change no greater than 20%, and 1.365 in the 1,385 cells with change no greater than 10% (each p=0.001 in 1,000 permutations). RX3 and JJAS RX1 also retained ratios above one in these groups. These separate group tests do not establish a statistically significant difference between roughness groups.

## 4. Discussion

The analyses show more frequent recent upper rainfall records than expected under a stationary ordering for RX1, RX3, and JJAS RX1. This result is present across all three baseline starts, although the ratios are smaller when the baseline begins in 1951. The national RX1 excess also remains under the reported three-year block permutation and roughness-stability restrictions.

Regional results indicate that the spatial pattern is not uniform. With a 1901 baseline, all four broad regions show significant excesses under the reported within-baseline correction. With a 1951 baseline, the evidence is concentrated in Central India and the Southern Peninsula. The Northeast ratio is below one and Northwest evidence does not pass the stated regional correction. These differences support reporting baseline-specific regional estimates rather than a single nationwide spatial claim.

More frequent records do not imply that each record is more extreme than the previous one. The RX1 margin analysis did not detect a significant increase in margin size. At the same time, lower RX1 records also exceeded their stationary expectation. This combination does not support a conclusion limited to the upper tail. The Foster–Stuart statistic is positive, but the 1951 result is not significant at 0.05, and the analyses do not directly test the difference between upper- and lower-record changes.

The spatial-block map identifies a small number of local clusters, but one block lies near the FDR threshold and is sensitive to the permutation seed. The seed-5 result follows the handbook's reproducible S13 code and is the primary map result; the later seed is reported as a Monte Carlo sensitivity analysis. Local block-level claims should remain cautious.

These are observational results. Record counts can reveal departures from stationarity but do not identify the cause of those departures. Changes in precipitation, spatial sampling, interpolation, or other data characteristics may contribute. Roughness provides an indirect sampling-stability check, not a gauge-density record. The analyses therefore support a statement about observed record frequency relative to stationary expectations, not attribution to anthropogenic forcing [6, 9].

## 5. Limitations

The 1/n expectation is exact for independent draws from a continuous stationary distribution [4]. Rainfall grids may contain ties and temporal dependence. The analysis counts ties as non-records and uses whole-map permutations; the temporal-block sensitivity checks one alternative to unrestricted year shuffling but does not cover every dependence structure. Permutation p-values are bounded by the 2,000 draws, with a minimum near 0.00050.

The gridded dataset is an interpolated product, and the number of gauges contributing to each grid cell is not provided with the analysis files. Roughness is a proxy and cannot eliminate all network-related uncertainty. The official IMD page currently describes the product as 1901–2024 while also listing a 2025 file in its year selector [1]. This study's local data and analysis stop at 2024; the 2025 file is not included. The pooled national FDR adjustment across nine tests is exploratory because its inferential family was not fixed in the handbook. Finally, the spatial-block significance of one block varies with the permutation seed.

## 6. Conclusion

Across 4,528 valid India grid cells, upper records of daily, three-day, and monsoon daily rainfall occurred more often in 1991–2024 than expected under the stationary 1/n rule for each tested baseline. Regional concentration varied with the baseline. RX1 record margins were not significantly larger, and lower RX1 records also exceeded their stationary expectation. The findings establish an observational excess of recent records in the analyzed data; they do not establish that records are larger, that only upper extremes changed, or why the pattern occurred.

## References

1. India Meteorological Department, Climate Research and Services, Pune. Daily Gridded Rainfall: 0.25° NetCDF data, product description and year files. Accessed 3 December 2026. https://www.imdpune.gov.in/cmpg/Griddata/Rainfall_25_NetCDF.html
2. Pai, D. S., Rajeevan, M., Sreejith, O. P., Mukhopadhyay, B., & Satbha, N. S. (2014). Development of a new high spatial resolution (0.25° × 0.25°) long-period (1901–2010) daily gridded rainfall data set over India and its comparison with existing data sets over the region. *Mausam, 65*(1), 1–18. https://doi.org/10.54302/mausam.v65i1.851
3. Pai, D. S., Sridhar, L., Badwaik, M. R., & Rajeevan, M. (2015). Analysis of the daily rainfall events over India using a new long period (1901–2010) high resolution (0.25° × 0.25°) gridded rainfall data set. *Climate Dynamics, 45*, 755–776. https://doi.org/10.1007/s00382-014-2307-1
4. Arnold, B. C., Balakrishnan, N., & Nagaraja, H. N. (1998). *Records*. Wiley Series in Probability and Statistics. https://doi.org/10.1002/9781118150412
5. Lehmann, J., Coumou, D., & Frieler, K. (2015). Increased record-breaking precipitation events under global warming. *Climatic Change, 132*(4), 501–515. https://doi.org/10.1007/s10584-015-1434-y
6. Wilks, D. S. (2016). “The stippling shows statistically significant grid points”: How research results are routinely overstated and overinterpreted, and what to do about it. *Bulletin of the American Meteorological Society, 97*(12), 2263–2273. https://doi.org/10.1175/BAMS-D-15-00267.1
7. Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
8. Foster, F. G., & Stuart, A. (1954). Distribution-free tests in time-series based on the breaking of records. *Journal of the Royal Statistical Society: Series B, 16*(1), 1–13. https://doi.org/10.1111/j.2517-6161.1954.tb00143.x
9. Fischer, E. M., Sippel, S., & Knutti, R. (2021). Increasing probability of record-shattering climate extremes. *Nature Climate Change, 11*, 689–695. https://doi.org/10.1038/s41558-021-01092-9
10. Goswami, B. N., Venugopal, V., Sengupta, D., Madhusoodanan, M. S., & Xavier, P. K. (2006). Increasing trend of extreme rain events over India in a warming environment. *Science, 314*(5804), 1442–1445. https://doi.org/10.1126/science.1132027
