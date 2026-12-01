# Results

## 1. Overview

The project was evaluated at two levels:

1. **Demand Forecasting Performance**
2. **Inventory Optimization Performance**

The forecasting stage evaluates how accurately future retail sales can be predicted, while the inventory stage evaluates whether those forecasts can be translated into better replenishment decisions.

The overall results demonstrate improvement from both a predictive and prescriptive analytics perspective.

---

# 2. Dataset

The analysis uses the Rossmann Store Sales dataset containing historical daily sales for:

* **1,115 stores**
* Daily store-level observations
* Promotion information
* Holiday information
* Customer counts
* Store characteristics

The forecasting unit is:

$$
Store \times Day
$$

Daily sales are used as the demand proxy for inventory planning.

---

# 3. Statistical Forecasting Results

Statistical forecasting methods were first evaluated to establish meaningful baselines.

The evaluated approaches include:

* Naive forecasting
* Exponential smoothing / Holt-Winters
* ARIMA
* SARIMA
* SARIMAX

The statistical models provide a reference point for evaluating the value of machine learning.

In particular, simple statistical models can provide strong baselines for retail demand, demonstrating why model complexity should be justified through measurable forecasting improvement.

---

# 4. Machine Learning Results

Machine learning models were evaluated using temporal features, business variables, lagged demand, and rolling statistics.

The evaluated models include:

| Model             | Approach          |
| ----------------- | ----------------- |
| Linear Regression | Linear baseline   |
| Random Forest     | Tree ensemble     |
| XGBoost           | Gradient boosting |
| LightGBM          | Gradient boosting |

The machine learning models were compared using:

* MAE
* RMSE
* WAPE
* R²

The final selected forecasting model achieved approximately:

| Metric |    Result |
| ------ | --------: |
| WAPE   | **8.14%** |
| R²     | **0.929** |

A WAPE of approximately **8.14%** indicates that the aggregate absolute forecasting error is relatively small compared with total observed demand.

An R² of approximately **0.929** indicates that the model explains about **92.9% of the variation** in the evaluated sales data.

---

# 5. Forecasting Interpretation

The forecasting results demonstrate that machine learning can effectively capture retail demand patterns when historical demand is combined with temporal and business features.

Important information comes from:

* Recent historical sales
* Weekly demand patterns
* Calendar variables
* Promotions
* Holiday effects
* Rolling demand behavior

However, forecasting accuracy is not treated as the final objective of the project.

The more important question is:

> **Can improved demand information lead to better inventory decisions?**

This motivates the second stage of the project.

---

# 6. Inventory Optimization Results

The inventory optimization stage compares a traditional EOQ/ROP-based inventory policy against a policy optimized using **Differential Evolution**.

For each store, the optimization searches for suitable values of:

* Order Quantity ($Q$)
* Reorder Point ($R$)

The objective is to minimize the total inventory-related cost.

The evaluation covers:

> **1,115 stores**

---

# 7. Baseline vs Optimized Policy

The traditional policy uses EOQ and ROP calculations as the baseline.

The optimized policy uses Differential Evolution to search for improved $Q$ and $R$ values.

The comparison focuses on:

* Total inventory cost
* Holding cost
* Ordering cost
* Stockout-related cost
* Fill rate / service level
* Replenishment behavior

The optimization produced an overall:

## **14.62% reduction in inventory cost**

compared with the traditional EOQ/ROP baseline.

This demonstrates that the optimization stage provides measurable value beyond simply calculating a traditional EOQ.

---

# 8. Overall Results

| Component                |                     Result |
| ------------------------ | -------------------------: |
| Stores evaluated         |                  **1,115** |
| Forecast WAPE            |                  **8.14%** |
| Forecast R²              |                  **0.929** |
| Inventory baseline       |  **Traditional EOQ / ROP** |
| Optimization algorithm   | **Differential Evolution** |
| Optimization variables   |                   **Q, R** |
| Inventory cost reduction |                 **14.62%** |

---

# 9. Forecasting to Decision-Making

The main contribution of the project is the connection between forecasting and inventory optimization.

A conventional forecasting project might stop at:

$$
Historical\ Sales
\rightarrow
Demand\ Forecast
$$

This project continues the pipeline:

$$
Historical\ Sales
\rightarrow
Demand\ Forecast
\rightarrow
Inventory\ Policy
\rightarrow
Optimization
\rightarrow
Business\ Cost
$$

Therefore, forecasting performance is evaluated not only as a statistical problem but also as an input to a downstream operational decision.

---

# 10. Key Findings

### Finding 1 — Forecasting provides useful demand information

The final forecasting model achieved:

* **8.14% WAPE**
* **0.929 R²**

indicating strong predictive performance on the evaluated data.

### Finding 2 — Traditional inventory formulas provide a useful baseline

EOQ, safety stock, and ROP provide an interpretable starting point for inventory planning.

However, analytical formulas do not necessarily provide the best solution when multiple inventory costs and operational constraints are considered simultaneously.

### Finding 3 — Optimization improves the inventory policy

Differential Evolution was able to search directly over the inventory decision variables $Q$ and $R$.

The optimized policy achieved an overall:

> **14.62% inventory-cost reduction**

relative to the traditional EOQ/ROP baseline.

### Finding 4 — Forecasting and optimization solve different problems

Forecasting answers:

> **How much demand is expected?**

Optimization answers:

> **What inventory decision should be made given that demand?**

Combining both creates a more complete decision-support system.

---

# 11. Business Interpretation

The results demonstrate the value of moving from **predictive analytics to prescriptive analytics**.

The forecasting component provides information about future demand.

The inventory optimization component then uses this information to determine better replenishment parameters.

The resulting framework can be represented as:

$$
\boxed{
Prediction
\rightarrow
Decision
\rightarrow
Cost\ Improvement
}
$$

The **14.62% reduction in inventory cost** shows that the optimization stage can produce a meaningful business impact compared with relying directly on traditional EOQ/ROP calculations.

---

# 12. Limitations

The results should be interpreted within the assumptions of the project.

### Dataset limitations

The Rossmann dataset does not directly provide:

* Actual inventory levels
* Supplier lead times
* Ordering costs
* Holding costs
* Stockout costs
* Lost-sales records

Therefore, inventory-related parameters must be estimated or assumed.

### Demand proxy

Daily sales are used as a proxy for demand.

Actual customer demand may differ from observed sales when products are unavailable.

### Inventory simulation assumptions

The reported inventory-cost improvement is based on the defined inventory cost model and assumptions.

It should therefore be interpreted as a **simulation-based decision-support result**, rather than a directly measured real-world procurement saving.

### Forecasting limitations

Forecasting performance can vary by store because individual stores have different demand patterns, promotional behavior, and levels of variability.

---

# 13. Final Outcome

The project successfully connects retail demand forecasting with inventory optimization.

The key outcomes are:

$$
\boxed{
WAPE \approx 8.14%
}
$$

$$
\boxed{
R^2 \approx 0.929
}
$$

and:

$$
\boxed{
14.62%
\ Inventory\ Cost\ Reduction
}
$$

across **1,115 stores** relative to the traditional EOQ/ROP baseline.

The overall result demonstrates an end-to-end data science workflow:

```text
Historical Retail Data
        ↓
Demand Forecasting
        ↓
Forecasted Demand
        ↓
EOQ / Safety Stock / ROP
        ↓
Differential Evolution
        ↓
Optimized Inventory Policy
        ↓
Lower Inventory Cost
```

The central objective of the project is therefore achieved:

> **Use data-driven demand forecasts to make better inventory decisions and improve the cost–service trade-off.**
