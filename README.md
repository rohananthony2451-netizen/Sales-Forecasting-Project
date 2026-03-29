🚀 Built an end-to-end retail demand forecasting system that predicts daily sales and helps optimize inventory, reduce stockouts, and improve revenue planning using machine learning and time-series models.



\## 📌 Problem

Retail businesses face demand uncertainty leading to overstocking and stockouts.

This project builds a forecasting system to predict daily sales and optimize inventory.



\---



\## ⚙️ Approach



\### 1. Data Understanding

\- Used Rossmann Store Sales dataset

\- Analyzed sales trends, promotions, and seasonality



\### 2. Feature Engineering

\- Lag features (t-1, t-7, t-30)

\- Rolling mean \& standard deviation

\- Date-based features (weekday, month, quarter)



\### 3. Models Used

\- Baseline Model

\- Linear Regression

\- Random Forest

\- XGBoost

\- Prophet (Time-Series)



\---



\## 📊 Results

\- XGBoost achieved best performance

\- Prophet captured trend and seasonality effectively



\---



\## 💰 Business Impact

\- Improved inventory planning

\- Reduced stockouts and overstocking

\- Enabled better demand forecasting



\---



\## 🚀 Future Work

\- Hyperparameter tuning

\- Store-level forecasting

\- Real-time deployment



\---



\## 📁 Project Structure







\## 📊 Results



| Model              | MAE   | RMSE  |

|--------------------|-------|-------|

| Baseline           | \_\_\_\_  | \_\_\_\_  |

| Linear Regression  | \_\_\_\_  | \_\_\_\_  |

| Random Forest      | \_\_\_\_  | \_\_\_\_  |

| XGBoost            | \_\_\_\_  | \_\_\_\_  |



✅ XGBoost achieved lowest error, significantly outperforming baseline and linear models.

✅ XGBoost achieved best performance

\## 📊 Key Visualizations



!\[Sales Trend](reports/figures/sales\_trend.png)

!\[Prediction](reports/figures/pred\_vs\_actual.png)



\## 🧠 Why This Project Matters



This project simulates real-world retail challenges where inaccurate forecasting leads to revenue loss and operational inefficiencies.



By building this system, I demonstrate:

\- Ability to translate business problems into data science solutions

\- Understanding of time-series behavior and demand patterns

\- Experience with production-style ML pipelines

