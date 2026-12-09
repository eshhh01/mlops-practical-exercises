import hmac
import os
from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, request


DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "weather.csv"


def create_app(api_key: str | None = None) -> Flask:
    configured_key = api_key if api_key is not None else os.environ.get("HEATWAVE_API_KEY")
    if not configured_key:
        raise ValueError("Set HEATWAVE_API_KEY before starting the API.")

    app = Flask(__name__)

    @app.get("/heatwave")
    def heatwave():
        supplied_key = request.headers.get("X-API-Key", "")
        if not hmac.compare_digest(supplied_key, configured_key):
            return jsonify({"error": "Unauthorized"}), 401
        weather = pd.read_csv(DATA_PATH)
        return jsonify(
            {
                "samples": len(weather),
                "heatwave_alerts": int(weather["heatwave_alert"].sum()),
            }
        )

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
