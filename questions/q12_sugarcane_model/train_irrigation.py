from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "soil_moisture.csv"
FEATURES = ["soil_moisture_pct", "soil_temp_c", "rainfall_mm"]


def main() -> None:
    soil = pd.read_csv(DATA_PATH).drop_duplicates()
    model = make_pipeline(SimpleImputer(strategy="median"), DecisionTreeClassifier(random_state=42))
    model.fit(soil[FEATURES], soil["irrigation_needed"])
    predictions = model.predict(soil[FEATURES])
    print("Predictions:", predictions.tolist())
    print(f"Training accuracy (illustrative only): {model.score(soil[FEATURES], soil['irrigation_needed']):.2f}")


if __name__ == "__main__":
    main()
