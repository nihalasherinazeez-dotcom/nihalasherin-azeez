# ArcGIS Pro map data for the India rainfall record project

## What is included

These files expose the numerical data behind the spatial analyses so the maps can be rebuilt in ArcGIS Pro. They were reshaped from retained analysis tables; record statistics were not recalculated.

| File | Contents | Recommended use |
|---|---|---|
| `India_Recent_Record_Grid_Cells_0p25deg.geojson` | 4,528 selected 0.25-degree grid-cell polygons, with region, area weights, and recent RX1, RX3, and JJAS RX1 record counts for baseline starts 1901, 1921, and 1951 | Main cell-scale map layer; select a record-count field to symbolize |
| `India_Recent_Record_Counts_By_Grid_Cell.csv` | Same cell attributes as a table, with `longitude` and `latitude` center coordinates | XY Table To Point, joins, and attribute inspection |
| `RX1_OneDegree_Blocks_Primary_Seed5.geojson` | One-degree block polygons for the primary handbook procedure; both 1901 and 1951 baseline metrics, eligibility, raw p, FDR q, and significance flags | Recreate the reported Step 15A block maps |
| `RX1_OneDegree_Blocks_Sensitivity_Seed20261119.geojson` | The eligible one-degree blocks for the alternate-seed S13 sensitivity run, alpha 0.10, both baselines | Sensitivity comparison only; keep separate from the primary layer |

The CSV and GeoJSON both use WGS 84 geographic coordinates (EPSG:4326), with longitude as X and latitude as Y. Cell polygons are constructed as 0.25 by 0.25 degree squares centered on the source grid coordinates. One-degree block polygons use the integer lower-left latitude/longitude stored in the source, with bounds from that coordinate to +1 degree. Overlay the project's India boundary for cartographic context. The grid cells represent center-selected analysis cells and may extend across the administrative boundary at the edge of India.

## Add the layers in ArcGIS Pro

1. Add either GeoJSON layer directly to the map. If ArcGIS Pro does not add GeoJSON directly, run **GeoJSON To Features** and set the output coordinate system to GCS WGS 1984.
2. For the CSV, use **XY Table To Point** with X=`longitude`, Y=`latitude`, coordinate system GCS WGS 1984. The points are cell centers; use the GeoJSON polygons when mapping cell footprints.
3. For the grid-cell layer, choose one field such as `RX1_1901_records`, `RX3_1951_records`, or `JJAS_RX1_1901_records` for graduated or classified symbology. The value is the count of strict new records during 1991–2024 at that cell under the named baseline.
4. For the primary block layer, map `b1901_record_ratio` or `b1951_record_ratio` for the block ratio, and use `b1901_fdr_sig` / `b1951_fdr_sig` for the handbook FDR significance mask. Use the matching `b*_eligible` field to distinguish tested blocks from blocks that were excluded for having fewer than eight selected cells.
5. Keep the primary seed-5 and alternate seed-20261119 layers separate. Do not combine their significance fields into a single result.

## Field interpretation

In the grid-cell layer, `RX1_*_records`, `RX3_*_records`, and `JJAS_RX1_*_records` are unweighted counts at an individual cell. `*_weighted_contribution` is the cell record count multiplied by its normalized cosine-latitude weight. `normalized_area_weight` values sum to approximately one across the 4,528-cell mask. Region abbreviations are CI (Central India), NE (Northeast), NW (Northwest), and SP (Southern Peninsula).

Grid-cell record counts are descriptive. The project did not run a significance test independently for each cell, so these fields must not be styled or labelled as per-cell statistical significance. The formal local spatial inference is at one-degree block level. In that layer, `record_ratio` is observed divided by expected block records; `raw_p` is the one-sided whole-map permutation p-value; `fdr_q` is the Benjamini–Hochberg adjusted p-value; and `fdr_sig` records the source report's result. Primary Step 15A uses seed 5, 2,000 whole-map permutations, 286 eligible blocks, and FDR alpha 0.10. Its significant blocks are three for 1901 and zero for 1951. The sensitivity layer uses seed 20261119; block 35_79 changes status between seeds, which is why the two layers are separate.

Null percentiles and p/q fields are missing for blocks not eligible for testing. Those missing values are intentional. Do not replace them with zero. `fdr_sig = false` together with `eligible = false` means not tested; `fdr_sig = false` and `eligible = true` means tested but not FDR-significant.

## Underlying rainfall data

The annual gridded analysis inputs remain in `imd_data\data\annual` as the 1901–2024 year-specific NetCDF files. The combined files are `India_Rainfall_1901_2024.nc` and `India_Rainfall_Records_1901_2024.nc` in that same folder. These are the source science data; the GeoJSON products in this package are the spatial record-analysis summaries, not replacement rainfall grids.

## Source analysis tables

- Cell-level values: `analysis\02_Stage_B_National_Statistical_Analysis\04_Observed_Expected_Record_Statistics\Step_10A_Per_Cell_Weighted_Record_Statistics.csv`
- Coordinates and area/region weights: `analysis\02_Stage_B_National_Statistical_Analysis\01_Input_Validation\Step_9A_India_Grid_Cell_Area_Weights.csv`
- Primary blocks: `analysis\03_Stage_C_Regional_Spatial_Robustness\03_Spatial_1Degree_FDR_Maps\Step_15A_RX1_1Degree_Block_Results.csv`
- Alternate-seed blocks: `analysis\03_Stage_C_Regional_Spatial_Robustness\03_Spatial_Record_Ratio_Analysis\S13_Step5_Spatial_Block_FDR_Results_Alpha010.csv`

The GeoJSON geometries were generated from the source coordinates using the regular 0.25-degree analysis grid and the reported one-degree floor-bin definition. They are suitable for thematic map production in geographic coordinates; for area calculations or scale-accurate measurements, project them into an appropriate projected coordinate system first.
