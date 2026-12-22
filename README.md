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

Python, Pandas, NumPy, Scikit-learn, XGBoost, PyTorch, Matplotlib, and Jupyter.

## Dataset

UCI Electricity Load Diagrams 2011–2014. The initial aggregate represents the combined load of observed customer connections, not a national grid.

Source: <https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014>

Original dataset by Artur Trindade. License: CC BY 4.0.

Download and prepare the dataset with `python scripts/prepare_data.py`. Raw and processed data are excluded from Git; see [data/README.md](data/README.md) for details.

## Project Status

The notebook forecasting and anomaly detection workflow is complete. Days 2–9 cover:

- Day 2: Dataset quality and demand patterns in `notebooks/01_data_exploration.ipynb`.
- Day 3: Time-aware feature engineering and chronological train/validation/test splits in `notebooks/02_feature_engineering.ipynb`.
- Day 4: Seasonal-naive and Random Forest forecasting baselines in `notebooks/03_baseline_forecasting.ipynb`.
- Day 5: XGBoost comparison and high-demand error analysis in `notebooks/04_boosting_and_peak_errors.ipynb`.
- Day 6: Isolation Forest anomaly detection in `notebooks/05_anomaly_detection.ipynb`.
- Day 7: Next-hour peak classification with a validation-selected threshold in `notebooks/06_peak_load_prediction.ipynb`.
- Day 8: LSTM one-hour-ahead forecasting from the previous 24 hourly loads in `notebooks/07_lstm_forecasting.ipynb`.
- Day 9: Transformer forecasting using the same input window in `notebooks/08_transformer_forecasting.ipynb`.

To reproduce the workflow, install `requirements.txt`, prepare the dataset with `python scripts/prepare_data.py`, then run the notebooks in numerical order from the repository root. Days 8–9 use PyTorch. All eight notebooks were executed in the project environment; the Day 6 plot now handles test weeks with no predicted peak alerts, and the sequence inputs are explicitly kept as `float32` for PyTorch.

## Disclaimer

This is an educational and research-oriented machine learning project. It is not a validated electricity grid control or operational system.
