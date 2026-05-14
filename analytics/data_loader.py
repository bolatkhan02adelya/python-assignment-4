import csv


class DataLoader:



    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Loaded {len(self.students)} students")
        except FileNotFoundError:
            print(f"Error: file '{self.filename}' not found.")

    def preview(self):

        print("\n--- First 3 students ---")
        for s in self.students[:3]:
            print({
                "GPA":              s["GPA"],
                "final_exam_score": s["final_exam_score"],
                "study_hours":      s["study_hours_per_day"],
            })
        print()