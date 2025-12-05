#!/usr/bin/env bash
set -euo pipefail

echo "[+] Building Docker image..."
docker-compose -f docker-compose.yaml build --no-cache

echo "[+] Running pytest inside container..."
docker-compose -f docker-compose.yaml run --rm task bash -lc "pytest -q"

echo "[+] Running attendance solution..."
docker-compose -f docker-compose.yaml run --rm task bash -lc "./solution.sh"

echo "[+] Done. Verify outputs inside daily_attendance_reports/ and final_summary.csv"

