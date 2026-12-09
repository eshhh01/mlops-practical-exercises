# Q08 - Satellite preprocessing

The script fills missing `battery_temp_c` values with the median, scales the
four numeric telemetry features, and keeps the anomaly flag as the target.

```powershell
python questions\q08_satellite_preprocessing\preprocess_telemetry.py
```
