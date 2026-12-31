# Delivery Logistics - Last-Mile Analysis (India)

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
