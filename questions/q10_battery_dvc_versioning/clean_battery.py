from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "datasets" / "battery_performance.csv"
OUTPUT_PATH = Path(__file__).resolve().parent / "battery_cleaned.csv"
FEATURES = ["cycle_num", "cell_temp_c", "voltage_v", "internal_res_mohm"]


def main() -> None:
    batteries = pd.read_csv(DATA_PATH).dropna(subset=["cell_temp_c"])
    cleaned = batteries[FEATURES + ["thermal_status"]]
    cleaned.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(cleaned)} cleaned rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
