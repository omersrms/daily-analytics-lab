"""Dependency-free two-proportion z-test and 95% CI for campaign uplift."""

import math


def ab_test_proportions(
    ctrl_users: int,
    ctrl_conv: int,
    treat_users: int,
    treat_conv: int,
) -> dict[str, float | bool]:
    p_c = ctrl_conv / ctrl_users
    p_t = treat_conv / treat_users
    abs_lift = p_t - p_c
    rel_lift = (abs_lift / p_c) if p_c > 0 else 0.0

    # Pooled SE for hypothesis test
    p_pool = (ctrl_conv + treat_conv) / (ctrl_users + treat_users)
    se_pool = math.sqrt(p_pool * (1 - p_pool) * (1 / ctrl_users + 1 / treat_users))
    z_stat = abs_lift / se_pool if se_pool > 0 else 0.0
    p_value = math.erfc(abs(z_stat) / math.sqrt(2.0))

    # Unpooled SE for 95% CI of difference
    se_diff = math.sqrt((p_c * (1 - p_c) / ctrl_users) + (p_t * (1 - p_t) / treat_users))
    ci_low = abs_lift - 1.96 * se_diff
    ci_high = abs_lift + 1.96 * se_diff

    return {
        "control_rate_pct": round(p_c * 100, 3),
        "treatment_rate_pct": round(p_t * 100, 3),
        "abs_lift_pp": round(abs_lift * 100, 3),
        "rel_lift_pct": round(rel_lift * 100, 2),
        "ci_95_low_pp": round(ci_low * 100, 3),
        "ci_95_high_pp": round(ci_high * 100, 3),
        "z_stat": round(z_stat, 3),
        "p_value": round(p_value, 5),
        "significant_at_0_05": p_value < 0.05,
    }


if __name__ == "__main__":
    res = ab_test_proportions(ctrl_users=5000, ctrl_conv=215, treat_users=5000, treat_conv=262)
    for k, v in res.items():
        print(f"{k}: {v}")
