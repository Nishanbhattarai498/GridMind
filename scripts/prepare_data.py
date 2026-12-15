"""Download UCI Electricity Load Diagrams and create an hourly aggregate."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

import pandas as pd
import requests
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
ZIP_PATH = RAW_DIR / "electricity_dataset.zip"
DATASET_URL = (
    "https://archive.ics.uci.edu/static/public/"
    "321/electricityloaddiagrams20112014.zip"
)
OUTPUT_FILE = PROCESSED_DIR / "hourly_aggregate.csv"
METADATA_FILE = PROCESSED_DIR / "metadata.json"
CHUNK_SIZE = 20_000


def download_dataset() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if ZIP_PATH.exists():
        print(f"Dataset ZIP already exists: {ZIP_PATH}")
        return

    print("Downloading the UCI electricity dataset...")
    response = requests.get(DATASET_URL, stream=True, timeout=(30, 180))
    response.raise_for_status()
    total_size = int(response.headers.get("content-length", 0))
    with ZIP_PATH.open("wb") as output, tqdm(
        total=total_size or None, unit="B", unit_scale=True, desc="Download"
    ) as progress:
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if chunk:
                output.write(chunk)
                progress.update(len(chunk))


def extract_dataset() -> Path:
    with zipfile.ZipFile(ZIP_PATH) as archive:
        members = [name for name in archive.namelist() if name.lower().endswith(".txt")]
        if not members:
            raise FileNotFoundError("No TXT data file found in the UCI ZIP archive.")
        # The archive contains the source table; use its first TXT member.
        member = members[0]
        destination = RAW_DIR / Path(member).name
        if not destination.exists():
            print(f"Extracting {Path(member).name}...")
            with archive.open(member) as source, destination.open("wb") as target:
                while block := source.read(1024 * 1024):
                    target.write(block)
    return destination


def create_hourly_dataset(txt_path: Path) -> tuple[pd.DataFrame, dict]:
    """Sum customer loads at each quarter hour, then average within each hour."""
    aggregate_chunks: list[pd.Series] = []
    expected_customers: int | None = None

    for chunk in pd.read_csv(
        txt_path,
        sep=";",
        decimal=",",
        index_col=0,
        parse_dates=True,
        chunksize=CHUNK_SIZE,
        na_values=[""],
        low_memory=False,
    ):
        if expected_customers is None:
            expected_customers = len(chunk.columns)
        # min_count=1 preserves a missing quarter-hour when every customer is missing.
        aggregate_chunks.append(chunk.sum(axis=1, min_count=1))

    quarter_hourly = pd.concat(aggregate_chunks).sort_index()
    quarter_hourly.index.name = "timestamp"
    hourly = quarter_hourly.resample("h", label="right", closed="right").mean()
    hourly_df = hourly.rename("load_kw").reset_index()
    hourly_df.to_csv(OUTPUT_FILE, index=False, date_format="%Y-%m-%d %H:%M:%S")

    timestamp_diffs = quarter_hourly.index.to_series().diff().dropna()
    expected_step = pd.Timedelta(minutes=15)
    expected_hourly = pd.date_range(
        start=hourly.index.min(), end=hourly.index.max(), freq="h"
    )
    missing_timestamps = expected_hourly.difference(hourly.index)
    metadata = {
        "source": "UCI Electricity Load Diagrams 2011-2014",
        "source_url": "https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014",
        "license": "CC BY 4.0",
        "raw_file": txt_path.name,
        "aggregation": "Sum customer kW at each timestamp; mean of available 15-minute totals per right-labeled hour.",
        "customer_series": expected_customers,
        "quarter_hour_observations": int(len(quarter_hourly)),
        "quarter_hour_start": str(quarter_hourly.index.min()),
        "quarter_hour_end": str(quarter_hourly.index.max()),
        "quarter_hour_duplicate_timestamps": int(quarter_hourly.index.duplicated().sum()),
        "quarter_hour_non_15_minute_gaps": int((timestamp_diffs != expected_step).sum()),
        "hourly_observations": int(len(hourly_df)),
        "hourly_start": str(hourly.index.min()),
        "hourly_end": str(hourly.index.max()),
        "hourly_missing_values": int(hourly.isna().sum()),
        "hourly_missing_intervals_in_range": int(len(missing_timestamps)),
        "hourly_duplicate_timestamps": int(hourly_df["timestamp"].duplicated().sum()),
        "negative_hourly_values": int((hourly.dropna() < 0).sum()),
        "hourly_load_kw_summary": {
            "min": _json_number(hourly.min()),
            "mean": _json_number(hourly.mean()),
            "median": _json_number(hourly.median()),
            "max": _json_number(hourly.max()),
            "std": _json_number(hourly.std()),
        },
        "output_file": str(OUTPUT_FILE.relative_to(ROOT)),
    }
    METADATA_FILE.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return hourly_df, metadata


def _json_number(value: float) -> float | None:
    return None if pd.isna(value) else float(value)


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    download_dataset()
    txt_path = extract_dataset()
    _, metadata = create_hourly_dataset(txt_path)
    print(f"Saved hourly data to {OUTPUT_FILE}")
    print(f"Saved metadata to {METADATA_FILE}")
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
