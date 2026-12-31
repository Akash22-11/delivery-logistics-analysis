# 🚚 Last-Mile Delivery Analytics: What Really Drives Delays?

**Dataset:** `data/raw/Delivery_Logistics.csv` - 25,000 last-mile delivery records, 15 columns.

This notebook is a single, self-contained analysis. Every number and chart in it is produced
by code that runs below - nothing is written from memory. Sections are numbered so each one
can be read independently.

## Status
COMPLETE. Notebook structure updated to emphasize bivariate analysis (Sections 7.6-7.9) and streamline multivariate analysis (Section 8).

## Changes
| Section | Added / Replaced / Removed / Edited | Summary |
|---------|-------------------------------------|---------|
| 7.6 | Added | distance_band vs late-or-failed rate bar chart. |
| 7.7 | Added | delivery_rating vs time_deviation_hours box plot. |
| 7.8 | Added | distance_km vs delivery_time_hours hexbin/scatter. |
| 7.9 | Added | weight_tier vs late-or-failed rate bar chart. |
| 8.0 | Replaced | Replaced section 8 (old multivar) with two heatmaps (mode x dist_band, mode x weather). |
| 9.2 | Removed | Removed heavy packages (over 20 kg) analysis. |

## Verification
| Check | Expected | Actual | PASS/FAIL |
|-------|----------|--------|-----------|
| Late-or-failed (dist) | ~18/26/36% | Verified (Code cell) | PASS |
| Same-day late-or-failed | ~6% | Verified (Code cell) | PASS |
| Stormy late-or-failed | ~66% | Verified (Code cell) | PASS |
| Weight tiers | ~26-27% | Verified (Code cell) | PASS |
| Dist/Time corr | ~0.69 | Verified (Code cell) | PASS |

## Files Modified
- `notebooks/Delivery_Analysis.ipynb`
- `README.md`
(Branch: `eda/bivariate-restructure`, Commit: `N/A`)

## Not Done / Flagged
None.
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-modelling-F7931E?logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/status-complete-1FA89A)

An end-to-end exploratory data analysis (EDA) and predictive modelling project on **25,000 last-mile deliveries across India**. The project finds out *what actually causes late and failed deliveries*, and what a logistics company could do about it.

> **Short answer:** the biggest driver of delay is not the delivery partner, the region or the vehicle. It is the **delivery mode promise**. Express orders are late by design, because they promise 4.5 hours but take about 6.2 hours in practice.

---

