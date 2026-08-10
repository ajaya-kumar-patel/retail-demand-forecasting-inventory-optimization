# Business Problem

## 1. Business Context

Retail businesses need to maintain sufficient inventory to satisfy customer demand while avoiding excessive inventory costs.

Poor inventory decisions can result in two major problems:

* **Overstocking** — increases holding and storage costs and ties up working capital.
* **Stockouts** — result in lost sales, lower product availability, and reduced customer satisfaction.

Demand forecasting can help estimate future sales, but accurate forecasts alone are not sufficient for effective inventory management. Forecasts must ultimately be converted into operational decisions such as **how much inventory to order and when to reorder**.

This project therefore combines **retail demand forecasting with inventory optimization** to develop a data-driven replenishment framework.

---

## 2. Problem Statement

The objective of this project is to develop a **Retail Demand Forecasting and Inventory Optimization system** using historical store-level sales data.

The project addresses two connected problems:

1. **Demand Forecasting:** Predict future daily sales for individual retail stores using historical sales patterns and relevant business and calendar information.
2. **Inventory Optimization:** Determine appropriate inventory replenishment decisions using the estimated demand while balancing inventory-related costs and service-level requirements.

The overall objective is to use demand forecasts to make better inventory decisions and reduce unnecessary inventory costs without significantly compromising product availability.

---

## 3. Dataset and Business Setting

The project uses the **Rossmann Store Sales dataset**, which contains historical daily sales data for **1,115 retail stores**.

Important variables include:

* Store identifier
* Date
* Daily sales
* Number of customers
* Promotion status
* State holiday
* School holiday
* Store opening status
* Store-related characteristics

The historical sales data is used as the primary proxy for customer demand.

Because the dataset does not directly provide inventory levels, ordering costs, holding costs, or supplier lead times, the inventory optimization component uses documented assumptions for these operational parameters.

---

## 4. Forecasting Problem

The forecasting component estimates future store-level daily sales from historical observations and available explanatory variables.

Given historical demand:

$$
D_{t-k},D_{t-k+1},\ldots,D_t
$$

the system estimates future demand:

$$
\hat{D}*{t+1},\hat{D}*{t+2},\ldots,\hat{D}_{t+h}
$$

where:

* $D_t$ = observed sales at time $t$
* $\hat{D}_t$ = predicted sales
* $h$ = forecast horizon

The project evaluates both **statistical forecasting methods and machine learning models**.

Statistical models provide important baselines, while machine learning models use temporal, promotional, holiday, lag, and rolling-demand features to capture nonlinear relationships in retail demand.

---

## 5. Forecasting Unit

The primary forecasting unit is:

> **Store × Day**

For each retail store, daily sales are forecast independently using historical information associated with that store.

This differs from SKU-level forecasting problems because the Rossmann dataset does not provide individual product/SKU sales.

The project therefore focuses on **store-level demand forecasting** and subsequently uses the resulting demand estimates for inventory planning.

---

## 6. Forecast Horizon

The forecasting problem focuses on **short-term daily demand forecasting**.

The forecast can be represented as:

$$
\hat{D}_{t+1:t+h}
$$

where $h$ represents the selected short-term forecasting horizon.

The primary purpose of the forecast is not only to measure prediction accuracy but also to provide demand estimates that can be used as inputs to inventory planning and replenishment decisions.

---

## 7. Forecasting Approach

The forecasting pipeline was developed progressively from simple statistical baselines to machine learning models.

### Statistical Baselines

The project evaluates forecasting approaches such as:

* Naive forecasting
* Moving-average based approaches
* Exponential smoothing
* Holt-Winters
* SARIMA
* SARIMAX

These models provide benchmarks against which machine learning approaches can be compared.

### Machine Learning

Machine learning models use engineered features including:

* Day of week
* Month
* Year
* Promotion indicators
* Holiday indicators
* Lagged sales
* Rolling sales statistics
* Other temporal features

Models evaluated include:

* Linear Regression
* Random Forest
* XGBoost
* LightGBM

The final machine learning model demonstrated substantially better performance than the basic forecasting baselines.

