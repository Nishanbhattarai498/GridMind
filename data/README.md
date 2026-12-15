# Data handling

The raw UCI archive and generated processed data are intentionally excluded from Git because of their size. Run `python scripts/prepare_data.py` from the project root to download the source archive and create `data/processed/hourly_aggregate.csv` plus its metadata report.

The aggregate is the combined load of the dataset's observed customer connections. Hourly values are calculated as the mean of the available quarter-hour aggregate readings; missing hourly bins are kept so they can be inspected during data quality analysis.
