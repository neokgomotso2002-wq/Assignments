

import json
import pickle
import os

# file names i chose
STUDENTS_FILE = "students.json"
RESULTS_PICKLE = "results.pickle" 
REPORT_TXT = "report.txt"

# load students from json when starting
def load_students():
    if os.path.exists(STUDENTS_FILE):
        file = open(STUDENTS_FILE, "r")
        try:
            students = json.load(file)
            file.close()
            print("Loaded students from file")
            return students
        except:
            print("File corrupt, starting empty")
            file.close()
            return {}
    else:
        print("No save file, new database")
        return {}

# save students back to json
def save_students(students):
    file = open(STUDENTS_FILE, "w")
    json.dump(students, file, indent=4)
    file.close()
    print("Saved to " + STUDENTS_FILE)

# 1. Add new student
def add_student(students):
    sid = input("Enter student ID: ")
    if sid in students:
        print("Student ID already taken!")
        return
    
    name = input("Enter student name: ")
    students[sid] = {"name": name, "marks": {}}
    save_students(students)
    print("Added student: " + name)

# 2. Record marks
def record_marks(students):
    sid = input("Student ID: ")
    if sid not in students:
        print("Student not found!")
        return
    
    subject = input("Subject name: ")
    try:
        mark = float(input("Enter mark (0-100): "))
        if mark < 0 or mark > 100:
            print("Mark must be 0-100!")
            return
        students[sid]["marks"][subject] = mark
        save_students(students)
        print("Recorded " + subject + ": " + str(mark))
    except:
        print("Invalid number entered!")

# 3. View all students
def view_all(students):
    if len(students) == 0:
        print("No students yet!")
        return
    
    print("\n--- ALL STUDENTS ---")
    for sid, data in students.items():
        print(sid + " - " + data["name"])
        print("  Marks: " + str(data["marks"]))
    print("--------------------")

# 4. Search student
def search_student(students):
    sid = input("Enter ID to search: ")
    if sid in students:
        data = students[sid]
        print("Found: " + data["name"])
        print("Marks: " + str(data["marks"]))
    else:
        print("Student not found!")

# 5. Calculate averages and pass/fail
def calculate_averages(students):
    results = {}
    print("\n--- RESULTS ---")
    
    for sid, data in students.items():
        marks = data["marks"]
        if len(marks) == 0:
            print(sid + " (" + data["name"] + ") - No marks")
            continue
        
        total = 0
        count = 0
        for mark in marks.values():
            total += mark
            count += 1
        
        average = total / count
        status = "PASS" if average >= 50 else "FAIL"
        
        print(sid + " (" + data["name"] + ") - Avg: " + str(round(average, 1)) + " - " + status)
        
        results[sid] = {
            "name": data["name"], 
            "average": average, 
            "status": status
        }
    
    # save results to pickle
    pickle_file = open(RESULTS_PICKLE, "wb")
    pickle.dump(results, pickle_file)
    pickle_file.close()
    print("Results saved to pickle!")
    
    return results

# 6. Export report to text file
def export_report(students):
    txt_file = open(REPORT_TXT, "w")
    txt_file.write("STUDENT MARKS REPORT\n")
    txt_file.write("=" * 30 + "\n\n")
    
    for sid, data in students.items():
        txt_file.write("ID: " + sid + "\n")
        txt_file.write("Name: " + data["name"] + "\n")
        txt_file.write("Marks: " + str(data["marks"]) + "\n")
        txt_file.write("-" * 20 + "\n")
    
    txt_file.close()
    print("Report exported to " + REPORT_TXT)

# Main menu loop
def main():
    students = load_students()
    
    while True:
        print("\n=== STUDENT MARKS SYSTEM ===")
        print("1. Add Student")
        print("2. Record Marks") 
        print("3. View All")
        print("4. Search Student")
        print("5. Calculate Averages")
        print("6. Export Report")
        print("7. Quit")
        
        choice = input("Pick option: ").strip()
        
        if choice == "1":
            add_student(students)
        elif choice == "2":
            record_marks(students)
        elif choice == "3":
            view_all(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            calculate_averages(students)
        elif choice == "6":
            export_report(students)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option! Try 1-7")

# run the program
main()