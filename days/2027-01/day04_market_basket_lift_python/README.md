# Day 04 — Retail Market Basket Affinity & Lift Analysis (Python)

- **Date:** 2027-01-02
- **Domain:** Python / Retail & CRM Cross-Sell Analytics
- **Time Spent:** ~20 min

## Business Problem
Identify product pairs that co-occur in customer baskets more frequently than expected by chance, so CRM and merchandising teams can design high-converting bundle offers and cross-sell recommendations.

## Approach & Key Logic
1. Count single-item and pairwise co-occurrences across unique order baskets.
2. Compute **Support** (`P(A ∩ B)`), directional **Confidence** (`P(B|A)` and `P(A|B)`), and **Lift** (`P(A ∩ B) / (P(A) * P(B))`).
3. Filter out low-volume noise using `min_support` and rank pairs by `lift > 1.0`.

## Files
- [basket_affinity.py](./basket_affinity.py)

## Key Takeaway
High confidence alone can be misleading when the consequent item is simply a bestseller; **Lift > 1.0** paired with sufficient **Support** isolates genuine cross-sell affinity.
