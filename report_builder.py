
import csv

try:
    with open("hubs.csv", "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

except FileNotFoundError:
    print("hubs.csv not found")
    rows = []


total = 0
passed = 0

for row in rows:
    # Convert the CSV score from text to an integer
    score = int(row["score"])

    total += score

    if score >= 50:
        passed += 1


# Calculate the average safely
if len(rows) > 0:
    average = round(total / len(rows), 1)
else:
    average = 0.0


# Create the report
with open("report.txt", "w", encoding="utf-8") as f:
    f.write("LEARNER REPORT\n")
    f.write("Total learners: " + str(len(rows)) + "\n")
    f.write("Passed: " + str(passed) + "\n")
    f.write("Failed: " + str(len(rows) - passed) + "\n")
    f.write("Average score: " + str(average) + "\n")


print("Report written to report.txt")
