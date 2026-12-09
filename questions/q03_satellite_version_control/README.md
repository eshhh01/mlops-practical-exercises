# Q03 - Satellite telemetry version control

`telemetry.py` loads and summarizes the telemetry CSV. To demonstrate two
separate dataset commits and inspect their history, run these commands from
the repository root. Make sure a remote is configured before pushing.

```powershell
# Make and save a deliberate, documented change to the CSV in VS Code first.
git add datasets\satellite_telemetry.csv
git commit -m "Record first satellite telemetry update"
# Make and save a second distinct, documented CSV change.
git add datasets\satellite_telemetry.csv
git commit -m "Record second satellite telemetry update"
git log --oneline -- datasets\satellite_telemetry.csv
```

Each commit requires a distinct saved change; Git correctly refuses empty
commits.
