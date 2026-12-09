# MLOps Practical Exercises

This repository contains five small, deliberately edge-case-rich datasets and
twenty independent practical exercises covering Git, preprocessing, modeling,
containers, CI, API authentication, vulnerability scanning, and drift checks.

## Datasets

| File | Scenario | Notable edge cases |
|---|---|---|
| [weather.csv](datasets/weather.csv) | Heat-wave monitoring | Missing maximum temperature |
| [soil_moisture.csv](datasets/soil_moisture.csv) | Sugarcane irrigation | Duplicate plot row; missing soil temperature |
| [satellite_telemetry.csv](datasets/satellite_telemetry.csv) | Satellite anomaly detection | Missing battery temperature; anomaly row |
| [urine_test.csv](datasets/urine_test.csv) | Health-status classification | Missing pH; categorical inputs and labels |
| [battery_performance.csv](datasets/battery_performance.csv) | Battery thermal monitoring | Missing cell temperature; multiple status classes |

Each dataset has five records. CSV blanks represent missing values.

## Exercises

| Folder | Practical |
|---|---|
| [q01_heatwave_git_repo](questions/q01_heatwave_git_repo) | Heat-wave repository setup and sample monitor |
| [q02_sugarcane_git_repo](questions/q02_sugarcane_git_repo) | Irrigation dataset description and prediction |
| [q03_satellite_version_control](questions/q03_satellite_version_control) | Telemetry and Git commit history |
| [q04_thermal_battery_branch_merge](questions/q04_thermal_battery_branch_merge) | Battery monitor and branch/merge workflow |
| [q05_urine_test_clone_push](questions/q05_urine_test_clone_push) | Health monitor and clone/push workflow |
| [q06_weather_preprocessing](questions/q06_weather_preprocessing) | Missing-value handling and temperature normalization |
| [q07_soil_preprocessing](questions/q07_soil_preprocessing) | Duplicate removal and irrigation feature selection |
| [q08_satellite_preprocessing](questions/q08_satellite_preprocessing) | Telemetry cleaning and normalization |
| [q09_urine_preprocessing](questions/q09_urine_preprocessing) | Missing pH, categorical encoding, classification data |
| [q10_battery_dvc_versioning](questions/q10_battery_dvc_versioning) | Battery cleaning and DVC dataset versioning |
| [q11_heatwave_model](questions/q11_heatwave_model) | Heat-wave decision-tree training and evaluation |
| [q12_sugarcane_model](questions/q12_sugarcane_model) | Irrigation decision-tree classifier |
| [q13_heatwave_docker](questions/q13_heatwave_docker) | Containerized heat-wave application |
| [q14_satellite_docker](questions/q14_satellite_docker) | Containerized satellite monitoring |
| [q15_heatwave_github_actions](questions/q15_heatwave_github_actions) | Heat-wave GitHub Actions on push |
| [q16_sugarcane_ci_pipeline](questions/q16_sugarcane_ci_pipeline) | Irrigation pytest CI |
| [q17_battery_ci_workflow](questions/q17_battery_ci_workflow) | Battery model evaluation CI |
| [q18_satellite_trivy_scan](questions/q18_satellite_trivy_scan) | Trivy image vulnerability scan |
| [q19_heatwave_api_key_auth](questions/q19_heatwave_api_key_auth) | API-key-protected heat-wave endpoint |
| [q20_soil_data_drift](questions/q20_soil_data_drift) | Soil-moisture data drift check |

## Quick start

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python questions\q01_heatwave_git_repo\monitor_heatwave.py
python -m pytest questions\q16_sugarcane_ci_pipeline\test_irrigation.py
```

Scripts that load shared CSVs resolve them from the repository root, not from
the current working directory. Most exercise-specific scripts are runnable
from the root as shown in their README.

## Push to GitHub

Create an empty GitHub repository first, then run these commands from this
directory in the VS Code terminal. Replace the URL with your repository URL;
if `origin` is already configured, skip the `git remote add` command.

```powershell
git init
git branch -M main
git remote add origin https://github.com/<YOUR-USER>/<YOUR-REPOSITORY>.git
git add .
git commit -m "Add MLOps practical exercises"
git push -u origin main
```

GitHub Actions only discovers workflows inside the repository-root
`.github/workflows/` directory. The exercise-specific workflow examples are
also kept in their question folders; executable copies are in the root
workflow directory.
