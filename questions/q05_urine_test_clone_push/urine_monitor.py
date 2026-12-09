from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "urine_test.csv"


def main() -> None:
    results = pd.read_csv(DATA_PATH)
    print(results[["sample_id", "glucose_status", "health_status"]].to_string(index=False))
    print(f"\nSamples: {len(results)}")


if __name__ == "__main__":
    main()
