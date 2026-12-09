from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "weather.csv"


def main() -> None:
    weather = pd.read_csv(DATA_PATH)
    alerts = int(weather["heatwave_alert"].sum())
    print(f"Loaded {len(weather)} weather records; {alerts} heat-wave alerts.")
    print(weather.loc[weather["heatwave_alert"].eq(1), ["date", "max_temp_c"]].to_string(index=False))


if __name__ == "__main__":
    main()
