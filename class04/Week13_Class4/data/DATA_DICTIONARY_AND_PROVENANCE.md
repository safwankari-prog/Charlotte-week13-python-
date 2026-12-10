# Dataset provenance and dictionary

Both datasets were **synthetically generated** using numpy random generator seed 13, with 28 days from 2026-09-01, two entities each, saved in four 14-row CSV batches. Values were constructed to illustrate trend, variation and downtime; they are not authentic operational, sensor or commercial records.

Retail: `date` (YYYY-MM-DD), `branch` (North/South), `visits` (count), `orders` (count), `revenue_usd` (USD). Use daily total revenue and orders by branch. Orders were generated from visits, not independently measured.

Operations: `date`, `well_id`, `pressure_psi` (synthetic pressure), `oil_rate_bpd` (synthetic oil production rate), `downtime_hours` (artificially simulated downtime per day). Do not label downtime as non-productive time (NPT) without a real NPT definition and event validation. Operational pressure and decline patterns are simulated, not reservoir evidence.

Batch naming: batch_01 through batch_04, seven days per batch for both entities. Each batch has 14 rows. Load files using `glob('*.csv')`, concatenate and validate. Source is local packaged teaching data; no public download is required.
