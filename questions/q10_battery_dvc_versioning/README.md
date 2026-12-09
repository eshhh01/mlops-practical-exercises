# Q10 - Battery cleaning and DVC

The script removes incomplete temperature records, selects model features and
the target, and saves `battery_cleaned.csv` next to this exercise. To version
both source and cleaned data with DVC from the repository root:

```powershell
python questions\q10_battery_dvc_versioning\clean_battery.py
python -m pip install dvc
dvc init
dvc add datasets\battery_performance.csv
dvc add questions\q10_battery_dvc_versioning\battery_cleaned.csv
git add datasets\battery_performance.csv.dvc questions\q10_battery_dvc_versioning\battery_cleaned.csv.dvc .gitignore
git commit -m "Track battery datasets with DVC"
```

Configure a DVC remote separately if you need to share the DVC cache.
