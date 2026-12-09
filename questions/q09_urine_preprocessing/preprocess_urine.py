from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "urine_test.csv"


def prepare_data() -> tuple[pd.DataFrame, pd.Series]:
    urine = pd.read_csv(DATA_PATH)
    print(f"Missing pH values: {int(urine['ph_level'].isna().sum())}")
    urine["ph_level"] = SimpleImputer(strategy="median").fit_transform(urine[["ph_level"]]).ravel()
    features = pd.get_dummies(urine[["specific_gravity", "ph_level", "glucose_status"]])
    target = pd.Series(LabelEncoder().fit_transform(urine["health_status"]), name="health_status")
    return features, target


if __name__ == "__main__":
    features, target = prepare_data()
    print(features.to_string(index=False))
    print("Encoded target:", target.tolist())
