# Python Programming Practical – GitHub Submission

| | |
|---|---|
| **Name** | Pukka Chandrashekhar |
| **Roll No. (ERP ID)** | RU-25-11057 |
| **Programme** | B.Tech CSE (AI/ML), 3rd Semester |
| **University** | Rungta International Skills University |

## Questions Attempted (2 per unit)

| Unit | Topic | Questions Attempted | File(s) |
|------|-------|---------------------|---------|
| Unit 1 | Python Fundamentals, Strings & Tuples | **Q1.1, Q1.2** | `Q1_1_number_theory_pattern_suite.py`, `Q1_2_text_forensics_password_auditor.py` |
| Unit 2 | Collections, Modules & Functions | **Q2.1, Q2.3** | `Q2_1_retail_billing_system.py` (+ helper `billing_utils.py`), `Q2_3_scientific_calculator_logger.py` |
| Unit 3 | Object-Oriented Programming | **Q3.1, Q3.2** | `Q3_1_banking_application.py`, `Q3_2_employee_payroll_system.py` |
| Unit 4 | File Handling & NumPy Intro | **Q4.1, Q4.2** | `Q4_1_log_analyzer_report_generator.py`, `Q4_2_csv_to_json_xml_html_etl.py` |
| Unit 5 | Pandas & Matplotlib | **Q5.1, Q5.2** | `Q5_1_sales_data_cleaning_aggregation.py`, `Q5_2_student_performance_charts.py` |

## How to Run

```bash
pip install -r requirements.txt     # only needed for Unit 5 (pandas, numpy, matplotlib)
cd Unit_1
python Q1_1_number_theory_pattern_suite.py
```

* Units 1-3 are interactive console programs (menus / prompts).
* Unit 4 and Unit 5 programs run automatically and write their output files into their own unit folder
  (`server.log`, `report.txt`, `audit.txt`, `students.csv`, `.json`, `.xml`, `.html`, `.png` charts, cleaned `.csv`).
* Unit 2 – run `Q2_1_retail_billing_system.py` from inside `Unit_2/` so it can import `billing_utils.py`.
* Requires Python 3.9 or newer.

## Repository Structure

```
Python-Practical-PukkaChandrashekhar-RU-25-11057/
├── README.md
├── requirements.txt
├── Unit_1/   Q1_1_*.py, Q1_2_*.py
├── Unit_2/   Q2_1_*.py, billing_utils.py, Q2_3_*.py
├── Unit_3/   Q3_1_*.py, Q3_2_*.py
├── Unit_4/   Q4_1_*.py, Q4_2_*.py + server.log, report.txt, audit.txt,
│             students.csv, students_filtered.json, students_filtered.xml, students_report.html
└── Unit_5/   Q5_1_*.py, Q5_2_*.py + sales_cleaned.csv, student_results.csv,
              bar_subject_averages.png, pie_grade_distribution.png, hist_percentage_distribution.png
```
