from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "soil_moisture.csv"
FEATURES = ["soil_moisture_pct", "soil_temp_c", "rainfall_mm"]


def preprocess() -> pd.DataFrame:
    soil = pd.read_csv(DATA_PATH).drop_duplicates().copy()
    soil[["soil_temp_c"]] = SimpleImputer(strategy="median").fit_transform(soil[["soil_temp_c"]])
    return soil[FEATURES + ["irrigation_needed"]]


if __name__ == "__main__":
    print(preprocess().to_string(index=False))
