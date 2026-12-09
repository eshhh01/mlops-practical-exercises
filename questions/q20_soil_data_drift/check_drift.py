import argparse
from pathlib import Path

import pandas as pd
from scipy.stats import ks_2samp


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "soil_moisture.csv"
DEMO_INCOMING = [5.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 18.0]
ALPHA = 0.05


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare soil-moisture distributions.")
    parser.add_argument(
        "--incoming",
        type=Path,
        help="CSV file containing a soil_moisture_pct column; defaults to a demo batch.",
    )
    args = parser.parse_args()

    reference = pd.read_csv(DATA_PATH)["soil_moisture_pct"].dropna()
    if args.incoming:
        incoming_frame = pd.read_csv(args.incoming)
        if "soil_moisture_pct" not in incoming_frame.columns:
            parser.error("Incoming CSV must contain a soil_moisture_pct column.")
        incoming = incoming_frame["soil_moisture_pct"].dropna()
    else:
        incoming = pd.Series(DEMO_INCOMING, name="soil_moisture_pct")

    if reference.empty or incoming.empty:
        parser.error("Reference and incoming data must each contain a numeric value.")
    result = ks_2samp(reference, incoming)
    drift_detected = result.pvalue < ALPHA
    print(f"Reference count: {len(reference)}; incoming count: {len(incoming)}")
    print(f"KS statistic: {result.statistic:.3f}; p-value: {result.pvalue:.4f}")
    print(f"Drift detected at alpha={ALPHA}: {drift_detected}")


if __name__ == "__main__":
    main()
