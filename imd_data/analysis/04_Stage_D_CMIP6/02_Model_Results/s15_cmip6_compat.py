"""Handbook S15 CMIP6 RX1 analysis, with an affine-compatible India mask.

Computes both equal-grid-cell (handbook example) and latitude-area-weighted
ratios so they can be compared with the observational project's area-weighted
national statistic. Outputs a reproducible CSV summary.
"""

from pathlib import Path
import sys

import geopandas as gpd
import numpy as np
import pandas as pd
import regionmask
import xarray as xr

PROJECT_ROOT = Path(__file__).resolve().parents[4]
REFERENCE_CODE = PROJECT_ROOT / "imd_data" / "analysis" / "07_Project_Code" / "02_Reference_Code_Archive"
SHAPEFILE = PROJECT_ROOT / "imd_data" / "data" / "annual" / "shapes" / "States" / "Admin2.shp"
OUTPUT = Path(__file__).resolve().parent / "S15_GFDL_ESM4_CMIP6_Summary.csv"
sys.path.insert(0, str(REFERENCE_CODE))
from records import expected_records, record_flags  # noqa: E402


CATALOG_URL = "https://storage.googleapis.com/cmip6/pangeo-cmip6.csv"
SOURCE = sys.argv[1] if len(sys.argv) > 1 else "GFDL-ESM4"
MEMBER = "r1i1p1f1"
PERIOD_START, PERIOD_END = 1891, 2014
RECENT_YEARS = 34  # model years 1981-2014
CONTROL_STRIDE = 10


def choose_store(catalog, experiment):
    rows = catalog.query(
        "table_id == 'day' and variable_id == 'pr' and source_id == @SOURCE and experiment_id == @experiment"
    )
    rows = rows[rows.member_id == MEMBER]
    if rows.empty:
        raise RuntimeError(f"No daily precipitation store found for {SOURCE}, {experiment}, {MEMBER}")
    return rows.iloc[0]


def india_rx1(catalog, experiment, india):
    row = choose_store(catalog, experiment)
    ds = xr.open_zarr(
        row.zstore,
        consolidated=True,
        storage_options={"token": "anon"},
    )
    pr = ds["pr"].sel(lat=slice(6, 38.5), lon=slice(66, 100)) * 86400.0
    # The historical experiments only need the analysis period. Slice before
    # the daily-to-annual reduction so remote Zarr reads skip unused years.
    if experiment != "piControl":
        pr = pr.sel(time=slice(f"{PERIOD_START}-01-01", f"{PERIOD_END}-12-31"))
    # Force the Shapely backend: the installed affine 3.0.1 breaks regionmask's
    # rasterize transform. The Shapely path tests grid-cell centres against India.
    india_mask = regionmask.from_geopandas(india).mask(pr.lon, pr.lat, method="shapely").notnull()
    time_chunks = tuple(int(size) for size in pr.chunks[0])
    time_offsets = np.concatenate(([0], np.cumsum(time_chunks)))
    total_chunks = len(time_chunks)
    cache_path = Path(__file__).resolve().parent / f"S15_{SOURCE}_{experiment}_AnnualMax_Cache.npz"
    signature = f"{row.zstore}|{experiment}|{pr.sizes['time']}|{time_chunks}|{PERIOD_START}|{PERIOD_END}"
    annual_by_year = {}
    next_time = 0

    if cache_path.exists():
        try:
            with np.load(cache_path, allow_pickle=False) as cached:
                if str(cached["signature"].item()) == signature:
                    next_time = int(cached["next_time"].item())
                    for year, grid in zip(cached["years"], cached["values"]):
                        annual_by_year[int(year)] = grid.copy()
                    print(f"  resuming from daily record {next_time:,}/{pr.sizes['time']:,}", flush=True)
        except (OSError, KeyError, ValueError):
            annual_by_year = {}
            next_time = 0

    def save_cache(next_index):
        years = np.array(sorted(annual_by_year), dtype=np.int32)
        grids = np.stack([annual_by_year[int(year)] for year in years])
        temporary = cache_path.with_name(cache_path.stem + ".tmp.npz")
        np.savez_compressed(
            temporary,
            signature=np.array(signature),
            next_time=np.array(next_index, dtype=np.int64),
            years=years,
            values=grids,
        )
        temporary.replace(cache_path)

    first_chunk = int(np.searchsorted(time_offsets, next_time, side="left"))
    if time_offsets[first_chunk] != next_time:
        raise RuntimeError(f"Invalid resume position in {cache_path}: {next_time}")
    for chunk_index in range(first_chunk, total_chunks):
        start = int(time_offsets[chunk_index])
        end = int(time_offsets[chunk_index + 1])
        block = pr.isel(time=slice(start, end))
        chunk_annual = block.where(india_mask).groupby("time.year").max("time").load()
        for year, grid in zip(chunk_annual.year.values, chunk_annual.values):
            year = int(year)
            if year in annual_by_year:
                annual_by_year[year] = np.fmax(annual_by_year[year], grid)
            else:
                annual_by_year[year] = grid.copy()
        next_index = end
        print(f"  {experiment}: data chunks {chunk_index + 1}/{total_chunks} complete", flush=True)
        if (chunk_index + 1) % 5 == 0 or next_index == pr.sizes["time"]:
            save_cache(next_index)

    years = np.array(sorted(annual_by_year), dtype=np.int32)
    annual_values = np.stack([annual_by_year[int(year)] for year in years])
    annual = xr.DataArray(
        annual_values,
        dims=("year", "lat", "lon"),
        coords={"year": years, "lat": pr.lat.values, "lon": pr.lon.values},
        name="pr",
    ).sel(year=slice(PERIOD_START, PERIOD_END))
    values = annual.stack(cell=("lat", "lon")).transpose("year", "cell").values
    complete_cells = np.isfinite(values).all(axis=0)
    values = values[:, complete_cells]
    if values.shape[0] != PERIOD_END - PERIOD_START + 1:
        raise RuntimeError(f"Unexpected annual coverage for {experiment}: {annual.year.values[[0, -1]]}")
    latitudes = annual.stack(cell=("lat", "lon")).transpose("year", "cell").lat.values[complete_cells]
    lat_weights = np.cos(np.deg2rad(latitudes))
    return values, lat_weights, row.member_id, str(row.zstore)


