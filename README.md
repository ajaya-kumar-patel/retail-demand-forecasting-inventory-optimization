# Retail Demand Forecasting & Inventory Optimization

An end-to-end data science project that combines **retail demand forecasting** with **inventory optimization** to support better ordering decisions and reduce inventory costs.

The project uses the **Rossmann Store Sales** dataset and follows a practical pipeline:

**Demand Data → Forecasting → Inventory Parameters → Optimization → Cost & Service-Level Evaluation**

## Project Overview

Retail businesses need to predict future demand and determine how much inventory to order and when to reorder.

This project addresses both problems:

1. **Demand Forecasting** — predict future store-level sales using statistical and machine learning methods.
2. **Inventory Optimization** — use the demand information to optimize order quantity and reorder point while balancing inventory cost and service level.

## Dataset

The project uses the **Rossmann Store Sales** dataset containing historical sales information across **1,115 stores**.

Key information includes:

* Store-level daily sales
* Customers
* Promotions
* School holidays
* Store holidays
* Date and temporal information

## Demand Forecasting

The forecasting pipeline was developed progressively from statistical baselines to machine learning models.

### Feature Engineering

Features were created to capture temporal and demand patterns:

* Day of week
* Month
* Year
* Promotion indicators
* Holiday information
* Lagged demand
* Rolling demand statistics

### Models

Statistical forecasting methods were evaluated as baselines, followed by machine learning approaches including:

* Naive forecasting
* Holt-Winters
* ARIMA / SARIMA / SARIMAX
* Linear Regression
* Random Forest
* XGBoost
* LightGBM

The final machine learning model achieved:

* **WAPE: 8.14%**
* **R²: 0.929**

This provided the demand estimates used for the subsequent inventory optimization stage.

## Inventory Optimization

The second stage converts demand forecasts into inventory decisions.

Traditional inventory policies were first established using:

* Economic Order Quantity (**EOQ**)
* Safety Stock
* Reorder Point (**ROP**)

Instead of using fixed analytical EOQ/ROP values, **Differential Evolution (DE)** was implemented to search for better inventory decisions.

### Optimization Variables

For each store, the optimization determines:

* **Q** — Order Quantity
* **R** — Reorder Point

The objective is to minimize total inventory cost while satisfying service-level and operational constraints.

### Optimization Objective

The optimization considers the trade-off between:

* Ordering cost
* Holding cost
* Stockout-related cost
* Service level / fill rate

Differential Evolution searches the feasible solution space to identify inventory policies that provide a lower-cost solution than the traditional EOQ/ROP approach.

## Results

The optimized inventory policies were compared against traditional EOQ/ROP policies across **1,115 stores**.

| Metric                   |                                Result |
| ------------------------ | ------------------------------------: |
| Stores evaluated         |                                 1,115 |
| Inventory cost reduction |                            **14.62%** |
| Optimization method      |                Differential Evolution |
| Decision variables       | Order Quantity (Q), Reorder Point (R) |
| Baseline                 |                 Traditional EOQ / ROP |

The optimized policies reduced overall inventory cost while maintaining/improving the required service-level performance.

## Project Pipeline

```text
Rossmann Sales Data
        │
        ▼
Data Cleaning & EDA
        │
        ▼
Feature Engineering
        │
        ▼
Statistical Forecasting
        │
        ▼
Machine Learning Forecasting
        │
        ▼
Demand Estimation
        │
        ▼
EOQ + Safety Stock + ROP Baseline
        │
        ▼
Differential Evolution
        │
        ▼
Optimized Q & R
        │
        ▼
Cost & Fill-Rate Comparison
```

## Tech Stack

* **Python**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **Statsmodels**
* **XGBoost**
* **LightGBM**
* **SciPy**
* **Matplotlib**
* **Seaborn**

## Key Takeaways

* Built an end-to-end **retail demand forecasting pipeline**.
* Compared statistical forecasting with machine learning approaches.
* Engineered temporal, promotional, lag, and rolling-demand features.
* Developed inventory policies using **EOQ, Safety Stock, and ROP**.
* Implemented **Differential Evolution** for inventory decision optimization.
* Optimized **order quantity and reorder point** across 1,115 stores.
* Achieved **14.62% overall inventory-cost reduction** compared with traditional EOQ/ROP.

## Conclusion

This project demonstrates how **demand forecasting and inventory optimization can be combined into a single decision-support pipeline**.

Rather than stopping at predicting future sales, the project uses those predictions to make actionable inventory decisions - determining **how much to order and when to reorder** while balancing cost and service level.
