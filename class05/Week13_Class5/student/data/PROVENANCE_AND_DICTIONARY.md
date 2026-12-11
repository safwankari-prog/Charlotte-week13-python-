# Source and data dictionary
**Synthetic educational dataset - NOT genuine field data.** Generated locally using Python's `random.Random(1305)` for Charlotte Project Week 13 Class 5. 42 consecutive days from 2026-09-01; 2 fictional wells per day; 84 observations. Pressure and rate follow simulated gradual decline plus random noise. Downtime is simulated, including a few higher-downtime days. Three pressure entries are intentionally blank to require explicit missing-data handling.

- `date`: ISO YYYY-MM-DD calendar day; one record per well per date.
- `well_id`: fictional well, `WELL-NORTH` or `WELL-SOUTH`.
- `oil_rate_bpd`: simulated daily-average oil production rate, barrels/day (a **rate**, not cumulative barrels produced).
- `pressure_psi`: simulated downhole pressure, psi; missing for three records.
- `downtime_hours`: simulated downtime duration, hours/day; **not an audited NPT classification**.

Interpretation safeguards: do not call these genuine reservoir trends, measured sensor data, financial returns, or non-productive time (NPT). A decreasing production rate alone does not establish causality, reservoir depletion or an engineering diagnosis. Do not sum oil_rate_bpd across dates and label the result barrels; compare daily rates instead. A bar chart of downtime hours by well is valid for this simulated example.
