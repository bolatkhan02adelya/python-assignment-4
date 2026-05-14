from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import DataAnalyser, TopStudentsAnalyser, GpaAnalyser

CSV_FILE = "students.csv.csv"


fm = FileManager(CSV_FILE)
fm.check_file()
fm.create_output_folder()


dl = DataLoader(CSV_FILE)
dl.load()
dl.preview()


base = DataAnalyser(dl.students)
print(base)
base.analyse()
print()


analyser = TopStudentsAnalyser(dl.students)
print(analyser)
analyser.analyse()


analyser.print_results()
print()


small = dl.students[:10]

analysers = [
    TopStudentsAnalyser(dl.students),
    GpaAnalyser(small),
]

print("-" * 30)
print("Running all analysers:")

print("-" * 30)

for a in analysers:
    print(a)
    a.analyse()
    a.print_results()
    print()


saver  = ResultSaver(analysers[0].result, "output/result.json")
report = Report(analysers[0], saver)
report.generate()
