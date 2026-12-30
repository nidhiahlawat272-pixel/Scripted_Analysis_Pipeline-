
import os
from collections import Counter

# ---------------- PARAMETERS ----------------

INPUT_FILE = "sample.fasta"
OUTPUT_FOLDER = "output"
MIN_SEQUENCE_LENGTH = 100

# ---------------- STEP 1: READ FASTA ----------------

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

with open(INPUT_FILE, "r") as file:
    lines = file.readlines()

sequence = "".join(
    line.strip() for line in lines
    if not line.startswith(">")
).upper()

sequence = "".join(
    base for base in sequence if base in "ATGC"
)
if not sequence:
    raise ValueError("No valid DNA sequence found.")
# ---------------- STEP 2: SEQUENCE ANALYSIS ----------------

counts = Counter(sequence)

gc_count = counts["G"] + counts["C"]
gc_percentage = (gc_count / len(sequence)) * 100

# ---------------- STEP 3: SAVE SEQUENCE SUMMARY ----------------

summary = f"""
SEQUENCE SUMMARY
Sequence Length: {len(sequence)} bp
GC Percentage: {gc_percentage:.2f}%
"""

with open(os.path.join(OUTPUT_FOLDER, "sequence_summary.txt"), "w") as f:
    f.write(summary)

# ---------------- STEP 4: SAVE NUCLEOTIDE COUNTS ----------------

nucleotide_report = f"""
NUCLEOTIDE COUNT
A = {counts["A"]}
T = {counts["T"]}
G = {counts["G"]}
C = {counts["C"]}
"""

with open(os.path.join(OUTPUT_FOLDER, "nucleotide_count.txt"), "w") as f:
    f.write(nucleotide_report)

# ---------------- STEP 5: FINAL REPORT ----------------

final_report = f"""
FINAL DNA ANALYSIS REPORT

Sequence Length: {len(sequence)} bp
A = {counts["A"]}
T = {counts["T"]}
G = {counts["G"]}
C = {counts["C"]}
GC Content: {gc_percentage:.2f}%

Analysis completed successfully.
"""

with open(os.path.join(OUTPUT_FOLDER, "final_report.txt"), "w") as f:
    f.write(final_report)

print("All analysis steps completed successfully!")
print(final_report)
