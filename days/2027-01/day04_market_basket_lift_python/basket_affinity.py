"""Dependency-free Market Basket Affinity (Support, Confidence, Lift) for retail cross-sell."""

from collections import Counter
from itertools import combinations


def compute_basket_rules(
    baskets: list[set[str]],
    min_support: float = 0.15,
    min_lift: float = 1.0,
) -> list[dict[str, str | float | int]]:
    n_baskets = len(baskets)
    if n_baskets == 0:
        return []

    item_counts: Counter[str] = Counter()
    pair_counts: Counter[tuple[str, str]] = Counter()

    for basket in baskets:
        clean_items = sorted(basket)
        for item in clean_items:
            item_counts[item] += 1
        for a, b in combinations(clean_items, 2):
            pair_counts[(a, b)] += 1

    rules: list[dict[str, str | float | int]] = []
    for (a, b), pair_cnt in pair_counts.items():
        support_ab = pair_cnt / n_baskets
        if support_ab < min_support:
            continue
        support_a = item_counts[a] / n_baskets
        support_b = item_counts[b] / n_baskets
        lift = support_ab / (support_a * support_b)
        if lift < min_lift:
            continue

        rules.append({
            "antecedent": a,
            "consequent": b,
            "pair_orders": pair_cnt,
            "support_pct": round(support_ab * 100, 2),
            "confidence_a_to_b_pct": round((support_ab / support_a) * 100, 2),
            "confidence_b_to_a_pct": round((support_ab / support_b) * 100, 2),
            "lift": round(lift, 3),
        })

    return sorted(rules, key=lambda r: float(r["lift"]), reverse=True)


if __name__ == "__main__":
    sample_baskets = [
        {"Denim", "Belt", "Sneakers"},
        {"Denim", "Belt"},
        {"Denim", "T-Shirt", "Sneakers"},
        {"Dress", "Handbag", "Perfume"},
        {"Dress", "Handbag"},
        {"Sneakers", "Socks", "T-Shirt"},
        {"Sneakers", "Socks"},
        {"Denim", "Belt", "T-Shirt"},
        {"Dress", "Handbag", "Heels"},
        {"T-Shirt", "Socks", "Sneakers"},
    ]
    for rule in compute_basket_rules(sample_baskets, min_support=0.20, min_lift=1.1):
        print(rule)