def record_ratio(values, weights=None, recent_years=RECENT_YEARS):
    flags = record_flags(values)
    recent_weighted_records = flags[-recent_years:].sum(axis=0)
    if weights is None:
        observed = recent_weighted_records.mean()
    else:
        weights = np.asarray(weights, dtype=float)
        weights = weights / weights.sum()
        observed = np.dot(recent_weighted_records, weights)
    expected = expected_records(values.shape[0])[-recent_years:].sum()
    return float(observed / expected)


def main():
    print(f"Reading Pangeo CMIP6 catalogue for {SOURCE} {MEMBER}", flush=True)
    catalog = pd.read_csv(CATALOG_URL)
    india = gpd.read_file(SHAPEFILE).to_crs("EPSG:4326").dissolve()
    series = {}
    stores = {}
    for experiment in ("historical", "hist-nat", "piControl"):
        print(f"Processing {experiment}", flush=True)
        values, weights, member, store = india_rx1(catalog, experiment, india)
        series[experiment] = (values, weights, member)
        stores[experiment] = store
        print(f"  annual years={values.shape[0]}, complete India cells={values.shape[1]}", flush=True)

    control, control_weights, control_member = series["piControl"]
    starts = list(range(0, control.shape[0] - (PERIOD_END - PERIOD_START), CONTROL_STRIDE))
    control_equal = []
    control_area = []
    for start in starts:
        segment = control[start : start + (PERIOD_END - PERIOD_START + 1)]
        segment_weights = control_weights
        control_equal.append(record_ratio(segment))
        control_area.append(record_ratio(segment, segment_weights))

    rows = []
    for experiment in ("historical", "hist-nat"):
        values, weights, member = series[experiment]
        rows.append(
            {
                "source_id": SOURCE,
                "experiment": experiment,
                "member_id": member,
                "period": f"{PERIOD_START}-{PERIOD_END} (recent {PERIOD_END-RECENT_YEARS+1}-{PERIOD_END})",
                "complete_india_cells": values.shape[1],
                "equal_cell_record_ratio": record_ratio(values),
                "latitude_area_weighted_record_ratio": record_ratio(values, weights),
                "control_segments": 0,
                "control_stride_years": "",
                "control_equal_mean": "",
                "control_equal_2_5_percentile": "",
                "control_equal_97_5_percentile": "",
                "control_area_weighted_mean": "",
                "control_area_weighted_2_5_percentile": "",
                "control_area_weighted_97_5_percentile": "",
                "zarr_store": stores[experiment],
            }
        )

    rows.append(
        {
            "source_id": SOURCE,
            "experiment": "piControl rolling segments",
            "member_id": control_member,
            "period": f"{PERIOD_START}-{PERIOD_END} year windows",
            "complete_india_cells": control.shape[1],
            "equal_cell_record_ratio": "",
            "latitude_area_weighted_record_ratio": "",
            "control_segments": len(starts),
            "control_stride_years": CONTROL_STRIDE,
            "control_equal_mean": np.mean(control_equal),
            "control_equal_2_5_percentile": np.percentile(control_equal, 2.5),
            "control_equal_97_5_percentile": np.percentile(control_equal, 97.5),
            "control_area_weighted_mean": np.mean(control_area),
            "control_area_weighted_2_5_percentile": np.percentile(control_area, 2.5),
            "control_area_weighted_97_5_percentile": np.percentile(control_area, 97.5),
            "zarr_store": stores["piControl"],
        }
    )

    summary = pd.DataFrame(rows)
    summary.to_csv(OUTPUT, index=False)
    print(f"Saved {OUTPUT}", flush=True)
    print(summary.to_string(index=False), flush=True)
    print(
        "Note: piControl windows overlap (10-year stride), so percentiles describe the sampled control windows and are not independent-sample confidence intervals.",
        flush=True,
    )


if __name__ == "__main__":
    main()
