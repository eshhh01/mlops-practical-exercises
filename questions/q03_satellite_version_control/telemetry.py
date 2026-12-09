from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "satellite_telemetry.csv"


def main() -> None:
    telemetry = pd.read_csv(DATA_PATH)
    print(telemetry.to_string(index=False))
    print(f"Anomaly records: {int(telemetry['anomaly_flag'].sum())}")


if __name__ == "__main__":
    main()