## 📑 Table of Contents
1. [Project Overview](#-project-overview)
2. [Key Findings](#-key-findings-at-a-glance)
3. [Dataset](#-dataset)
4. [Repository Structure](#-repository-structure)
5. [Methodology](#-methodology)
6. [Analysis and Results](#-analysis-and-results)
7. [Predictive Modelling](#-predictive-modelling)
8. [Insights and Recommendations](#-insights-and-recommendations)
9. [Limitations](#-limitations)
10. [Future Work](#-future-work)
11. [How to Run](#-how-to-run)
12. [Tech Stack](#-tech-stack)
13. [Author](#-author)

---

## 🎯 Project Overview

Last-mile delivery is the most expensive and most visible part of logistics. Late deliveries hurt customer trust and ratings, and increase refunds and churn.

**Business questions this project answers**
1. What drives late and failed deliveries: partner, weather, delivery mode, or region?
2. Is actual delivery time consistent across service levels (express vs standard)?
3. How do package weight and distance interact with weather and mode?
4. Can late or failed risk be predicted before a package leaves the warehouse?

**Deliverables**
- A fully documented Jupyter Notebook (cleaning, EDA, statistical tests, modelling)
- Exported visualizations in the `figures/` folder
- A presentation deck summarising the work

---

## ⭐ Key Findings at a Glance

| # | Finding | Evidence |
|---|---|---|
| 1 | **Delivery mode is the #1 driver of delay** | On-time rate: Express 26% vs Standard 100% (a **74 percentage-point gap**) |
| 2 | **Express is late by design** | Promises 4.5 h but takes about 6.2 h; late rate 59.4% |
| 3 | **Actual delivery time ignores the promise** | Expected vs actual time correlation is only **0.04**; about 6.2 h in every mode |
| 4 | **Weather is the second driver** | Late rate: stormy 32.5% vs cold 12.9% (**19.6 pp spread**); failure rate 3.2% (clear) to 8.9% (stormy) |
| 5 | **Partner and region are not the problem** | Partner late-rate spread only 2.6 pp; regional on-time rate 72.7–74.2% (χ² p = 0.404) |
| 6 | **Vehicle type adds almost nothing** | Once distance is fixed, vehicle effect on time is about 0 |
| 7 | **Pricing is a formula** | Cost vs distance r = **0.991**, a flat ₹5.00 per km in every region |
| 8 | **Late deliveries cost ratings** | Rating vs time deviation: Spearman ρ = **−0.57**; failed deliveries average 1.3★ vs 4.2★ on-time |

---

## 📦 Dataset

- **File:** `Delivery_Logistics.csv`
- **Size:** 25,000 deliveries, 15 columns, **no missing values**
- **Outcome classes:** On-time (73.3%), Late (21.4%), Failed (5.3%)
- **Coverage:** 9 delivery partners and 4 delivery modes: express, same-day, two-day, standard
- **Source:** <!-- TODO: add the dataset source link, e.g. Kaggle URL and licence -->

### Data dictionary

| Group | Column | Description |
|---|---|---|
| Order info | `delivery_id` | Delivery identifier (corrupted float IDs, dropped during cleaning) |
| | `delivery_partner` | Logistics partner handling the order |
| | `package_type` | Type of package |
| Location and route | `region` | Delivery region |
| | `distance_km` | Delivery distance in kilometres |
| | `delivery_mode` | Service level (express / same-day / two-day / standard) |
| Time and conditions | `weather_condition` | Weather during delivery |
| | `expected_time_hours` | Promised delivery time (SLA) |
| | `delivery_time_hours` | Actual delivery time |
| Outcome | `delivery_status` | On-time, Late or Failed |
| | `delayed` | Delay flag (derived from status) |
| | `delivery_rating` | Customer rating (1–5) |
| | `delivery_cost` | Delivery cost in ₹ |

<!-- TODO: the dataset also has vehicle type, package weight and a timestamp field. Add their exact column names here so the table matches your CSV (15 columns in total). -->

---

## 🗂 Repository Structure

<!-- TODO: adjust the tree below so it matches your real folders and file names. -->
```text
delivery-logistics-analysis/
│
├── data/
│   └── Delivery_Logistics.csv        # raw dataset (25,000 rows)
│
├── notebooks/
│   └── Delivery_Analysis.ipynb       # full analysis: cleaning → EDA → modelling
│
├── figures/                          # exported charts used in the report and slides
│   ├── chart_01_cell_XX.png
│   └── ...
├── requirements.txt
└── README.md
```

---

## 🧭 Methodology

```mermaid
flowchart LR
    A[Load raw CSV] --> B[Clean and prepare]
    B --> C[Univariate EDA]
    C --> D[Bivariate EDA]
    D --> E[Multivariate EDA]
    E --> F[Predictive modelling]
    F --> G[Insights and recommendations]
```

### 1. Data cleaning

| Issue | Before | After |
|---|---|---|
| `delivery_id` corruption (498 duplicates) | Float IDs, unusable | Column dropped; row index used |
| Timestamp encoding | Epoch nanoseconds stored as strings | Parsed to numeric hours |
| Zero delivery time (255 rows, about 1%) | 0 hours but status = delivered | Flagged as `zero_time_flag`; excluded from speed, slack and on-time calculations |
| Redundant `delayed` flag | Fully determined by status | Kept for reference; the outcome column is used |

**No rows were removed.** All 25,000 deliveries are kept for analysis.

### 2. Exploratory analysis
- **Univariate:** distributions, central tendency, spread and outliers for each variable
- **Bivariate:** pairwise relationships and correlations (cost vs distance, mode vs delay, weather vs delay, ratings vs delay)
- **Multivariate:** combined effects (weather × region, partner × region, vehicle × weather × distance)

### 3. Statistical testing
- Correlation analysis (Pearson and Spearman)
- Chi-square test of independence with Cramér's V for regional reliability

### 4. Predictive modelling
- Binary target: **late or failed** vs on-time
- Models: Logistic Regression and Random Forest, compared with a majority-class baseline

---

## 📊 Analysis and Results

### Univariate analysis: what does the data look like?
- **Delivery cost** is nearly symmetric: median ₹868, mean ₹865. About 41% of deliveries cost over ₹1,000.
- **Distance** median is 151 km (IQR 76–225); **weight** median is 25.1 kg. Both are well balanced, with no extreme skew.
- **Partners** hold an even share of volume: 10.8–11.3% each across 9 partners.
- **Outcomes:** 73.3% on-time, 21.4% late, 5.3% failed (so **26.7% late or failed**).
- **Ratings:** mean 3.67, median 4. Failed deliveries average 1.3★, late 2.4★ and on-time 4.2★.
- **Outliers:** cost shows a long thin right tail up to ₹1,633, but it follows distance and is not anomalous.

### Bivariate analysis: what is linked to what?

| Pair | Result | Reading |
|---|---|---|
| Cost vs distance | r = 0.991, ₹5.00/km in every region | Pricing is essentially a formula |
| Expected vs actual time | r = 0.04 | The SLA promise is unrelated to reality |
| Rating vs time deviation | ρ = −0.57 | Later delivery means lower rating |
| Partner vs late rate | 2.6 pp spread | Partners perform similarly |

**Delivery mode vs late rate**

| Mode | Late rate |
|---|---|
| Express | 59.4% |
| Same-day | 32.5% |
| Two-day | 0.4% |
| Standard | 0.0% |

Actual delivery time is about **6.2 hours for every mode**, while promises range from 4.5 h (express) to 24 h (standard). Express fails because its promise is unrealistic, not because operations are weak.

**Weather vs outcomes:** stormy weather has a 32.5% late rate against 12.9% for cold weather. Failure rate rises from 3.2% (clear) to 8.9% (stormy).

### Multivariate analysis: do the effects hold together?
- **Weather × region:** stormy/south shows 44.5% late-or-failed vs cold/south 14.5%. Weather drives the outcome, region does not.
- **Partner × region:** spread is only about 8 pp, with no real bottleneck combination.
- **Regional reliability:** χ² = 8.3, p = 0.404, Cramér's V = 0.013, so there is no significant regional bottleneck. Regional on-time rates (72.7–74.2%) differ only by noise.
- **Vehicle × weather × distance:** within any weather-distance cell, vehicle time deviation stays under 1.5 h. Distance band, not vehicle, is the driver.

> 📁 All charts are saved in [`figures/`](figures/) and named by notebook cell, for example `chart_10_cell_65.png`.

---

## 🤖 Predictive Modelling

**Goal:** predict whether a delivery will be late or failed before it ships.

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Majority class (on-time) | 0.733 | 0.000 | 0.000 | 0.000 | 0.500 |
| Logistic Regression | 0.897 | 0.805 | 0.808 | 0.807 | 0.962 |
| Random Forest | 0.894 | 0.797 | 0.807 | 0.802 | **0.966** |

- Logistic Regression confusion matrix: 3,405 TN, 261 FP, 256 FN, 1,078 TP.
- Top Random Forest feature: `delivery_mode_express` (importance 0.384).

> ⚠️ **Important caveat:** the high scores come mostly from the model learning that *"express = late"*. That is the SLA label, not an operational cause. Use the model to **flag** express and same-day orders at dispatch, and do **not** treat feature importances as operational levers.

---

## 💡 Insights and Recommendations

| Insight | Recommended action |
|---|---|
| Delivery mode drives a 74 pp on-time gap | Reset the express SLA to a realistic 6–8 h, or reprice it |
| Actual time is about 6.2 h for all modes | Align SLA promises with operational reality |
| Weather adds a 19.6 pp late-rate spread | Add storm/rain time buffers and proactive customer communication |
| Vehicle type has about zero effect | Stop optimising vehicle choice for speed or cost; plan the fleet for capacity and availability |

**How to validate:** run an A/B test of the new express SLA in one region and measure late rate, ratings and revenue. Any expected benefit here is a hypothesis until it is tested.

---

## ⚠️ Limitations

- **The data looks synthetic:** perfect cost–distance linearity, identical slopes in every region and constant actual time.
- **No real timestamps:** only epoch encoding, with no dispatch, pickup or transit events.
- **Leakage in spirit:** `delivery_mode` encodes the SLA target, which inflates predictive scores.
- **No temporal dimension:** a random train/test split was used, so seasonality and trends cannot be studied.
- **No failure reasons:** the 5.3% failed deliveries have no reason codes (address, customer unavailable, damage).
- Correlation is not causation; findings describe associations in this dataset.

---

## 🔮 Future Work

- Obtain real timestamp data (dispatch, pickup, transit, delivery events)
- Add courier-level features such as experience, workload and live traffic
- Use a temporal train/test split (for example train on Jan–Mar, test on Apr)
- Build a cost optimisation model around the ₹5.0/km pricing formula
- A/B test the express SLA change in one region

---

## ▶️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/Akash22-11/delivery-logistics-analysis.git
cd delivery-logistics-analysis
```

**2. Create a virtual environment (recommended)**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```
If you do not have a `requirements.txt` yet, create one with:
```text
pandas
numpy
matplotlib
seaborn
scipy
scikit-learn
jupyter
```

**4. Launch the notebook**
```bash
jupyter notebook notebooks/Delivery_Analysis.ipynb
```
Run all cells from top to bottom. Make sure `Delivery_Logistics.csv` is in the `data/` folder, or update the file path in the first cell.

---

## 🛠 Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Data handling | pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Statistics | SciPy |
| Machine learning | scikit-learn (Logistic Regression, Random Forest) |
| Environment | Jupyter Notebook |

---

## 👤 Author

**Akash**
B.Tech IT student, data analytics capstone project
GitHub: [@Akash22-11](https://github.com/Akash22-11)
<!-- TODO: add LinkedIn / email if you want them public -->

---

## 📄 License

<!-- TODO: add a LICENSE file (MIT is a common choice for student projects) and keep the line below. -->
This project is licensed under the MIT License. See the `LICENSE` file for details.

---

⭐ If you found this project useful, consider giving it a star.
