# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 4 - File Handling & Introduction to NumPy
# Question  : 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)
"""
Extract : creates students.csv (12 records) and reads it with csv.DictReader
Transform: summary statistics (mean, min, max, count per branch) + threshold filter
Load    : exports the filtered records simultaneously to
          students_filtered.json, students_filtered.xml, students_report.html
"""

import csv
import json
import os
import xml.etree.ElementTree as ET
from datetime import datetime
from html import escape

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "students.csv")
JSON_FILE = os.path.join(BASE_DIR, "students_filtered.json")
XML_FILE = os.path.join(BASE_DIR, "students_filtered.xml")
HTML_FILE = os.path.join(BASE_DIR, "students_report.html")
FIELDS = ["ID", "Name", "Branch", "Score", "Status"]
THRESHOLD = 75.0

SAMPLE = [
    (101, "Aarav Sharma", "CSE-AIML", 88.5), (102, "Diya Patel", "CSE-AIML", 92.0),
    (103, "Rohan Verma", "CSE", 67.5), (104, "Ananya Singh", "CSE", 81.0),
    (105, "Kabir Khan", "ECE", 58.0), (106, "Ishita Gupta", "ECE", 76.5),
    (107, "Vihaan Joshi", "ME", 45.0), (108, "Meera Nair", "ME", 79.0),
    (109, "Arjun Reddy", "CSE-AIML", 71.5), (110, "Saanvi Das", "CSE", 95.0),
    (111, "Yash Tiwari", "ECE", 39.5), (112, "Priya Mishra", "ME", 84.0),
]


def create_csv(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS)
        for sid, name, branch, score in SAMPLE:
            writer.writerow([sid, name, branch, score, "Pass" if score >= 40 else "Fail"])


def read_csv(path):
    with open(path, "r", newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    for r in records:                                 # type conversion
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return records


def summarise(records):
    scores = [r["Score"] for r in records]
    overall = {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
               "min": min(scores), "max": max(scores)}
    groups = {}
    for r in records:
        groups.setdefault(r["Branch"], []).append(r["Score"])
    per_group = {b: {"count": len(v), "mean": round(sum(v) / len(v), 2), "min": min(v), "max": max(v)}
                 for b, v in sorted(groups.items())}
    return overall, per_group


def export_json(path, records, overall, per_group):
    payload = {"generated_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "threshold": THRESHOLD,
               "overall_summary": overall, "branch_summary": per_group, "records": records}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)


def export_xml(path, records):
    root = ET.Element("students", threshold=str(THRESHOLD), count=str(len(records)))
    for r in records:
        node = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(node, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export_html(path, records, overall, per_group):
    rows = "".join(
        f"<tr><td>{r['ID']}</td><td>{escape(r['Name'])}</td><td>{escape(r['Branch'])}</td>"
        f"<td>{r['Score']:.1f}</td><td class='{r['Status'].lower()}'>{r['Status']}</td></tr>\n" for r in records)
    group_rows = "".join(
        f"<tr><td>{escape(b)}</td><td>{s['count']}</td><td>{s['mean']}</td><td>{s['min']}</td><td>{s['max']}</td></tr>\n"
        for b, s in per_group.items())
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Student Score Report</title>
<style>
  body {{ font-family: Segoe UI, Arial, sans-serif; margin: 30px; background: #f4f6fb; color: #222; }}
  h1 {{ color: #1f3a93; }} h2 {{ color: #34495e; margin-top: 30px; }}
  table {{ border-collapse: collapse; width: 80%; background: #fff; box-shadow: 0 2px 6px rgba(0,0,0,.15); }}
  th {{ background: #1f3a93; color: #fff; padding: 10px; text-align: left; }}
  td {{ padding: 9px 10px; border-bottom: 1px solid #e1e5ee; }}
  tr:nth-child(even) {{ background: #f0f3fa; }} tr:hover {{ background: #dde6ff; }}
  .pass {{ color: #1e8449; font-weight: bold; }} .fail {{ color: #c0392b; font-weight: bold; }}
  .note {{ color: #666; font-size: 0.9em; }}
</style>
</head>
<body>
<h1>Student Score Report</h1>
<p class="note">Records with Score &ge; {THRESHOLD:g} | Generated {datetime.now().strftime('%d-%b-%Y %H:%M')}</p>
<p><b>Overall:</b> {overall['count']} students &bull; mean {overall['mean']} &bull; min {overall['min']} &bull; max {overall['max']} (all 12 source records)</p>
<h2>Filtered Records</h2>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}</table>
<h2>Branch-wise Summary (all records)</h2>
<table>
<tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>
{group_rows}</table>
</body>
</html>
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


def main():
    create_csv(CSV_FILE)
    records = read_csv(CSV_FILE)
    print(f"[Extract]   Read {len(records)} records from students.csv")

    overall, per_group = summarise(records)
    print(f"[Transform] Overall -> {overall}")
    for branch, s in per_group.items():
        print(f"            {branch:<9}: {s}")
    filtered = [r for r in records if r["Score"] >= THRESHOLD]
    print(f"            {len(filtered)} record(s) have Score >= {THRESHOLD:g}")

    export_json(JSON_FILE, filtered, overall, per_group)
    export_xml(XML_FILE, filtered)
    export_html(HTML_FILE, filtered, overall, per_group)
    print("[Load]      Exported: students_filtered.json, students_filtered.xml, students_report.html")


if __name__ == "__main__":
    main()
