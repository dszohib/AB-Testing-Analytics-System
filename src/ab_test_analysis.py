import pandas as pd
import numpy as np
from scipy.stats import norm
from statsmodels.stats.proportion import proportions_ztest


def compute_conversion_rate(df, group_name):
    grp = df[df["group"] == group_name]
    conversions = grp["converted"].sum()
    total = len(grp)
    rate = conversions / total
    return conversions, total, rate


def compute_revenue_stats(df, group_name):
    grp = df[df["group"] == group_name]
    avg_rev = grp["revenue"].mean()
    return avg_rev


def run_ab_test(df):
    control_conv, control_total, control_rate = compute_conversion_rate(df, "control")
    treat_conv, treat_total, treat_rate = compute_conversion_rate(df, "treatment")

    counts = np.array([control_conv, treat_conv])
    nobs = np.array([control_total, treat_total])

    z_stat, p_value = proportions_ztest(count=counts, nobs=nobs)

    uplift = (treat_rate - control_rate) * 100

    control_avg_rev = compute_revenue_stats(df, "control")
    treat_avg_rev = compute_revenue_stats(df, "treatment")

    revenue_uplift = treat_avg_rev - control_avg_rev

    results = {
        "control_users": control_total,
        "treatment_users": treat_total,
        "control_conversion_rate": round(control_rate * 100, 3),
        "treatment_conversion_rate": round(treat_rate * 100, 3),
        "conversion_uplift_percent": round(uplift, 3),
        "z_statistic": round(z_stat, 4),
        "p_value": round(p_value, 6),
        "control_avg_revenue": round(control_avg_rev, 2),
        "treatment_avg_revenue": round(treat_avg_rev, 2),
        "revenue_uplift": round(revenue_uplift, 2),
        "significant": "YES" if p_value < 0.05 else "NO"
    }

    return results
