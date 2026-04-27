import os
import csv
import json

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found.")
            return False

    def create_output_folder(self, folder='output'):
        print("\nChecking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("\nLoading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        row['age'] = int(row['age'])
                        row['GPA'] = float(row['GPA'])
                        if 'class_attendance_percent' in row:
                            row['class_attendance_percent'] = float(row['class_attendance_percent'])
                    except ValueError:
                        print(f"Warning: could not convert value for student {row.get('student_id', 'Unknown')} – skipping row.")
                        continue
                    
                    self.students.append(row)
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
            return []
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return []

    def preview(self, n=5):
        if not self.students:
            return
        print(f"\nFirst {n} rows:")
        print("-" * 30)
        for s in self.students[:n]:
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")
        print("-" * 30)

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        country_counts = {}
        for s in self.students:
            country = s['country']
            country_counts[country] = country_counts.get(country, 0) + 1
        
        top_3 = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:3]
        
        self.result = {
            "analysis": "Country Analysis",
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3_countries": [{"country": c, "count": n} for c, n in top_3],
            "all_countries": country_counts
        }
        return self.result

    def run_functional_tasks(self):
        print("\n" + "="*30)
        print("Lambda / Map / Filter")
        print("="*30)
        
        high_gpa = list(filter(lambda s: s['GPA'] > 3.5, self.students))
        print(f"Students with GPA > 3.5 : {len(high_gpa)}")
        
        gpa_values = list(map(lambda s: s['GPA'], self.students))
        print(f"GPA values (first 5) : {gpa_values[:5]}")
        
        if self.students and 'class_attendance_percent' in self.students[0]:
            good_att = list(filter(lambda s: s['class_attendance_percent'] > 90, self.students))
            print(f"Students attendance > 90% : {len(good_att)}")
        
        print("-" * 30)

    def print_results(self):
        if not self.result:
            return
        print("\n" + "="*30)
        print("ANALYSIS RESULT")
        print("="*30)
        print(f"Analysis : {self.result['analysis']}")
        print(f"Total students : {self.result['total_students']}")
        print(f"Total countries : {self.result['total_countries']}")
        print("-" * 30)

print("Top 3 Countries:")
        for i, item in enumerate(self.result['top_3_countries'], 1):
            print(f"{i}. {item['country']} : {item['count']}")
        print("="*30)

class ResultSaver:
    @staticmethod
    def save(result, folder='output', filename='result.json'):
        path = os.path.join(folder, filename)
        try:
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=4, ensure_ascii=False)
            print(f"\nResult saved to {path}")
        except Exception as e:
            print(f"Error saving file: {e}")

def main():
    filename = 'students.csv'
    
    fm = FileManager(filename)
    if not fm.check_file():
        loader_err = DataLoader("wrong_file.csv")
        loader_err.load()
        return
    
    fm.create_output_folder()

    loader = DataLoader(filename)
    students_data = loader.load()
    
    if students_data:
        loader.preview(5)

        analyser = DataAnalyser(students_data)
        analyser.run_functional_tasks()
        
        analysis_res = analyser.analyse()
        analyser.print_results()

        ResultSaver.save(analysis_res)

if name == "__main__":
    main()
