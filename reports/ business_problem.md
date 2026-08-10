# Business Problem

## 1. Business Context

Retail businesses need to maintain sufficient inventory to meet customer demand while avoiding excessive inventory costs. Poor inventory decisions can result in two major problems: **overstocking** and **stockouts**.

Overstocking increases holding and storage costs and ties up working capital. On the other hand, insufficient inventory can lead to stockouts, lost sales, and reduced customer satisfaction.

Demand forecasting can help estimate future product demand, but forecasts are inherently uncertain. Therefore, an effective inventory management system should not only predict future demand but also account for demand uncertainty when making replenishment decisions.

This project focuses on developing an end-to-end system that combines **demand forecasting, uncertainty estimation, inventory management, and optimization** to support data-driven replenishment decisions.

---

## 2. Problem Statement

The objective of this project is to develop a **Retail Demand Forecasting and Inventory Optimization system** that predicts future product demand using historical sales and available contextual information, and then converts these forecasts into inventory replenishment decisions.

The system will address two connected problems:

1. **Demand Forecasting:** Predict future demand for individual products using statistical and machine learning methods.
2. **Inventory Optimization:** Determine appropriate inventory levels and replenishment decisions while balancing inventory costs and customer service requirements.

The overall goal is to minimize inventory-related costs while maintaining a predefined level of product availability.

---

## 3. Forecasting Problem

The forecasting component aims to predict future demand based on historical demand patterns and relevant explanatory variables.

Given historical observations:

$$D_{t-k}, D_{t-k+1}, \ldots, D_t$$

the system will estimate future demand:

$$\hat{D}_{t+1}, \hat{D}_{t+2}, \ldots, \hat{D}_{t+h}$$

where:

* ($D_t$) is the observed demand at time (t)
* ($\hat{D}_t$) is the predicted demand
* (h) is the forecast horizon

The project will compare simple statistical forecasting methods with machine learning models. The statistical models will provide strong baselines, while models such as XGBoost will be evaluated for their ability to capture nonlinear relationships between historical demand, seasonality, calendar variables, and other available business features.

---

## 4. Inventory Optimization Problem

Forecasted demand alone is not sufficient for making inventory decisions because actual demand can differ from the forecast.

The inventory optimization component will use the demand forecast and its associated uncertainty to determine appropriate replenishment policies.

The system will determine:

* Required safety stock
* Reorder point
* Order quantity
* Replenishment timing

The inventory policy will aim to minimize the combined cost of:

$$
Total\ Cost =
Holding\ Cost +
Ordering\ Cost +
Stockout\ Cost
$$

while satisfying a target customer service level.

This creates a **predictive + prescriptive analytics** system, where forecasting predicts future demand and optimization determines the appropriate business action.

---

## 5. Forecasting Unit

The primary forecasting unit will be **product/SKU-level demand over time**.

Where the selected dataset provides sufficient information, the forecasting granularity may be extended to:

$$
Store \times SKU \times Time
$$

The final forecasting unit will be determined based on the structure and quality of the selected dataset.

The initial implementation will focus on daily demand because daily forecasting provides a natural connection between demand prediction and inventory replenishment decisions.

---

## 6. Forecast Horizon

The primary forecast horizon will initially be **7 days ahead**.

The forecasting problem can therefore be represented as:

$$\hat{D}_{t+1:t+7}$$

A 7-day horizon provides a practical basis for inventory planning and allows the system to incorporate short-term demand patterns such as weekly seasonality.

If the selected dataset supports it, additional forecast horizons such as 14 or 28 days may be evaluated as an extension.

---

## 7. Inventory Decisions

The inventory optimization component will make the following key decisions:

### Safety Stock

Safety stock will be used to protect against demand uncertainty and reduce the probability of stockouts.

A basic formulation is:

$$ SS = z\sigma_L $$

where:

* ($z$) is the service-level factor
* ($\sigma_L$) is the estimated demand uncertainty during the relevant lead time

### Reorder Point

The reorder point determines when replenishment should be triggered:

$$ ROP = \mu_L + SS $$ 

where:

* ($\mu_L$) is expected demand during lead time
* ($SS$) is safety stock

### Order Quantity

The initial order quantity will be estimated using the Economic Order Quantity (EOQ) model:

$$ Q^* = \sqrt{\frac{2DS}{H}} $$ 

where:

* (D) is annual demand
* (S) is ordering cost
* (H) is annual holding cost

The project will subsequently evaluate whether an optimization-based replenishment policy can improve upon this baseline.

---

## 8. Business Objective

The primary business objective is:

> **Minimize total inventory-related costs while maintaining a target customer service level.**

The total cost will consider:

