from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "datasets" / "soil_moisture.csv"
FEATURES = ["soil_moisture_pct", "soil_temp_c", "rainfall_mm"]


def test_irrigation_model_fits_and_predicts_binary_labels() -> None:
    soil = pd.read_csv(DATA_PATH).drop_duplicates()
    X = soil[FEATURES]
    y = soil["irrigation_needed"]
    model = make_pipeline(SimpleImputer(strategy="median"), DecisionTreeClassifier(random_state=42))

    model.fit(X, y)
    predictions = model.predict(X)

    assert len(predictions) == len(y)
    assert set(predictions).issubset({0, 1})
    assert model.score(X, y) >= 0.75
