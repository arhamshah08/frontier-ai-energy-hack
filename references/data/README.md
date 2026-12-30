# CISO hourly demand, 2025

Hourly California ISO (CISO) demand for 2025. Public domain US government data from EIA Form 930.

| File | Rows | Columns |
|---|---|---|
| [ciso_hourly_2025.csv](ciso_hourly_2025.csv) | 8,760 | `ba`, `utc_time_end`, `demand_mw` |

The optional Track 3 Chronos-2 forecast reads this file from the repo root:

```python
import pandas as pd
df = pd.read_csv("references/data/ciso_hourly_2025.csv", parse_dates=["utc_time_end"])
```

Source: U.S. Energy Information Administration, Form EIA-930. Other operators and years: [EIA-930 Grid Monitor](https://www.eia.gov/electricity/gridmonitor/).
