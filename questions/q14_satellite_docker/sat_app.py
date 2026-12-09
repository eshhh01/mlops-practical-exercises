from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "satellite_telemetry.csv"


def main() -> None:
    telemetry = pd.read_csv(DATA_PATH)
    telemetry["battery_temp_c"] = telemetry["battery_temp_c"].fillna(
        telemetry["battery_temp_c"].median()
    )
    print(f"Telemetry samples: {len(telemetry)}")
    print(f"Anomalies: {int(telemetry['anomaly_flag'].sum())}")
    print(f"Mean battery temperature: {telemetry['battery_temp_c'].mean():.1f} C")


if __name__ == "__main__":
    main()
