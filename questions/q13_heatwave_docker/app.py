from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "weather.csv"


def main() -> None:
    weather = pd.read_csv(DATA_PATH)
    temperatures = weather["max_temp_c"].fillna(weather["max_temp_c"].median())
    weather["predicted_alert"] = temperatures.ge(40).astype(int)
    print(f"Weather samples: {len(weather)}")
    print("Rule: imputed maximum temperature >= 40 C")
    print(weather[["date", "max_temp_c", "predicted_alert"]].to_string(index=False))


if __name__ == "__main__":
    main()
