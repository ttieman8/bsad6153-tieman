import csv
from pathlib import Path

path = Path("evals/results/m5.csv")

with path.open(encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = reader.fieldnames

grades = {
    "1": "correct",
    "2": "partial",
    "3": "wrong",
    "4": "declined_correctly",
    "5": "should_have_declined",
    "6": "declined_wrongly"
}

for row in rows:
    print("\n" + "=" * 60)
    print(row["id"], row["question"])

    if row["grade"] and row["grading_reason"]:
        print("Current grade:", row["grade"])
        print("Current reason:", row["grading_reason"])

        if input("Revise this grade? (y/n): ").strip().lower() != "y":
            continue

    print("\nExpected behavior:")
    print(row["correct_behavior"])

    print("\nReference result:")
    print(row["reference_result"])

    print("\nChatbot answer:")
    print(row["chatbot_answer"])

    print("\nSelect your grade:")

    for number, grade in grades.items():
        print(number, "-", grade)

    choice = input("\nGrade (1-6): ").strip()

    while choice not in grades:
        choice = input("Enter a number from 1-6: ").strip()

    reason = input("Reason for your grade: ").strip()

    while not reason:
        reason = input("Please enter a reason: ").strip()

    row["grade"] = grades[choice]
    row["grading_reason"] = reason

    temporary = path.with_suffix(".tmp")

    with temporary.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    temporary.replace(path)

    print("Grade saved.")

print("\nGrading review complete.")
