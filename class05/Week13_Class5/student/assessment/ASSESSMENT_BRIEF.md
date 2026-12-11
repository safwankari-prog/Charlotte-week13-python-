# Independent assessment - automated well-health visualisation
**Individual work | 180 minutes including break | 100 marks.** Use your own notes and the official documentation links in `resources/REFERENCES.md`. Do not request AI-generated code or share implementations with classmates. Instructors may clarify the wording or fix environment problems but may not provide answer code. Submit partial working evidence if you cannot finish.

## Scenario
A fictional operations team wants a repeatable PNG/PDF dashboard for two fictional wells over 42 days. You have received a daily CSV containing rates, pressures and downtime. Build a **readable 2x2 dashboard** that can be regenerated with one command.

## Required functions and output
1. `load_and_clean(input_file)` reads the CSV, verifies required columns, parses valid dates, converts numbers, handles missing pressure readings explicitly, orders the data and rejects impossible pressure/downtime values. **Do not silently invent pressure values.**
2. `make_dashboard(df, output_dir)` constructs a 2x2 chart: (A) time series of oil production rate in bpd by well; (B) pressure trend in psi by well with a logarithmic y-axis; (C) total simulated downtime hours per well; (D) numeric correlation heatmap (pressure, rate, downtime). Label axes and units, legibly format dates, give every subplot a meaningful title, and prominently label the figure **SYNTHETIC TRAINING DATA**.
3. Export `well_health_dashboard.png` AND `well_health_dashboard.pdf` into the chosen output folder. Create the folder when missing and close your figure.
4. Use the supplied `--input` and `--output-dir` command-line arguments. Avoid hard-coded absolute paths.
5. Complete `submission/FINDINGS.md` with **two observations grounded in charts** and **one limitation**, using correct units and avoiding unsupported conclusions about NPT or causation.
6. Push to your **individual** Week 13 GitHub repository on a feature branch, then open a PR and include commands/results and a short explanation of one Python function.

## Time guide
00:00-00:10 read brief and plan; 00:10-00:25 independent warm-up (read CSV and inspect missingness, part of your main solution); 00:25-01:10 load, validate, clean; 01:10-01:20 break; 01:20-02:20 four plots and save outputs; 02:20-02:45 findings, public checks and fixes; 02:45-03:00 branch/commit/push/PR. **No additional compulsory homework.**

## Minimum achievement
A runnable script loading the data, drawing correctly labelled charts and saving the output. Working partial solutions receive partial credit. Extra styling or advanced statistics are optional and do not replace core requirements.

## Marking (100)
- File loading and required-column checks: 10
- Parsing, sorting, missingness and sensible validation: 15
- Production-rate trend: 15
- Log-scale pressure trend: 10
- Downtime chart: 10
- Correlation heatmap: 10
- PNG/PDF export, CLI portability and clean close: 10
- Findings: two observations + one limitation: 10
- GitHub PR evidence and explanation of own code: 10

## Integrity
Open documentation and notes are allowed. Do not use generated answers, shared completed code or instructor reference files. You may ask for an interpretation of instructions or environment help; any such help should be acknowledged in the PR.
