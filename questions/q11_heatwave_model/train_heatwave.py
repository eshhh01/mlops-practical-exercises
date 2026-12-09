from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "weather.csv"
FEATURES = ["max_temp_c", "min_temp_c"]


def main() -> None:
    weather = pd.read_csv(DATA_PATH)
    X_train, X_test, y_train, y_test = train_test_split(
        weather[FEATURES], weather["heatwave_alert"], test_size=0.4, random_state=42
    )
    model = make_pipeline(SimpleImputer(strategy="median"), DecisionTreeClassifier(random_state=42))
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"Hold-out accuracy: {accuracy_score(y_test, predictions):.2f}")
    print(classification_report(y_test, predictions, zero_division=0))


if __name__ == "__main__":
    main()
