# AI-Enhanced WFM Capacity Planning Engine

**Built by Pratik More** | Workforce Planning & Resource Analyst  
Portfolio: [pratikm7073.github.io](https://pratikm7073.github.io) | [LinkedIn](https://linkedin.com/in/pratik-more-969749249)

---

## What This Project Does

An end-to-end Workforce Management capacity planning engine built to demonstrate forecasting, capacity modelling, and AI-driven demand prediction across a multi-channel, multi-site contact centre operation.

Built in three layers:

| Layer | Tool | What it does |
|---|---|---|
| Data & Forecasting | Python + scikit-learn | Machine learning demand forecast |
| Capacity Modelling | Excel | Erlang C FTE calculation |
| Visualisation | Power BI + HTML | Interactive dashboards |

---

## The Data

**12 months of simulated WFM data** — 4,380 rows across:
- 4 UK sites: Leeds, Birmingham, London, Bournemouth
- 3 channels: Voice, Chat, Email
- Built-in patterns: January renewal peak, Monday demand spike, 5 storm/claims event days, chatbot deflection growing from 20% to 40% across the year

---

## The AI Forecast (Python)

**File:** `wfm_ai_forecast.py`

A Random Forest model trained on engineered time and lag features to predict daily contact volume, benchmarked against the traditional day-of-week-average method.

### Results (London Voice, 30-day held-out test)

| Method | MAPE (lower = better) |
|---|---|
| Traditional (day-of-week average) | ~15.5% |
| AI Model (Random Forest) | ~4.6% |
| **Improvement** | **~11 percentage points** |

![AI vs Traditional Forecast](ai_forecast_comparison.png)

### How the model works

1. **Feature engineering** — converts dates into learnable signals: day of week, month, is-weekend flag, trend index, and lag features (yesterday's volume and same-day last week)
2. **Training** — learns patterns from the first 11 months of history
3. **Testing** — forecasts the final 30 days it has never seen
4. **Benchmarking** — compares accuracy (MAPE) against the traditional method

**Key finding:** Same-day-last-week volume was the strongest predictor, followed by day of week — which matches operational reality.

### How to run it

```bash
pip install pandas scikit-learn matplotlib
python wfm_ai_forecast.py
```

---

## Interactive HTML Dashboard

**File:** `WFM_Dashboard.html`

A self-contained interactive dashboard with four tabbed pages, built in raw SVG and vanilla JavaScript — no external libraries, runs offline in any browser.

**Live link:** [Click to explore the dashboard](https://pratikm7073.github.io/WFM_Dashboard.html)

### Pages

- **Executive Summary** — 4 KPI cards, monthly demand trend, demand by site
- **Channels & Digital** — channel split, chatbot deflection trend with Voice/Chat/Email filter
- **Demand Patterns** — day-of-week shape, workload hours by channel
- **AI Forecast** — AI vs traditional comparison, +10.9pt improvement, feature importance

---

## Capacity Modelling (Excel)

Erlang C model built in Excel that converts forecast volume into FTE requirements, incorporating:
- AHT by channel (Voice: ~330s, Chat: ~260s, Email: ~490s)
- Service level targets (80% in 20 seconds for voice)
- Shrinkage adjustment to gross-up net agents to total FTE required
- Scenario modelling: chatbot deflection, volume spikes, new market launches

---

## Files in This Repo

| File | Description |
|---|---|
| `wfm_ai_forecast.py` | Python AI forecasting script |
| `wfm_historical_daily.csv` | 4,380-row daily dataset (12 months, 4 sites, 3 channels) |
| `wfm_monthly_summary.csv` | Monthly aggregated dataset |
| `WFM_Dashboard.html` | Self-contained interactive HTML dashboard |
| `ai_forecast_comparison.png` | AI vs traditional forecast comparison chart |
| `README.md` | This file |

---

## Skills Demonstrated

`Python` `scikit-learn` `pandas` `Feature Engineering` `Random Forest` `MAPE` `Power BI` `DAX` `Excel` `Erlang C` `SVG` `JavaScript` `Workforce Management` `Demand Forecasting` `Capacity Planning` `Scenario Modelling`

---

## About This Project

Built as a personal project to develop hands-on AI forecasting and capacity modelling capability directly applicable to modern Resource Planning and WFM Analyst roles. The project covers the full planning lifecycle: data, forecasting, capacity modelling, scenario analysis, and stakeholder-ready visualisation.

> *"I built this to demonstrate that I understand both the operational side of workforce planning and the analytical techniques that are shaping its future — particularly AI-driven demand forecasting."*
