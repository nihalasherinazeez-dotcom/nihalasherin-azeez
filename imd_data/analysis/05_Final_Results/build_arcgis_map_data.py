"""Package existing rainfall-record outputs for ArcGIS Pro mapping.

This script reshapes retained CSV results into GIS-friendly CSV and GeoJSON.
It does not recalculate record statistics or infer cell-level significance.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]  # imd_data
ANALYSIS = ROOT / "analysis"
OUT = ANALYSIS / "05_Final_Results" / "ArcGIS_Pro_Map_Data"
OUT.mkdir(parents=True, exist_ok=True)

CELL_RESULTS = ANALYSIS / "02_Stage_B_National_Statistical_Analysis" / "04_Observed_Expected_Record_Statistics" / "Step_10A_Per_Cell_Weighted_Record_Statistics.csv"
WEIGHTS = ANALYSIS / "02_Stage_B_National_Statistical_Analysis" / "01_Input_Validation" / "Step_9A_India_Grid_Cell_Area_Weights.csv"
BLOCK_PRIMARY = ANALYSIS / "03_Stage_C_Regional_Spatial_Robustness" / "03_Spatial_1Degree_FDR_Maps" / "Step_15A_RX1_1Degree_Block_Results.csv"
BLOCK_ALT = ANALYSIS / "03_Stage_C_Regional_Spatial_Robustness" / "03_Spatial_Record_Ratio_Analysis" / "S13_Step5_Spatial_Block_FDR_Results_Alpha010.csv"


def json_value(value):
    if pd.isna(value):
        return None
    if hasattr(value, "item"):
        value = value.item()
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float, str)):
        return value
    return str(value)


def feature_collection(features):
    return {"type": "FeatureCollection", "features": features}


def write_geojson(path: Path, features):
    path.write_text(json.dumps(feature_collection(features), ensure_ascii=False, allow_nan=False), encoding="utf-8")


def build_cells():
    df = pd.read_csv(CELL_RESULTS)
    weights = pd.read_csv(WEIGHTS)
    keys = ["latitude", "longitude"]
    if df.duplicated(["variable", "baseline_start", *keys]).any():
        raise ValueError("Duplicate cell/index/baseline rows in per-cell source")
    if weights.duplicated(keys).any():
        raise ValueError("Duplicate coordinates in cell area/region table")
    grid = weights.copy()
    expected_cells = len(grid)
    variables = [("rx1", "RX1"), ("rx3", "RX3"), ("jjas_rx1", "JJAS_RX1")]
    baselines = [1901, 1921, 1951]
    for var, short in variables:
        for baseline in baselines:
            subset = df[(df.variable == var) & (df.baseline_start == baseline)][
                [*keys, "recent_record_count", "weighted_record_contribution"]
            ].copy()
            if len(subset) != expected_cells:
                raise ValueError(f"Expected {expected_cells} rows for {var}/{baseline}, got {len(subset)}")
            subset = subset.rename(columns={
                "recent_record_count": f"{short}_{baseline}_records",
                "weighted_record_contribution": f"{short}_{baseline}_weighted_contribution",
            })
            grid = grid.merge(subset, on=keys, how="left", validate="one_to_one")
    if grid.isna().any().any():
        raise ValueError("Some map cells have missing attributes after joins")
    grid.insert(0, "cell_id", range(1, len(grid) + 1))
    grid["geometry_note"] = "0.25-degree cell polygon centred on longitude/latitude"
    csv_path = OUT / "India_Recent_Record_Counts_By_Grid_Cell.csv"
    grid.to_csv(csv_path, index=False, float_format="%.8f", encoding="utf-8-sig")

    features = []
    half = 0.125
    for row in grid.to_dict(orient="records"):
        lon, lat = float(row["longitude"]), float(row["latitude"])
        ring = [[lon-half, lat-half], [lon+half, lat-half], [lon+half, lat+half], [lon-half, lat+half], [lon-half, lat-half]]
        properties = {k: json_value(v) for k, v in row.items() if k != "geometry_note"}
        features.append({"type": "Feature", "properties": properties, "geometry": {"type": "Polygon", "coordinates": [ring]}})
    write_geojson(OUT / "India_Recent_Record_Grid_Cells_0p25deg.geojson", features)
    return len(grid)


def block_polygon(lat, lon):
    south, west = float(lat), float(lon)
    ring = [[west, south], [west+1, south], [west+1, south+1], [west, south+1], [west, south]]
    return {"type": "Polygon", "coordinates": [ring]}


def build_block_layer(source: Path, output: Path, alternate: bool):
    df = pd.read_csv(source)
    if alternate:
        df = df.rename(columns={
            "baseline_year": "baseline_start",
            "number_of_cells": "valid_cell_count",
            "observed_ratio": "observed_expected_ratio",
            "permutation_p_value": "raw_permutation_p",
            "fdr_q_value": "fdr_adjusted_p",
        })
        df["eligible_for_testing"] = True
        df["fdr_significant"] = df["fdr_significant"].astype(bool)
    else:
        df["fdr_significant"] = df["fdr_significant"].astype(bool)
        df["eligible_for_testing"] = df["eligible_for_testing"].astype(bool)

    lat_col, lon_col = "block_latitude", "block_longitude"
    features = []
    for (lat, lon), group in df.groupby([lat_col, lon_col], sort=True):
        props = {"block_id": str(group.iloc[0]["block_id"]), "block_south": int(lat), "block_west": int(lon),
                 "centroid_lat": float(lat)+0.5, "centroid_lon": float(lon)+0.5,
                 "map_units": "degrees in EPSG:4326; block bounds follow floor(latitude), floor(longitude)"}
        for _, row in group.iterrows():
            year = int(row["baseline_start"])
            prefix = f"b{year}_"
            field_map = {
                "valid_cell_count": "cells", "eligible_for_testing": "eligible",
                "observed_record_count": "observed_records", "expected_record_count": "expected_records",
                "observed_expected_ratio": "record_ratio", "null_2_5_percentile_ratio": "null_p025",
                "null_97_5_percentile_ratio": "null_p975", "upper_tail_exceedances": "exceedances",
                "raw_permutation_p": "raw_p", "fdr_adjusted_p": "fdr_q", "fdr_significant": "fdr_sig",
            }
            for source_col, target in field_map.items():
                if source_col in row.index:
                    props[prefix+target] = json_value(row[source_col])
            if alternate:
                for source_col, target in [("null_mean", "null_mean"), ("null_standard_deviation", "null_sd"),
                                           ("null_95th_percentile", "null_p95"), ("null_99th_percentile", "null_p99")]:
                    props[prefix+target] = json_value(row[source_col])
        features.append({"type": "Feature", "properties": props, "geometry": block_polygon(lat, lon)})
    write_geojson(OUT / output, features)
    return len(features)


def main():
    cells = build_cells()
    primary = build_block_layer(BLOCK_PRIMARY, "RX1_OneDegree_Blocks_Primary_Seed5.geojson", alternate=False)
    alternate = build_block_layer(BLOCK_ALT, "RX1_OneDegree_Blocks_Sensitivity_Seed20261119.geojson", alternate=True)
    print(f"Wrote {cells} grid cells; {primary} primary one-degree blocks; {alternate} sensitivity blocks")
    print(OUT)


if __name__ == "__main__":
    main()
