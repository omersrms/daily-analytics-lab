# Day 02 — Campaign A/B Test Uplift & Two-Proportion Z-Test (Python)

- **Date:** 2026-12-31
- **Domain:** Python / Statistics / CRM Experimentation
- **Time Spent:** ~20 min

## Business Problem
Determine whether a targeted CRM discount campaign produced a statistically significant conversion uplift compared to a holdout control group, with a 95% confidence interval.

## Approach & Key Logic
- Compute control (`p_c`) and treatment (`p_t`) conversion rates.
- Calculate pooled standard error, z-statistic, two-sided p-value (using `math.erfc`, zero external dependencies), and 95% Wald confidence interval for absolute lift.

## Files
- [ab_analysis.py](./ab_analysis.py)

## Key Takeaway
Always report both **relative lift (%)**, **absolute lift (pp)**, and the **95% confidence interval** — p-values alone do not communicate commercial magnitude.
