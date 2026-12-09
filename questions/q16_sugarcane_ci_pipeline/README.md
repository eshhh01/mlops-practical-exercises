# Q16 - Sugarcane CI pipeline

The test trains an irrigation classifier after removing the duplicate and
imputing missing soil temperature. Run it locally from the repository root:

```powershell
python -m pip install -r requirements.txt
python -m pytest questions\q16_sugarcane_ci_pipeline\test_irrigation.py -v
```

The root `.github/workflows/sugarcane_ci.yml` runs the same test on pushes and
pull requests. The copy in this exercise folder is retained as a lesson
artifact; GitHub does not discover nested workflow files.
