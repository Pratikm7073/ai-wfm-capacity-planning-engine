"""
============================================================
AI-ENHANCED WFM DEMAND FORECASTING
Personal project by Pratik More
------------------------------------------------------------
What this does:
  Trains a machine learning model to predict daily contact
  volume, then compares its accuracy against a simple
  traditional forecast (day-of-week average).
  This demonstrates AI-driven forecasting vs traditional WFM.

How to run:
  1. pip install pandas scikit-learn matplotlib
  2. Put wfm_historical_daily.csv in the same folder
  3. python wfm_ai_forecast.py
============================================================
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_absolute_percentage_error
import matplotlib.pyplot as plt

# ---------- 1. LOAD DATA ----------
df = pd.read_csv("wfm_historical_daily.csv")
df["date"] = pd.to_datetime(df["date"])

# Focus on one site + channel to forecast (you can change these)
SITE = "London"
CHANNEL = "Voice"
data = df[(df["site"] == SITE) & (df["channel"] == CHANNEL)].copy()
data = data.sort_values("date").reset_index(drop=True)

print(f"Forecasting {CHANNEL} volume for {SITE}")
print(f"History: {len(data)} days from {data['date'].min().date()} to {data['date'].max().date()}\n")

# ---------- 2. FEATURE ENGINEERING ----------
# We turn the date into numbers the model can learn from.
data["day_of_week_num"] = data["date"].dt.dayofweek      # 0=Mon ... 6=Sun
data["month"]           = data["date"].dt.month
data["day_of_month"]    = data["date"].dt.day
data["week_of_year"]    = data["date"].dt.isocalendar().week.astype(int)
data["is_weekend"]      = (data["day_of_week_num"] >= 5).astype(int)
data["day_index"]       = range(len(data))               # captures long-term trend
# Lag feature: yesterday's volume (very predictive in real WFM)
data["volume_lag_1"]    = data["total_contacts"].shift(1)
data["volume_lag_7"]    = data["total_contacts"].shift(7) # same day last week
data = data.dropna().reset_index(drop=True)

features = ["day_of_week_num","month","day_of_month","week_of_year",
            "is_weekend","day_index","volume_lag_1","volume_lag_7"]
target = "total_contacts"

# ---------- 3. TRAIN / TEST SPLIT ----------
# Train on the first ~11 months, test on the last ~30 days (like forecasting the future)
split = len(data) - 30
train, test = data.iloc[:split], data.iloc[split:]

X_train, y_train = train[features], train[target]
X_test,  y_test  = test[features],  test[target]

# ---------- 4. THE AI MODEL ----------
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)
ai_predictions = model.predict(X_test)

# ---------- 5. THE TRADITIONAL FORECAST (to beat) ----------
# Classic WFM method: average volume per day-of-week from history
dow_avg = train.groupby("day_of_week_num")[target].mean()
traditional_predictions = test["day_of_week_num"].map(dow_avg).values

# ---------- 6. COMPARE ACCURACY ----------
ai_mape  = mean_absolute_percentage_error(y_test, ai_predictions) * 100
trad_mape = mean_absolute_percentage_error(y_test, traditional_predictions) * 100
ai_mae   = mean_absolute_error(y_test, ai_predictions)
trad_mae = mean_absolute_error(y_test, traditional_predictions)

print("=" * 50)
print("FORECAST ACCURACY COMPARISON (last 30 days)")
print("=" * 50)
print(f"Traditional (day-of-week avg):  MAPE {trad_mape:5.1f}%   MAE {trad_mae:6.0f}")
print(f"AI model (Random Forest):       MAPE {ai_mape:5.1f}%   MAE {ai_mae:6.0f}")
improvement = trad_mape - ai_mape
print(f"\nAI improved forecast accuracy by {improvement:.1f} percentage points")
print("=" * 50)

# ---------- 7. FEATURE IMPORTANCE (what drives demand) ----------
importance = pd.Series(model.feature_importances_, index=features).sort_values(ascending=False)
print("\nWhat the AI learned drives volume (most -> least important):")
for feat, imp in importance.items():
    print(f"  {feat:18s} {imp*100:4.1f}%")

# ---------- 8. CHART ----------
plt.figure(figsize=(12,5))
plt.plot(test["date"], y_test.values, label="Actual", linewidth=2, color="black")
plt.plot(test["date"], ai_predictions, label=f"AI Forecast (MAPE {ai_mape:.1f}%)", linestyle="--", color="#FE2C55")
plt.plot(test["date"], traditional_predictions, label=f"Traditional (MAPE {trad_mape:.1f}%)", linestyle=":", color="#0066CC")
plt.title(f"AI vs Traditional Forecast — {CHANNEL}, {SITE}")
plt.xlabel("Date"); plt.ylabel("Contact Volume")
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig("ai_forecast_comparison.png", dpi=150)
print("\nChart saved as ai_forecast_comparison.png")
print("Use this chart in your portfolio and interview!")
