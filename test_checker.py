import pytest 

from checker import load_claims, load_limits, flag_violations, export_review_report


@pytest.fixture 
def claims_file(tmp_path):
    path = tmp_path / "claims.csv"
    path.write_text(
        "claim_id,employee_id,department,category,amount,date\n"
        "C1,E1,Sales,Meals,80.00,2026-11-01\n"
        "C2,E2,Sales,Meals, 75.00,2026-11-02\n"
        "C3,E3,Sales,Meals,,2026-11-03\n"
        "C4,E4,Sales,Meals,abc,2026-11-04\n"
        "C5,E5,Operations,Meals,40.00,2026-11-05\n"
    )
    return path 

@pytest.fixture
def limits():
    return{("Sales", "Meals"):75.0}

def test_load_claims_skips_bad_rows(claims_file):
    claims, skipped = load_claims(claims_file)
    assert len(claims) == 3
    assert skipped == 2
    