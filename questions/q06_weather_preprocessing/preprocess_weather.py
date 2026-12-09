from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "weather.csv"
TEMPERATURES = ["max_temp_c", "min_temp_c"]


def preprocess() -> pd.DataFrame:
    weather = pd.read_csv(DATA_PATH)
    print("Missing values before cleaning:\n", weather[TEMPERATURES].isna().sum().to_string())
    weather[TEMPERATURES] = SimpleImputer(strategy="median").fit_transform(weather[TEMPERATURES])
    weather[TEMPERATURES] = MinMaxScaler().fit_transform(weather[TEMPERATURES])
    return weather


if __name__ == "__main__":
    print(preprocess().to_string(index=False))
