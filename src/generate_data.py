import pandas as pd
import numpy as np
import os

def generate_ab_data(n_users=5000, seed=42):
    np.random.seed(seed)
    os.makedirs("data", exist_ok=True)

    users = np.arange(1, n_users + 1)

    group = np.random.choice(["control", "treatment"], size=n_users)

    # baseline conversion probability
    base_rate = 0.12

    # treatment uplift
    uplift = 0.02

    conversion_prob = np.where(group == "control", base_rate, base_rate + uplift)

    converted = np.random.binomial(1, conversion_prob)

    revenue = np.where(converted == 1, np.random.normal(100, 20, n_users), 0)
    revenue = np.maximum(revenue, 0)

    df = pd.DataFrame({
        "user_id": users,
        "group": group,
        "converted": converted,
        "revenue": revenue.round(2)
    })

    df.to_csv("data/ab_data.csv", index=False)
    print("✅ A/B dataset generated at data/ab_data.csv")

if __name__ == "__main__":
    generate_ab_data()
