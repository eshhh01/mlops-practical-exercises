# Soil moisture dataset

Source: `datasets/soil_moisture.csv` (five records).

| Attribute | Meaning |
|---|---|
| `plot_id` | Plot identifier; categorical and not used as a model feature |
| `soil_moisture_pct` | Soil moisture percentage |
| `soil_temp_c` | Soil temperature in degrees Celsius |
| `rainfall_mm` | Rainfall in millimeters |
| `irrigation_needed` | Binary target: 1 means irrigation is needed |

The P02 record is duplicated exactly and P04 has a missing soil temperature.
This intentionally small teaching dataset is not suitable for operational
irrigation decisions.
