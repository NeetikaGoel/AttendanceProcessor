#!/usr/bin/env python3
import os
import csv
import re

# Setting up all Paths
MASTER_DB = "sample_data/master_db_students.csv"
ATTENDANCE_DIR = "sample_data/attendance"
OUTPUT_DIR = "daily_attendance_reports"
FINAL_SUMMARY = "final_summary.csv"

# Creating the final output directory
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Loading Master DB
students = {}
with open(MASTER_DB, newline='') as f:
    reader = csv.DictReader(f)
    for row in reader:
        students[row['roll_no']] = row['full_name']


# ------------------------------------------------------------
# Step 1 :: Name Parsing + Robust Matching
# ------------------------------------------------------------

def parse_attendance_name(raw):
    """Extract roll number and name from messy entry."""
    raw = str(raw).strip()
    roll = None
    name = None

    if "_" in raw:
        parts = raw.split("_")
        if parts[0].isdigit():
            roll = parts[0]
            name = "_".join(parts[1:]).strip()
        elif parts[-1].isdigit():
            roll = parts[-1]
            name = "_".join(parts[:-1]).strip()
        else:
            name = raw.strip()
    else:
        digits = re.findall(r'\d+', raw)
        if digits:
            roll = digits[0]
            name = re.sub(r'\d+', '', raw).strip()
        else:
            name = raw.strip()

    # Normalize empty-string names to None
    if name is not None:
        name = name if name != "" else None

    return roll, name


def clean_alpha(s: str) -> str:
    """Return lowercase alphanumeric letters only (no spaces)."""
    return re.sub(r'[^a-z]', '', s.lower()) if s else ""


def normalize_tokens(s: str):
    """Return ordered tokens from a name-like string (in order)."""
    if not s:
        return []
    # Keep letters and spaces, replace other chars with space, then split
    cleaned = re.sub(r'[^a-zA-Z\s]', ' ', s)
    parts = [p for p in cleaned.strip().split() if p]
    # lowercase tokens
    return [p.lower() for p in parts]


def match_names(messy, clean):
    """
    Robust name match:
      1) If all clean tokens appear in messy tokens -> match
      2) If clean-first-name appears anywhere in messy-cleaned-string -> match (first-name-only allowed)
      3) If messy-cleaned-string contains clean-cleaned-string as substring -> match (merged forms)
    """
    if not messy or not clean:
        return False

    messy = str(messy).strip()
    clean = str(clean).strip()
    messy_tokens = normalize_tokens(messy)
    clean_tokens = normalize_tokens(clean)

    if not messy_tokens or not clean_tokens:
        # fallback: try raw-alphabetic comparison
        if clean_alpha(clean) and clean_alpha(clean) in clean_alpha(messy):
            return True
        return False

    messy_set = set(messy_tokens)
    clean_set = set(clean_tokens)

    # 1) full-token subset
    if clean_set.issubset(messy_set):
        return True

    # 2) first-name match (in tokens or as substring of merged messy)
    clean_first = clean_tokens[0]
    if clean_first in messy_set:
        return True

    # 3) merged forms: check if cleaned alphabets of clean appear inside cleaned alphabets of messy
    messy_alpha = clean_alpha(messy)
    clean_alpha_str = clean_alpha(clean)
    if clean_alpha_str and clean_alpha_str in messy_alpha:
        return True

    return False


# ------------------------------------------------------------
# Step 2 :: Process Each Attendance File
# ------------------------------------------------------------

for filename in sorted(os.listdir(ATTENDANCE_DIR)):
    if not filename.endswith(".csv"):
        continue

    filepath = os.path.join(ATTENDANCE_DIR, filename)
    daily_output = os.path.join(OUTPUT_DIR, filename)

    present_students = set()

    with open(filepath, newline='') as f:
        reader = csv.DictReader(f, fieldnames=['name'])
        for row in reader:
            raw_val = str(row['name']).strip()
            if raw_val.lower() == 'name' or raw_val == "":
                continue

            roll, name = parse_attendance_name(raw_val)
            present_students.add((roll, name))

    with open(daily_output, 'w', newline='') as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["roll_no", "full_name", "status"])

        for r, full_name in students.items():
            status = "absent"

            for p_roll, p_name in present_students:
                # direct roll match takes highest priority
                if p_roll and p_roll == r:
                    status = "present"
                    break

                # if we have a name from attendance, try robust matching
                if p_name and match_names(p_name, full_name):
                    status = "present"
                    break

            writer.writerow([r, full_name, status])


# ------------------------------------------------------------
# Step 3 :: Final Summary
# ------------------------------------------------------------

with open(FINAL_SUMMARY, 'w', newline='') as f_summary:
    writer = csv.writer(f_summary)
    writer.writerow(["roll_no", "full_name", "total_days_present", "total_days", "attendance_percentage"])

    daily_files = sorted([f for f in os.listdir(OUTPUT_DIR) if f.endswith(".csv")])

    for r, n in students.items():
        total_days = len(daily_files)
        total_present = 0

        for daily_file in daily_files:
            with open(os.path.join(OUTPUT_DIR, daily_file)) as f_daily:
                for row in csv.DictReader(f_daily):
                    if row['roll_no'] == r and row['status'] == "present":
                        total_present += 1
                        break

        percentage = int((total_present / total_days) * 100) if total_days > 0 else 0
        writer.writerow([r, n, total_present, total_days, percentage])

