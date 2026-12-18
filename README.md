# GridMind

### Intelligent Electricity Demand Forecasting, Peak Load Prediction & Anomaly Detection

GridMind is a machine learning project designed to forecast electricity demand, detect abnormal consumption patterns, and predict peak demand.

## Objectives

- Forecast hourly electricity demand.
- Compare traditional ML and deep learning models.
- Detect unusual electricity consumption.
- Predict peak electricity demand.
- Visualize historical and predicted demand.

## Machine Learning Models

- Seasonal Naive
- Random Forest
- XGBoost
- LSTM
- Transformer
- Isolation Forest

## Technology Stack

Python, Pandas, NumPy, Scikit-learn, XGBoost, PyTorch, FastAPI, React, TypeScript, PostgreSQL, MLflow, and Docker.

## Dataset

UCI Electricity Load Diagrams 2011–2014. The initial aggregate represents the combined load of observed customer connections, not a national grid.

Source: <https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014>

Original dataset by Artur Trindade. License: CC BY 4.0.

Download and prepare the dataset with `python scripts/prepare_data.py`. Raw and processed data are excluded from Git; see [data/README.md](data/README.md) for details.

## Project Status

Days 2–4 complete:

- Day 2: Dataset quality and demand patterns in `notebooks/01_data_exploration.ipynb`.
- Day 3: Time-aware feature engineering and chronological train/validation/test split in `notebooks/02_feature_engineering.ipynb`.
- Day 4: Seasonal-naive and Random Forest forecasting baselines with validation-based model selection and held-out test evaluation in `notebooks/03_baseline_forecasting.ipynb`.

Day 5: Compare XGBoost with the Day 4 seasonal-naive and Random Forest baselines, and measure errors during high-demand hours, in `notebooks/04_boosting_and_peak_errors.ipynb`.

Run the notebooks in order from the repository root after preparing the dataset with `python scripts/prepare_data.py`.

## Disclaimer

This is an educational and research-oriented machine learning project. It is not a validated electricity grid control or operational system.