* Inventory holding costs
* Ordering/replenishment costs
* Stockout costs

The project will therefore evaluate not only forecasting accuracy but also the effect of forecasting and inventory policies on business outcomes.

The overall decision-making framework is:

$$ 
Historical\ Demand
\rightarrow
Forecast
\rightarrow
Demand\ Uncertainty
\rightarrow
Inventory\ Policy
\rightarrow
Simulation
\rightarrow
Business\ Cost
$$ 

---

## 9. Evaluation Metrics

### Forecasting Metrics

The forecasting models will be evaluated using multiple metrics.

#### Mean Absolute Error (MAE)

$$ 
MAE =
\frac{1}{n}
\sum_{i=1}^{n}
|y_i-\hat{y}_i|
$$

MAE provides an easily interpretable measure of average prediction error.

#### Root Mean Squared Error (RMSE)

$$
RMSE =
\sqrt{
\frac{1}{n}
\sum_{i=1}^{n}
(y_i-\hat{y}_i)^2
}
$$

RMSE penalizes larger forecasting errors more heavily than MAE.

#### Weighted Absolute Percentage Error (WAPE)

$$
WAPE =
\frac{
\sum |y_i-\hat{y}_i|
}{
\sum |y_i|
}
$$

WAPE will be considered particularly useful for evaluating aggregate retail demand while avoiding some of the problems associated with MAPE when actual demand is zero or very small.

### Inventory Metrics

The inventory policies will be evaluated using:

* Total inventory cost
* Holding cost
* Ordering cost
* Stockout cost
* Stockout rate
* Service level
* Average inventory
* Number of replenishment orders

---

## 10. Success Criteria

The project will be considered successful if it demonstrates improvement at both the **forecasting level** and the **business decision level**.

### Forecasting Success

The selected machine learning model should demonstrate improved forecasting performance compared with simple baseline methods such as:

* Naive forecasting
* Moving average
* Exponential smoothing
* Holt-Winters

Performance will be evaluated using time-series validation and metrics such as MAE, RMSE, and WAPE.

### Inventory Success

The resulting inventory policy should demonstrate a favorable trade-off between inventory cost and customer service.

The optimized policy should aim to:

* Reduce total inventory-related cost
* Reduce unnecessary inventory
* Maintain the target service level
* Reduce stockout frequency
* Avoid excessive replenishment orders

The project will not assume a specific percentage improvement in advance. Improvements will be determined experimentally using the selected dataset and simulation results.

---

## 11. Assumptions

The following assumptions will be established initially and refined after dataset selection:

1. Historical sales are used as the primary proxy for observed demand.
2. Demand observations are available at a consistent time frequency.
3. Past demand contains useful information about future demand.
4. Forecasting will be performed using only information available at the forecasting time to avoid data leakage.
5. Inventory is reviewed periodically, initially on a daily basis.
6. Lead time will either be obtained from the dataset or defined using a documented assumption when it is unavailable.
7. Ordering, holding, and stockout costs may need to be estimated when they are not provided by the dataset.
8. Target service level will be treated as a business parameter and evaluated through scenario analysis.
9. Inventory policies will be evaluated through historical backtesting or simulation rather than assuming that a lower forecast error automatically produces lower inventory costs.
10. All cost and operational assumptions will be explicitly documented and tested through sensitivity or scenario analysis.

---

## 12. Scope

### In Scope

The project will cover:

* Retail demand data analysis
* Exploratory data analysis
* Demand pattern and seasonality analysis
* Statistical forecasting baselines
* Machine learning-based demand forecasting
* Time-series cross-validation
* Forecast uncertainty estimation
* Safety stock calculation
* Reorder point calculation
* Economic Order Quantity
* Inventory policy optimization
* Inventory simulation
* Cost and service-level analysis
* Scenario analysis
* Model explainability using SHAP
* Interactive visualization using Streamlit

### Out of Scope

The initial project will not focus on:

* Multi-echelon supply chain optimization
* Supplier selection
* Vehicle routing and transportation optimization
* Warehouse network design
* Dynamic pricing
* Reinforcement learning-based inventory control
* Full causal inference of promotions and pricing
* Real-time production or procurement scheduling

These areas may be considered future extensions if the core forecasting and inventory optimization pipeline is successfully implemented.

---

## Project Goal

The final system will connect **predictive analytics** with **prescriptive analytics**:

$$
\boxed{
Demand\ Forecasting
\rightarrow
Uncertainty\ Estimation
\rightarrow
Inventory\ Optimization
\rightarrow
Simulation
\rightarrow
Business\ Decision
}
$$

The objective is not simply to predict future sales, but to use those predictions to make better inventory decisions under uncertainty and operational constraints.
