# Recent record breaking rainfall over India

## Abstract

Whether recent Indian rainfall extremes set records more often than expected in a stationary climate can be tested without selecting a parametric rainfall distribution. We evaluated annual maximum one-day rainfall (RX1), annual maximum three-day rainfall (RX3), and June–September RX1 in the available 0.25-degree gridded analysis for 1901–2024. For each of 4,528 valid grid cells, we counted strict upper records during 1991–2024 and compared area-weighted counts with the stationary expectation, the sum of 1/n over the corresponding observation years. Whole-year spatial-map permutations preserved contemporaneous spatial dependence. Observed-to-expected ratios exceeded one for all three indices under baselines beginning in 1901, 1921, and 1951 (ratios 1.21–1.68), with raw permutation p-values of 0.00050–0.02149. A supplementary Benjamini–Hochberg correction across all nine national comparisons rejects all nine; the handbook does not define this pooled inferential family. RX1 excess remained under a three-year block permutation and roughness-stability sensitivity analyses. The handbook-seed spatial-block result identifies three significant blocks for the 1901 baseline and none for 1951; an alternate seed retains two, with the third near the FDR cutoff. The size of recent RX1 record margins was not significantly greater than the permutation expectation, and recent RX1 lower records also exceeded their expected count. The results indicate more frequent upper records but do not show that record breaks are larger, that only the upper tail changed, or that anthropogenic forcing caused the observed pattern. CMIP6 attribution analyses have not yet been completed.

**Keywords:** rainfall extremes; record statistics; India; gridded precipitation; permutation test; spatial dependence

## 1. Introduction

Record statistics provide a distribution-free way to ask whether extremes are occurring more often than expected under stationary conditions. If annual values are independent draws from a continuous, unchanged distribution, the probability that observation n is a new upper record is 1/n. The expected record count over a sequence is therefore the corresponding harmonic sum. This property has been used to study climate extremes and record-breaking precipitation [1–3].

India experiences substantial rainfall variability associated with the monsoon, and changes in daily precipitation extremes have been studied using indices such as annual maximum daily rainfall [4, 5]. A record-count approach asks a related but distinct question: do recent annual maxima break earlier records more often than a stationary sequence predicts? Because neighbouring gridded rainfall cells share weather systems, inference must account for spatial dependence. This analysis uses permutations of complete annual spatial maps, retaining the cross-cell pattern within each year while changing the temporal order.

The analysis addresses three questions: whether recent RX1, RX3, and monsoon RX1 records exceed stationary expectations nationally; how the RX1 signal varies among broad regions and spatial blocks; and whether changes in record margins and lower records suggest a broader change in the distribution of annual extremes. Attribution to external forcing is a separate question and is outside the completed observational results summarized here.

## 2. Data and methods

### 2.1 Rainfall indices and analysis grid

The supplied project outputs describe annual IMD gridded rainfall indices for 1901–2024 on a 0.25-degree grid. The final valid India mask contains 4,528 cells. RX1 is the annual maximum one-day rainfall; RX3 is the maximum three-consecutive-day total; and monsoon RX1 is the maximum one-day total restricted to June–September. National summaries use cosine-latitude area weights. The analysis counts ties as non-records and treats the first observation in a baseline sequence as an upper and lower record by definition.

### 2.2 Record ratios

For each cell and index, an upper record in year n is an annual value strictly greater than every earlier value in the baseline sequence. The recent period is 1991–2024. The expected recent count under stationarity is the sum of 1/n over the observation positions occupied by those years. The reported national ratio is the area-weighted observed record count divided by the area-weighted expectation. Ratios above one indicate more records than the stationary expectation.

Three baselines were evaluated: 1901, 1921, and 1951. This provides a sensitivity comparison because the stationary expectation changes with the baseline length. The supplied permutation analysis used 2,000 permutations, shuffling whole annual maps across all selected cells. The empirical upper-tail p-value used the plus-one correction, (1 + exceedances)/(1 + permutations). The handbook specifies the nine national runs and a raw permutation p-value for each; it does not prescribe a pooled FDR family across the comparisons. The project also contains a supplementary Benjamini–Hochberg correction across all nine at 0.05. We report it as supplementary pending confirmation of the inferential family.

### 2.3 Regional and robustness analyses

