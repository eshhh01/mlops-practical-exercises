from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "weather.csv"


def main() -> None:
    weather = pd.read_csv(DATA_PATH)
    print(f"Heat-wave samples: {len(weather)}")
    print(f"Alerts: {int(weather['heatwave_alert'].sum())}")
    print(f"Missing maximum temperatures: {int(weather['max_temp_c'].isna().sum())}")


if __name__ == "__main__":
    main()
