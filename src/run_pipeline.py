import pandas as pd
import os
import sys

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.ab_test_analysis import run_ab_test

DATA_PATH = "data/ab_data.csv"
OUTPUT_PATH = "outputs/ab_test_report.csv"


def pipeline():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv(DATA_PATH)

    results = run_ab_test(df)

    report_df = pd.DataFrame([results])
    report_df.to_csv(OUTPUT_PATH, index=False)

    print("✅ A/B Testing Report Generated Successfully")
    print(report_df)


if __name__ == "__main__":
    pipeline()
