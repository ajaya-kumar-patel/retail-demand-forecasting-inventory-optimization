# Methodology

## 1. Overview

This project follows an end-to-end **predictive and prescriptive analytics** framework for retail demand and inventory management.

The methodology connects demand forecasting with inventory decision-making:

$$
Historical\ Sales
\rightarrow
Data\ Preparation
\rightarrow
Demand\ Forecasting
\rightarrow
Inventory\ Baseline
\rightarrow
Differential\ Evolution
\rightarrow
Optimized\ Inventory\ Policy
\rightarrow
Business\ Evaluation
$$

The project is divided into two major stages:

1. **Demand Forecasting** — estimate future store-level sales.
2. **Inventory Optimization** — determine improved order quantity and reorder point using the forecasted demand and inventory cost model.

---

# 2. Dataset

The project uses the **Rossmann Store Sales** dataset.

The dataset contains historical daily sales information for **1,115 retail stores**, together with calendar, promotion, holiday, and store-related information.

Important variables include:

* `Store`
* `Date`
* `Sales`
* `Customers`
* `Open`
* `Promo`
* `StateHoliday`
* `SchoolHoliday`
* Store-related attributes

Daily `Sales` is used as the primary proxy for customer demand.

The forecasting granularity is:

$$
Store \times Day
$$

This is different from SKU-level forecasting datasets such as M5 because Rossmann does not provide individual product-level sales.

---

# 3. Data Preparation

The raw retail data is prepared before forecasting.

The main preprocessing steps include:

* Converting date fields to appropriate datetime formats.
* Sorting observations chronologically.
* Handling closed-store observations appropriately.
* Checking missing values and duplicate observations.
* Joining relevant store-level information.
* Creating a consistent daily time-series structure.

The data is kept in chronological order to preserve the temporal structure of the forecasting problem.

---

# 4. Exploratory Data Analysis

Exploratory analysis is performed to understand the characteristics of retail demand.

The analysis focuses on:

* Sales distribution
* Store-level sales variation
* Customer and sales relationships
* Weekly seasonality
* Monthly and yearly patterns
* Promotion effects
* Holiday effects
* Store-level demand differences
* Trends and variability

These observations guide the selection of forecasting models and feature-engineering strategies.

---

# 5. Statistical Forecasting

Statistical forecasting models are used as baseline approaches.

The evaluated methods include:

* Naive forecasting
* Exponential smoothing / Holt-Winters
* ARIMA
* SARIMA
* SARIMAX

The statistical models provide benchmarks for determining whether machine learning models provide meaningful improvement.

For SARIMAX, relevant exogenous variables such as promotion and holiday indicators can be incorporated into the forecasting process.

---

# 6. Forecast Evaluation

Forecasting models are evaluated using time-aware train/test separation rather than random splitting.

This prevents future observations from being used to predict the past and reduces the risk of temporal data leakage.

The primary forecasting metrics are:

### Mean Absolute Error

$$
MAE =
\frac{1}{n}
\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

### Root Mean Squared Error

$$
RMSE =
\sqrt{
\frac{1}{n}
\sum_{i=1}^{n}
(y_i-\hat{y}_i)^2
}
$$

### Weighted Absolute Percentage Error

$$
WAPE =
\frac{
\sum |y_i-\hat{y}_i|
}{
\sum |y_i|
}
$$

### R² Score

R² is used to measure the proportion of variation in observed sales explained by the forecasting model.

---

# 7. Machine Learning Feature Engineering

Machine learning models use features derived only from information available at the forecasting time.

### Calendar Features

Temporal features include:

* Day of week
* Day
* Month
* Year
* Week-related features

These features allow models to capture recurring calendar patterns.

### Business Features

Relevant business variables include:

* Promotion status
* State holiday
* School holiday
* Store information

### Lag Features

Historical sales are converted into lagged predictors, including:

* Lag 1
* Lag 7
* Lag 14
* Lag 28

These features allow the model to use recent and weekly historical demand patterns.

### Rolling Features

Rolling statistics are calculated from historical observations to represent local demand behavior.

Examples include:

* Rolling mean
* Rolling standard deviation
* Other rolling demand statistics

Care is taken to avoid using the current or future target value when constructing historical features.

---

# 8. Machine Learning Models

Several machine learning algorithms are evaluated:

* Linear Regression
* Random Forest
* XGBoost
* LightGBM

These models are compared against the statistical forecasting baselines using the same forecasting evaluation framework.