The achieved forecasting performance was approximately:

* **WAPE: 8.14%**
* **R²: 0.929**

These forecasts are subsequently used as inputs to the inventory optimization stage.

---

## 8. Inventory Optimization Problem

Forecasted demand must be converted into inventory decisions.

The inventory optimization component determines appropriate replenishment parameters such as:

* Safety stock
* Reorder point
* Order quantity

The basic inventory policy is based on the relationship:

$$
ROP = \text{Expected Lead-Time Demand} + SS
$$

where $SS$ represents safety stock.

The initial inventory policy provides a traditional baseline using **EOQ, safety stock, and reorder point calculations**.

The project then uses optimization to determine improved inventory decisions.

---

## 9. Inventory Cost Model

The inventory optimization considers the major components of inventory-related cost:

$$
Total\ Cost =
Holding\ Cost +
Ordering\ Cost +
Stockout\ Cost
$$

### Holding Cost

Holding cost represents the cost of keeping inventory in stock.

### Ordering Cost

Ordering cost represents the cost incurred whenever a replenishment order is placed.

### Stockout Cost

Stockout cost represents the business impact associated with insufficient inventory to satisfy demand.

The exact cost parameters are based on documented assumptions because these costs are not directly provided by the Rossmann dataset.

---

## 10. Inventory Decisions

### 10.1 Safety Stock

Safety stock provides protection against uncertainty in demand.

A basic formulation is:

$$
SS=z\sigma_L
$$

where:

* $z$ = service-level factor
* $\sigma_L$ = demand uncertainty during lead time

### 10.2 Reorder Point

The reorder point determines when a replenishment order should be placed:

$$
ROP=\mu_L+SS
$$

where:

* $\mu_L$ = expected demand during lead time
* $SS$ = safety stock

### 10.3 Economic Order Quantity

EOQ provides a traditional baseline for determining order quantity:

$$
Q^*=\sqrt{\frac{2DS}{H}}
$$

where:

* $D$ = demand
* $S$ = ordering cost per order
* $H$ = holding cost per unit

EOQ is used as a baseline before applying optimization.

---

## 11. Optimization Method

The project uses **Differential Evolution (DE)** to optimize inventory decisions.

For each store, the optimization searches for suitable values of:

* **Order Quantity ($Q$)**
* **Reorder Point ($R$)**

The objective is to minimize the total inventory-related cost subject to operational constraints.

Conceptually:

$$
\min_{Q,R} Total\ Cost(Q,R)
$$

The optimized policy is then compared with the traditional EOQ/ROP-based inventory policy.

This creates the prescriptive analytics component of the project.

---

## 12. Business Objective

The primary business objective is:

> **Minimize total inventory-related cost while maintaining an acceptable level of product availability.**

The complete decision-making framework is:

$$
Historical\ Sales
\rightarrow
Demand\ Forecast
\rightarrow
Inventory\ Parameters
\rightarrow
Optimization
\rightarrow
Inventory\ Policy
\rightarrow
Business\ Cost
$$

Therefore, the project does not stop at predicting future sales. The forecast is used to support an actual operational decision.

---

## 13. Evaluation Metrics

### 13.1 Forecasting Metrics

The forecasting models are evaluated using multiple metrics.

#### Mean Absolute Error (MAE)

$$
MAE=
\frac{1}{n}
\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

MAE provides an interpretable measure of average prediction error.

#### Root Mean Squared Error (RMSE)

$$
RMSE=
\sqrt{
\frac{1}{n}
\sum_{i=1}^{n}
(y_i-\hat{y}_i)^2
}
$$

RMSE gives greater importance to larger forecasting errors.

#### Weighted Absolute Percentage Error (WAPE)

$$
WAPE=
\frac{
\sum |y_i-\hat{y}_i|
}{
\sum |y_i|
}
$$

WAPE is particularly useful for aggregate retail demand because it avoids some of the problems of MAPE when actual demand is zero or very small.

#### R² Score

R² is also used to evaluate how much of the variation in observed sales is explained by the forecasting model.

---

### 13.2 Inventory Metrics

Inventory policies are evaluated using:

