from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "battery_performance.csv"
FEATURES = ["cycle_num", "cell_temp_c", "voltage_v", "internal_res_mohm"]


def evaluate() -> float:
    batteries = pd.read_csv(DATA_PATH).dropna(subset=["cell_temp_c"])
    model = make_pipeline(SimpleImputer(strategy="median"), DecisionTreeClassifier(random_state=42))
    model.fit(batteries[FEATURES], batteries["thermal_status"])
    score = float(model.score(batteries[FEATURES], batteries["thermal_status"]))
    print(f"Battery thermal-status training accuracy: {score:.2f}")
    if score < 0.75:
        raise AssertionError(f"Expected training accuracy >= 0.75, got {score:.2f}")
    return score


if __name__ == "__main__":
    evaluate()