Tree-based ensemble models are particularly useful because retail demand can depend on nonlinear interactions between temporal, promotional, holiday, and historical-demand variables.

---

# 9. Final Demand Forecast

The best-performing forecasting approach is selected based on forecasting performance.

The resulting demand estimates provide the input for the inventory optimization stage.

Conceptually:

$$
Historical\ Sales
\rightarrow
Forecasting\ Model
\rightarrow
\hat{D}_{t+h}
$$

where $\hat{D}_{t+h}$ represents estimated future demand.

The purpose of this stage is not only to minimize prediction error, but to produce useful demand information for downstream inventory decisions.

---

# 10. Inventory Baseline

The inventory optimization stage begins with a traditional inventory policy.

The baseline uses:

* Economic Order Quantity (EOQ)
* Safety Stock
* Reorder Point (ROP)

### Economic Order Quantity

$$
Q^* =
\sqrt{\frac{2DS}{H}}
$$

where:

* $D$ = demand
* $S$ = ordering cost
* $H$ = holding cost

### Safety Stock

Safety stock provides protection against demand variability.

$$
SS=z\sigma_L
$$

where:

* $z$ = service-level factor
* $\sigma_L$ = demand variability during lead time

### Reorder Point

$$
ROP=\mu_L+SS
$$

where:

* $\mu_L$ = expected demand during lead time
* $SS$ = safety stock

The resulting EOQ/ROP policy serves as the benchmark against which the optimized policy is evaluated.

---

# 11. Inventory Cost Model

The inventory objective combines the main inventory-related costs:

$$
Total\ Cost =
Holding\ Cost +
Ordering\ Cost +
Stockout\ Cost
$$

The model therefore captures the trade-off between keeping additional inventory and the risk/cost of insufficient inventory.

Because the Rossmann dataset does not directly provide procurement costs, holding costs, stockout costs, or supplier lead times, these operational parameters are defined using documented assumptions.

The same assumptions are applied consistently when comparing the baseline and optimized policies.

---

# 12. Differential Evolution Optimization

To improve upon the traditional EOQ/ROP policy, **Differential Evolution (DE)** is used as the optimization algorithm.

The optimization variables are:

$$
x=[Q,R]
$$

where:

* $Q$ = order quantity
* $R$ = reorder point

The objective is:

$$
\min_{Q,R} Total\ Cost(Q,R)
$$

subject to the defined inventory and operational constraints.

Differential Evolution is a population-based evolutionary optimization algorithm. Candidate inventory policies are iteratively improved through:

1. Population initialization
2. Mutation
3. Crossover
4. Selection
5. Iterative evolution toward lower-cost solutions

The implementation searches the feasible decision space for inventory policies that provide lower total cost than the traditional baseline.

---

# 13. Baseline vs Optimization

For each store, two inventory policies are evaluated:

### Traditional Policy

$$
EOQ + Safety\ Stock + ROP
$$

### Optimized Policy

$$
Differential\ Evolution(Q,R)
$$

The resulting policies are compared using:

* Total inventory cost
* Holding cost
* Ordering cost
* Stockout cost
* Fill rate / service level
* Replenishment frequency
* Inventory levels

This makes it possible to measure whether optimization produces a meaningful business improvement rather than evaluating the optimizer only from a mathematical objective.

---

# 14. End-to-End Methodology

The complete methodology can be summarized as:

```text
Rossmann Sales Data
        │
        ▼
Data Cleaning & Preparation
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Statistical Forecasting
        │
        ├── Naive
        ├── Holt-Winters
        ├── ARIMA
        ├── SARIMA
        └── SARIMAX
        │
        ▼
Machine Learning Feature Engineering
        │
        ├── Calendar Features
        ├── Promotion/Holiday Features
        ├── Lag Features
        └── Rolling Features
        │
        ▼
Machine Learning Models
        │
        ├── Linear Regression
        ├── Random Forest
        ├── XGBoost
        └── LightGBM
        │
        ▼
Demand Forecast
        │
        ▼
EOQ + Safety Stock + ROP
        │
        ▼
Differential Evolution
        │
        ▼
Optimized Q and R
        │
        ▼
Cost & Service-Level Comparison
```

---

# 15. Business Decision Framework

The methodology ultimately converts a predictive problem into a prescriptive decision problem:

$$
\boxed{
What\ will\ demand\ be?
\rightarrow
How\ much\ inventory\ should\ be\ held?
\rightarrow
When\ should\ replenishment\ occur?
}
$$

The key objective is therefore to connect forecasting accuracy with measurable inventory and business outcomes.
