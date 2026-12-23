# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Is DeepSeek safe for work? Privacy and where your data goes (https://analyticsmadesimple.com/tutorials/deepseek-privacy-region-work-caution/)
# License: MIT

from pathlib import Path
import csv

BAN_COLUMNS = {
    "member_id",
    "ssn_last4",
    "dob",
    "last_name",
    "first_name",
    "email",
    "phone",
    "plan_code",
    "employer_group",
}

def columns_in(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return set(reader.fieldnames or [])

def paste_ok(path):
    hits = columns_in(path) & BAN_COLUMNS
    if hits:
        print("Do not paste. Banned columns present:")
        for name in sorted(hits):
            print(" ", name)
        return False
    print("No banned columns in the header. Still ask whether the rows are public.")
    return False if "benefits" in Path(path).name.lower() else True

if __name__ == "__main__":
    paste_ok("benefits_export_v3.csv")
