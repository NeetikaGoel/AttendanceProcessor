#!/usr/bin/env bash
set -euo pipefail

echo "[+] Running the attendance solution..."
python3 solution.py
echo "[+] Done! Output files should be in daily_attendance_reports/ and final_summary.csv"

