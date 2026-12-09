# Q20 - Soil-moisture data drift

The script compares the reference soil-moisture values with an incoming CSV
using the two-sample Kolmogorov-Smirnov test. With no argument, it uses an
explicit shifted demo batch; pass a CSV with a `soil_moisture_pct` column to
check incoming data:

```powershell
python questions\q20_soil_data_drift\check_drift.py
python questions\q20_soil_data_drift\check_drift.py --incoming path\to\incoming.csv
```

The script reports the KS statistic, p-value, and a 0.05 significance result.
Only four non-missing reference measurements are available, so this example
is underpowered and is for learning—not a production drift alert.
