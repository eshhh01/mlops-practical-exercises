# Q17 - Battery CI model evaluation

`eval_model.py` cleans missing values, fits a battery thermal-status decision
tree, prints training accuracy, and checks that the fitted score clears the
exercise's basic threshold. Run from the repository root:

```powershell
python -m pip install -r requirements.txt
python questions\q17_battery_ci_workflow\eval_model.py
```

The root `.github/workflows/battery_ci.yml` runs this evaluation on pushes and
pull requests. A copy is also included in this exercise folder for reference.
