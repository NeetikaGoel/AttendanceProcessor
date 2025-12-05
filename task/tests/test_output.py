import os

def test_outputs_exist():
    # Daily attendance reports folder must exist
    assert os.path.isdir("daily_attendance_reports")

    # final summary should exist
    assert os.path.isfile("final_summary.csv")

    # at least one daily CSV should exist
    files = os.listdir("daily_attendance_reports")
    assert any(f.endswith(".csv") for f in files)

