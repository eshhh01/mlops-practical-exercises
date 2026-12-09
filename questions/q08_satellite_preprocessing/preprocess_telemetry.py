from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "satellite_telemetry.csv"
FEATURES = ["timestamp_hr", "bus_voltage_v", "battery_temp_c", "solar_current_a"]


def preprocess() -> tuple[pd.DataFrame, pd.Series]:
    telemetry = pd.read_csv(DATA_PATH)
    features = pd.DataFrame(
        SimpleImputer(strategy="median").fit_transform(telemetry[FEATURES]),
        columns=FEATURES,
        index=telemetry.index,
    )
    scaled = pd.DataFrame(
        StandardScaler().fit_transform(features), columns=FEATURES, index=telemetry.index
    )
    return scaled, telemetry["anomaly_flag"].copy()


if __name__ == "__main__":
    features, target = preprocess()
    print(features.to_string(index=False))
    print("Target:", target.tolist())