* Total inventory cost
* Holding cost
* Ordering cost
* Stockout cost
* Average inventory
* Number of replenishment orders
* Service level / fill rate
* Stockout frequency

The key objective is not simply to minimize inventory, but to achieve a favorable **cost–service trade-off**.

---

## 14. Results

The optimized inventory policy was evaluated across the **1,115 Rossmann stores**.

The Differential Evolution-based inventory optimization produced an overall:

> **14.62% reduction in inventory cost compared with the traditional EOQ/ROP baseline.**

The forecasting stage achieved approximately:

| Metric                   |     Result |
| ------------------------ | ---------: |
| WAPE                     |  **8.14%** |
| R²                       |  **0.929** |
| Stores evaluated         |  **1,115** |
| Inventory cost reduction | **14.62%** |

These results demonstrate that improving the forecasting and inventory decision process can provide measurable business value beyond forecasting accuracy alone.

---

## 15. Success Criteria

The project is considered successful when it demonstrates value at both the **forecasting level** and the **inventory decision level**.

### Forecasting Success

The forecasting system should:

* Improve upon simple baseline forecasting methods.
* Capture temporal and seasonal demand patterns.
* Avoid data leakage through time-aware validation.
* Produce forecasts suitable for downstream inventory planning.

### Inventory Success

The inventory optimization should:

* Reduce inventory-related costs compared with the traditional baseline.
* Maintain an acceptable service level.
* Avoid excessive inventory.
* Avoid excessive replenishment orders.
* Provide a better cost–service trade-off.

The achieved result of **14.62% inventory-cost reduction** demonstrates improvement over the traditional EOQ/ROP inventory policy used as the baseline.

---

## 16. Assumptions

The following assumptions are used in the inventory optimization framework:

1. Historical sales are used as the primary proxy for customer demand.
2. Sales observations are available at a consistent daily frequency.
3. Historical demand contains useful information about future demand.
4. Only information available at the forecasting time is used for prediction.
5. Inventory is reviewed on a daily basis.
6. Lead time is defined using documented assumptions because supplier lead-time information is not directly available in the dataset.
7. Ordering, holding, and stockout costs are estimated because they are not provided directly by the dataset.
8. The target service level is treated as an operational parameter.
9. Inventory policies are evaluated using historical demand and simulation/backtesting.
10. Lower forecasting error is not assumed to automatically produce lower inventory cost.
11. Inventory cost and service-level results depend on the assumptions used for lead time and cost parameters.
12. The optimization results are therefore interpreted as a **decision-support simulation**, rather than as directly deployable procurement decisions for Rossmann.

---

## 17. Scope

### In Scope

The project covers:

* Retail sales data analysis
* Exploratory data analysis
* Demand pattern analysis
* Seasonality analysis
* Statistical forecasting
* Machine learning forecasting
* Time-series validation
* Temporal feature engineering
* Lag and rolling features
* Demand forecasting
* EOQ calculation
* Safety stock calculation
* Reorder point calculation
* Inventory cost modeling
* Differential Evolution optimization
* Inventory policy optimization
* Cost comparison
* Service-level analysis
* Store-level inventory optimization

### Out of Scope

The project does not focus on:

* Multi-echelon supply chain optimization
* Supplier selection
* Vehicle routing
* Transportation optimization
* Warehouse network design
* Dynamic pricing
* Reinforcement learning-based inventory control
* Production scheduling
* Real-time procurement systems
* Full causal inference of promotions
* Real-world supplier contracts and procurement constraints

These can be considered future extensions.

---

## 18. Project Goal

The final system connects **predictive analytics** with **prescriptive analytics**:

$$
\boxed{
Demand\ Forecasting
\rightarrow
Inventory\ Planning
\rightarrow
Optimization
\rightarrow
Business\ Decision
}
$$

The objective is not simply to predict future retail sales.

The objective is to use those predictions to determine **better inventory decisions**, balancing inventory cost and product availability under realistic operational assumptions.

This project therefore demonstrates an end-to-end transition from:

> **"What will demand be?"**

to:

> **"Given the expected demand, what should we do?"**
