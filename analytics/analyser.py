class DataAnalyser:


    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):

        print("Not implemented — use a child class")

    def print_results(self):

        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"




class TopStudentsAnalyser(DataAnalyser):



    def __init__(self, students):
        super().__init__(students)

    def analyse(self):



        scored = []
        for s in self.students:
            try:
                gpa       = float(s["GPA"])
                exam      = float(s["final_exam_score"])
                study     = float(s["study_hours_per_day"])
                avg_score = round((gpa * 10 + exam + study * 5) / 3, 2)

                scored.append({
                    "student_id": s["student_id"],
                    "GPA":        gpa,
                    "exam_score": exam,
                    "study_hours": study,
                    "avg_score":  avg_score,
                })
            except (ValueError, KeyError):
                pass


        strong = list(filter(lambda x: x["GPA"] >= 3.5, scored))


        strong.sort(key=lambda x: x["avg_score"], reverse=True)


        top_10 = strong[:10]


        self.result = {
            "total_students": len(self.students),
            "top_10":         top_10,
        }


    def print_results(self):
        print("=" * 30)
        print("TOP STUDENTS REPORT")
        print("=" * 30)
        print(f"total_students: {self.result['total_students']}")
        print("top_10:")
        for i, s in enumerate(self.result["top_10"], start=1):
            print(f"  {i}. {s['student_id']} | GPA: {s['GPA']} | "
                  f"Exam: {s['exam_score']} | Score: {s['avg_score']}")
        print("=" * 30)

    def __str__(self):
        return f"TopStudentsAnalyser: Top Students, {len(self.students)} students"




class GpaAnalyser(DataAnalyser):


    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = []
        for s in self.students:
            try:
                gpas.append(float(s["GPA"]))
            except (ValueError, KeyError):
                pass


        high = list(filter(lambda g: g > 3.5, gpas))

        self.result = {
            "total_students":  len(self.students),
            "average_gpa":     round(sum(gpas) / len(gpas), 2),
            "max_gpa":         max(gpas),
            "min_gpa":         min(gpas),
            "high_performers": len(high),
        }

    def print_results(self):
        print("=" * 30)
        print("GPA ANALYSIS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"