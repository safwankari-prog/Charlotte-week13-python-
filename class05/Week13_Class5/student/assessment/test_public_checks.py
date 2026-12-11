"""Safe student self-checks: verify input properties, not the reference solution."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "synthetic_well_daily.csv"

def test_dataset_is_present_and_has_required_columns():
    df = pd.read_csv(DATA)
    assert len(df) == 84
    assert {"date", "well_id", "oil_rate_bpd", "pressure_psi", "downtime_hours"}.issubset(df.columns)

def test_dataset_has_two_wells_and_known_missing_readings():
    df = pd.read_csv(DATA)
    assert df.well_id.nunique() == 2
    assert int(df.pressure_psi.isna().sum()) == 3

def test_student_script_is_present():
    assert (Path(__file__).resolve().parents[1] / "code" / "assessment_starter.py").is_file()