RX1 regional analyses evaluated Central India (CI), Northeast (NE), Northwest (NW), and Southern Peninsula (SP), with 2,000 whole-map permutations and regional Benjamini–Hochberg correction at 0.10 within each baseline. Spatial-block analyses aggregated cells to approximately 1-degree blocks and applied FDR correction. Additional supplied analyses evaluated three-year temporal blocks, alternative burn-in periods, record margins, lower records, and groups stratified by changes in spatial roughness. Roughness is used as a proxy for spatial sampling stability and is not a direct gauge-count measurement.

## 3. Results

### 3.1 National upper-record frequency

All nine national record ratios exceeded one. For the 1901 baseline, ratios were 1.619 for RX1, 1.515 for RX3, and 1.680 for monsoon RX1. With the 1951 baseline, ratios were smaller but still above one: 1.288, 1.209, and 1.325, respectively. Across the nine tests, raw permutation p-values ranged from 0.00050 to 0.02149. The supplementary pooled correction across these nine tests reports adjusted p-values from 0.00075 to 0.02149; the handbook does not prescribe this inferential family, so the raw p-values remain the primary reported tests until the family is approved.

| Index | Baseline | Record ratio | Permutation p | FDR-adjusted p |
|---|---:|---:|---:|---:|
| RX1 | 1901 | 1.619 | 0.00050 | 0.00075 |
| RX1 | 1921 | 1.486 | 0.00050 | 0.00075 |
| RX1 | 1951 | 1.288 | 0.00100 | 0.00129 |
| RX3 | 1901 | 1.515 | 0.00050 | 0.00075 |
| RX3 | 1921 | 1.380 | 0.00150 | 0.00169 |
| RX3 | 1951 | 1.209 | 0.02149 | 0.02149 |
| Monsoon RX1 | 1901 | 1.680 | 0.00050 | 0.00075 |
| Monsoon RX1 | 1921 | 1.552 | 0.00050 | 0.00075 |
| Monsoon RX1 | 1951 | 1.325 | 0.00050 | 0.00075 |

The smallest attainable p-value with 2,000 permutations and the plus-one correction is approximately 0.00050. A reported value at this floor means no permutation exceeded the observed statistic; it is not a zero probability.

### 3.2 Regional and spatial patterns

Under the 1901 baseline, regional RX1 ratios ranged from 1.30 in the Northeast to 1.73 in Central India. All four regions passed the reported within-baseline FDR procedure at 0.10. Under the 1951 baseline, ratios ranged from 0.93 in the Northeast to 1.45 in the Southern Peninsula; Central India and Southern Peninsula passed FDR, while Northeast and Northwest did not. The regional evidence therefore depends on the baseline and is not spatially uniform.

The handbook's S13 procedure specifies 1-degree blocks with at least 8 cells, 2,000 whole-map permutations using seed 5, and separate Benjamini–Hochberg families at alpha 0.10 for each baseline. The local Step 15A output follows these settings and reports three significant blocks (25_90, 34_78, and 35_79) for the 1901 baseline and none for 1951, among 286 tested blocks. A later rerun used seed 20261119 and found two of the same 1901 blocks; block 35_79 had adjusted q=0.107 instead of q=0.071 under seed 5. We use the seed-5 result as the protocol-conformant primary output and treat the later run as an alternate-seed sensitivity result. The third block is close to the FDR cutoff, so its local significance is sensitive to permutation draws.

### 3.3 Sensitivity analyses and record characteristics

The RX1 ratio under the 1901 baseline remained 1.619 in a three-year block permutation analysis (2,000 permutations; p = 0.00050). Burn-in analyses reported ratios above one for 10-, 20-, and 30-year burn-in periods. In roughness-stability subsets, upper-record ratios remained above one for RX1, RX3, and monsoon RX1, including the cells with absolute roughness changes no greater than 10% or 20%. These are separate group-specific permutation tests and do not establish a formal difference between groups.

Record margins did not show a significant increase. For RX1, the recent margin statistic had p = 0.147 under the 1901 baseline and p = 0.771 under the 1951 baseline. Conversely, recent RX1 lower-record ratios were 1.553 and 1.218 for the 1901 and 1951 baselines, with reported upper-tail p-values of 0.00050 and 0.01749 after the two-test FDR procedure. The pattern therefore cannot be described as an increase confined to upper records.

