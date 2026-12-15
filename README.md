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

Day 2 complete — Dataset quality and demand patterns explored in `notebooks/01_data_exploration.ipynb`.

## Disclaimer

This is an educational and research-oriented machine learning project. It is not a validated electricity grid control or operational system.
