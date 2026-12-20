# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 4 - File Handling & Introduction to NumPy
# Question  : 4.1 - Multi-File Log Analyzer & Report Generator
"""
1. Generates server.log (24 lines)                -> file mode 'w'
2. Parses it (lines, words, characters, severity) -> file mode 'r'
3. Finds the top 5 most frequent words
4. Writes a formatted report.txt                  -> file mode 'w'
5. Appends an execution timestamp to audit.txt    -> file mode 'a'
All files are created next to this script using `with` (context managers).
"""

import os
import random
from collections import Counter
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "server.log")
REPORT_FILE = os.path.join(BASE_DIR, "report.txt")
AUDIT_FILE = os.path.join(BASE_DIR, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Request processed successfully", "Database connection established",
             "Cache refreshed successfully", "Scheduled backup completed", "Server started on port 8080"],
    "WARNING": ["High memory usage detected", "Slow database query detected", "Disk space running low",
                "Retrying request after timeout"],
    "ERROR": ["Database connection failed", "Request timeout while contacting payment service",
              "Unhandled exception in request handler", "Failed to write file to disk"],
}
STOP_WORDS = {"the", "to", "in", "on", "of", "a", "an", "and", "while", "after"}


def generate_log(path, lines=24):
    """Create a sample server log with timestamps, severity levels and messages."""
    random.seed(2026)
    moment = datetime(2026, 12, 1, 8, 0, 0)
    levels = ["INFO"] * 12 + ["WARNING"] * 7 + ["ERROR"] * 5
    random.shuffle(levels)
    with open(path, "w", encoding="utf-8") as f:                    # 'w' mode
        for level in levels[:lines]:
            moment += timedelta(seconds=random.randint(20, 400))
            f.write(f"{moment.strftime('%Y-%m-%d %H:%M:%S')} [{level}] {random.choice(MESSAGES[level])}\n")
    return lines


def analyse_log(path):
    total_lines = total_words = total_chars = 0
    severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    word_counter = Counter()
    with open(path, "r", encoding="utf-8") as f:                    # 'r' mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())
            for level in severity:
                if f"[{level}]" in line:
                    severity[level] += 1
                    message = line.split("]", 1)[1]
                    for w in message.lower().split():
                        w = w.strip(".,;:!?")
                        if w and w not in STOP_WORDS:
                            word_counter[w] += 1
                    break
    return total_lines, total_words, total_chars, severity, word_counter.most_common(5)


def write_report(path, stats, source):
    lines, words, chars, severity, top5 = stats
    with open(path, "w", encoding="utf-8") as f:                    # 'w' mode
        f.write("=" * 52 + "\n")
        f.write(f"{'SERVER LOG ANALYSIS REPORT':^52}\n")
        f.write("=" * 52 + "\n")
        f.write(f"Source file      : {os.path.basename(source)}\n")
        f.write(f"Generated on     : {datetime.now().strftime('%d-%b-%Y %H:%M:%S')}\n\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity breakdown\n")
        f.write("-" * 30 + "\n")
        for level, count in severity.items():
            f.write(f"  {level:<10}: {count:>3}  ({count / lines * 100:5.1f}%)\n")
        f.write("\nTop 5 most frequent words (log messages)\n")
        f.write("-" * 30 + "\n")
        for rank, (word, count) in enumerate(top5, start=1):
            f.write(f"  {rank}. {word:<15} {count} time(s)\n")
        f.write("=" * 52 + "\n")


def append_audit(path):
    with open(path, "a", encoding="utf-8") as f:                    # 'a' mode
        f.write(f"Log analysis executed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")


def main():
    n = generate_log(LOG_FILE)
    print(f"[1] Generated {os.path.basename(LOG_FILE)} with {n} lines.")
    stats = analyse_log(LOG_FILE)
    lines, words, chars, severity, top5 = stats
    print(f"[2] Parsed log -> lines={lines}, words={words}, characters={chars}")
    print(f"    Severity counts: {severity}")
    print(f"    Top 5 words    : {top5}")
    write_report(REPORT_FILE, stats, LOG_FILE)
    print(f"[3] Report written to {os.path.basename(REPORT_FILE)}")
    append_audit(AUDIT_FILE)
    print(f"[4] Execution timestamp appended to {os.path.basename(AUDIT_FILE)}")
    print("\n--- report.txt ---")
    with open(REPORT_FILE, "r", encoding="utf-8") as f:
        print(f.read())
    print("--- audit.txt ---")
    with open(AUDIT_FILE, "r", encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