## 4. Discussion

The supplied observational analyses consistently show more frequent recent upper records than expected from the stationary 1/n rule across the three rainfall indices and baseline periods considered. The excess is strongest under the longest baseline, while the ratio decreases when the baseline begins later. The three-year permutation and roughness-stability results provide additional evidence that the national RX1 excess is not solely an artifact of the specified temporal ordering or roughness-change screen.

The record-frequency result does not imply that individual records are being broken by larger amounts. The margin analysis found no statistically significant increase for RX1. In addition, lower records also occurred more often than the stationary expectation for RX1. Further analysis is therefore needed to understand whether the changing record pattern reflects changes in location, variability, distribution shape, or data characteristics. Annual record counts alone do not distinguish these mechanisms.

Spatial results require careful interpretation. Regional inferences change with the baseline, and one block's significance changes with the permutation seed. Use the handbook-specified seed for the primary map and report alternate-seed sensitivity. Confirm the inferential family for the supplementary pooled national FDR correction before treating it as confirmatory.

Most importantly, an observational record excess is not an attribution analysis. The CMIP6 materials currently available in the project are dataset and boundary inspections; they do not include completed historical, natural-only, and control-run record comparisons. No conclusion about anthropogenic causation is drawn here.

## 5. Limitations and remaining work

This manuscript is an observational draft based on existing project reports. The pooled national FDR family is supplementary and awaits protocol approval; the spatial-block result has a documented alternate-seed sensitivity near the cutoff. The p-values are bounded by the number of permutations. Roughness is only a proxy for sampling stability. The outputs do not provide a completed forcing attribution analysis, and this draft is not a substitute for checking all analysis scripts and figures against a finalized protocol.

Before journal submission, the project should approve the pooled national inferential family, verify figure and table provenance, complete and document CMIP6 comparisons if the attribution question is retained, and conduct a full reproducibility review. Authorship, target journal, and final citation formatting should also be added by the project author.

## 6. Conclusion

For 1991–2024, the available analyses show excess upper records of daily, three-day, and monsoon daily rainfall over India relative to stationary expectations, across the tested baselines. The RX1 frequency excess survives the reported temporal-block and roughness-stability sensitivities. The existing results do not show a significant increase in RX1 record margins, indicate an increase in RX1 lower records as well, and do not establish the cause of the changes. These observational findings provide a basis for the next stage of the project, but final spatial inference and CMIP6 attribution remain to be completed.

## References

1. Arnold, B. C., Balakrishnan, N., & Nagaraja, H. N. (1998). *Records*. Wiley Series in Probability and Statistics. https://doi.org/10.1002/9781118150412
2. Lehmann, J., Coumou, D., & Frieler, K. (2015). Increased record-breaking precipitation events under global warming. *Climatic Change, 132*(4), 501–515. https://doi.org/10.1007/s10584-015-1434-y
3. Benestad, R. E., Lussana, C., & Dobler, A. (2024). Global record-breaking recurrence rates indicate more widespread and intense surface air temperature and precipitation extremes. *Science Advances, 10*(45), eado3712. https://doi.org/10.1126/sciadv.ado3712
4. Pai, D. S., Sridhar, L., Badwaik, M. R., & Rajeevan, M. (2015). Analysis of the daily rainfall events over India using a new long period (1901–2010) high resolution (0.25° × 0.25°) gridded rainfall data set. *Climate Dynamics, 45*, 755–776. https://doi.org/10.1007/s00382-014-2307-1
5. Goswami, B. N., Venugopal, V., Sengupta, D., Madhusoodanan, M. S., & Xavier, P. K. (2006). Increasing trend of extreme rain events over India in a warming environment. *Science, 314*(5804), 1442–1445. https://doi.org/10.1126/science.1132027

## Data and analysis provenance

Numerical results in this draft are summarized from the corresponding Step 10–15 and S14 reports under `02_Stage_B_National_Statistical_Analysis`, `03_Stage_C_Regional_Spatial_Robustness`, and `03_Stage_C_Spatial_Robustness`. The project output inventory is under `08_Documentation_Logs/Final_Project_Output_Inventory.csv`. The source dataset and license information should be verified and stated explicitly in the final release.
