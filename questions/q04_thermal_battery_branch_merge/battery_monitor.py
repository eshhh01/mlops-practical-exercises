from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "battery_performance.csv"


def main() -> None:
    batteries = pd.read_csv(DATA_PATH)
    print(batteries[["cycle_num", "cell_temp_c", "thermal_status"]].to_string(index=False))
    print("\nStatus counts:")
    print(batteries["thermal_status"].value_counts().to_string())


if __name__ == "__main__":
    main()
