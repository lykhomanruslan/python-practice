from datetime import datetime, timedelta
from random import randint

student_ids = []
student_emails = []
course_codes = []
passed_pairs = []

class Student:
    def __init__(self, Id, surname, name, middlename, year, email, major):
        self.ID = Id
        self.surname = surname
        self.name = name
        self.middlename = middlename
        self.year = year
        self.email = email
        self.major = major

    def add_student(self, filename = "students.txt"):
        file = open(filename, "a")
        file.write(f"{self.ID},{self.surname},{self.name},{self.middlename},{self.email},{self.year},{self.major}\n")
        file.close()

def get_student(filename = "students.txt"):
    file = open(filename, "r")
    contents = file.readlines()
    file.close()
    student_list = []
    for line in contents:
        row = line.strip().split(",")
        if len(row) < 7:
            continue
        student_list.append(Student(row[0], row[1], row[2], row[3], row[5], row[4], row[6]))
    return student_list

def search_student(keyword):
    student_list = get_student()
    matches = []
    for student in student_list:
        if keyword.lower() in student.surname.lower() or keyword.lower() in student.name.lower() or keyword.lower() in student.middlename.lower():
            matches.append(student)
    if len(matches) == 0:
        print("No matching students.")
    else:
        print("Matching students:")
    for match in matches:
        print(f"ID: {match.ID}, {match.surname}, {match.name} {match.middlename}")

def generate_id():
    if len(student_ids) == 0:
        students = get_student()
        for student in students:
            student_ids.append(student.ID)
    while True:
        new_id = randint(10000, 99999)
        catch = []
        for ID in student_ids:
            if ID == str(new_id):
                catch.append(ID)
                break
        if len(catch) == 0:
            student_ids.append(str(new_id))
            return new_id

class Course:
    def __init__(self, code, name, points, teachers):
        self.code = code
        self.name = name
        self.points = points
        self.teachers = teachers

def get_course(filename = "courses.txt"):
    file = open(filename, "r")
    contents = file.readlines()
    file.close()
    course_list = []
    for line in contents:
        row = line.strip().split(",")
        if len(row) < 4:
            continue
        course_list.append(Course(row[0], row[1], row[2], row[3:]))
    return course_list

def search_course(keyword):
    course_list = get_course()
    matches = []
    for course in course_list:
        if len(course.teachers) == 1:
            if keyword.lower() in course.name.lower() or keyword.lower() in course.teachers[0].lower():
                matches.append(course)
        else:
            if keyword.lower() in course.name.lower() or keyword.lower() in course.teachers[0].lower() or keyword.lower() in course.teachers[1].lower():
                matches.append(course)
    if len(matches) == 0:
        print("No matching courses.")
    for match in matches:
        print("ID: " + match.code + ", Name: " + match.name + ", Teacher(s): ", end="")
        if len(match.teachers) == 1:
            print(match.teachers[0])
        else:
            print(match.teachers[0] + ", " + match.teachers[1])

def search_student_full():
    student_list = get_student()
    ID = input("Give the student ID:\n")
    matches = []
    for student in student_list:
        if ID in student.ID:
            if student.major == "CE":
                student.major = "Computational Engineering"
            elif student.major == "EE":
                student.major = "Electrical Engineering"
            elif student.major == "ET":
                student.major = "Energy Technology"
            elif student.major == "ME":
                student.major = "Mechanical Engineering"
            elif student.major == "SE":
                student.major = "Software Engineering"
            matches.append(student)
    for match in matches:
        print(f"\nStudent ID: {match.ID}\nName: {match.surname}, {match.name}\nStarting year: {match.year}\nMajor: {match.major}\nEmail: {match.email}\n")
    return ID

class Completion:
    def __init__(self, code, Id, date, grade):
        self.code = code
        self.Id = Id
        self.date = date
        self.grade = grade

    def add_completion(self, filename = "passed.txt"):
        file = open(filename, "a")
        file.write(f"{self.code},{self.Id},{self.date},{self.grade}\n")
        file.close()

def get_passed_pairs():
    file = open("passed.txt", "r")
    contents = file.readlines()
    file.close()
    passed_pairs.clear()
    for line in contents:
        row = line.strip().split(",")
        if len(row) < 4:
            continue
        dic = {"code": row[0], "id": row[1]}
        passed_pairs.append(dic)
    return contents

def check_date(keyword):
    while True:
        date_input = input(keyword)
        try:
            user_date = datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD. Try again!")
            continue
        today = datetime.now()
        if user_date > today:
            print("Input date is later than today. Try again!")
            continue
        thirty_days_ago = today - timedelta(days=30)
        if user_date < thirty_days_ago:
            print("Input date is older than 30 days. Contact \"opinto\".")
            return 0
        print("Input date is valid.")
        return date_input

def show_records(student_id, filename = "passed.txt"):
    file = open(filename, "r")
    contents = file.readlines()
    file.close()
    if len(student_ids) == 0:
        students = get_student()
        for student in students:
            student_ids.append(student.ID)
    if student_id in student_ids:
        print("Passed courses:\n")
        course_list = get_course()
        sum_credits = 0
        sum_grades = 0
        sum_course = 0
        for line in contents:
            row = line.strip().split(",")
            if row[1] == student_id:
                for course in course_list:
                    if course.code == row[0]:
                        break
                print("Course ID: " + course.code + ", Name: " + course.name + ", Credits: " + course.points)
                print("Date: " + row[2] + ", Teacher(s): ", end="")
                if len(course.teachers) == 1:
                    print(course.teachers[0], end="")
                else:
                    print(course.teachers[0] + ", " + course.teachers[1], end="")
                print(", grade: " + row[3] + "\n")
                sum_credits += int(course.points)
                sum_grades += int(row[3])
                sum_course += 1
        if sum_course > 0:
            average = sum_grades / sum_course
        else:
            average = 0
        print("Total credits: " + str(sum_credits) + ", average grade: " + str(round(average, 1)))
    else:
        print("Student not found.")

def get_name(keyword):
    while True:
        user_input = input(keyword)
        symbols = []
        for symbol in user_input:
            symbols.append(symbol)
        if len(symbols) == 0:
            print("Names should contain only letters and start with capital letters.")
            continue
        if symbols[0].isupper() == False:
            print("Names should contain only letters and start with capital letters.")
            continue
        only_letters = 1
        for sym in symbols:
            if sym.isalpha() == False:
                only_letters = 0
        if only_letters == 0:
            print("Names should contain only letters and start with capital letters.")
            continue
        return user_input
    
def main():
    try:
        while True:
            print("""You may select one of the following:
            1) Add student
            2) Search student
            3) Search course
            4) Add course completion
            5) Show student's record
            0) Exit""")
            selection = input("What is your selection?\n")
            if selection == "1":
                name = get_name("Enter the first name of the student:\n")
                surname = get_name("Enter the last name of the student:\n")
                while True:
                    middlename = input("Enter the middle name (just press enter and leave it blank if no middle name) of the student:\n")
                    if len(middlename) == 0:
                        break
                    symbols = []
                    for symbol in middlename:
                        symbols.append(symbol)
                    if symbols[0].isupper() == False:
                        print("Names should contain only letters and start with capital letters.")
                        continue
                    only_letters = 1
                    for sym in symbols:
                        if sym.isalpha() == False:
                            only_letters = 0
                    if only_letters == 0:
                        print("Names should contain only letters and start with capital letters.")
                        continue
                    break
                print("""Select student\'s major:
                        CE: Computational Engineering
                        EE: Electrical Engineering
                        ET: Energy Technology
                        ME: Mechanical Engineering
                        SE: Software Engineering""")
                major_list = ["CE", "EE", "ET", "ME", "SE"]
                while True:
                    major = input("What is your selection?\n")
                    if major in major_list:
                        break
                Id = generate_id()
                if len(student_emails) == 0:
                    students = get_student()
                    for student in students:
                        student_emails.append(student.email)
                email = f"{name.lower()}.{surname.lower()}@lut.fi"
                if email in student_emails:
                    email = f"{name.lower()}.{surname.lower()}.{Id}@lut.fi"
                student_emails.append(email)
                year = datetime.now().strftime("%Y")
                Student(Id, surname, name, middlename, year, email, major).add_student()
                print("Student added successfully!")
            elif selection == "2":
                while True:
                    keyword = input("Give at least 3 characters of the students first, middle or last name:\n")
                    if len(keyword)<3:
                        continue
                    break
                search_student(keyword)
            elif selection == "3":
                while True:
                    keyword = input("Give at least 3 characters of the name of the course or the teacher:\n")
                    if len(keyword)<3:
                        continue
                    break
                search_course(keyword)
            elif selection == "4":
                while True:
                    if len(course_codes) == 0:
                        courses = get_course()
                        for course in courses:
                            course_codes.append(course.code)
                    code = input("Give the course ID:\n")
                    if code in course_codes:
                        break
                    else:
                        continue
                while True:
                    if len(student_ids) == 0:
                        students = get_student()
                        for student in students:
                            student_ids.append(student.ID)
                    Id = input("Give the student ID:\n")
                    if Id in student_ids:
                        break
                    else:
                        continue
                while True:
                    grade = input("Give the grade:\n")
                    if grade == "1" or grade == "2" or grade == "3" or grade == "4" or grade == "5":
                        break
                    else:
                        print("Grade in not a correct grade.")
                date = check_date("Enter a date (YYYY-MM-DD):\n")
                if date == 0:
                    continue
                contents = get_passed_pairs()
                found = 0
                place = 0
                passed_grade = 0
                for i in range(len(contents)):
                    row = contents[i].strip().split(",")
                    if row[0] == code and row[1] == Id:
                        found = 1
                        place = i
                        passed_grade = int(row[3])
                        break
                if found == 0:
                    Completion(code, Id, date, grade).add_completion()
                    print("Record added!")
                else:
                    if int(grade) > passed_grade:
                        contents.pop(place)
                        file = open("passed.txt", "w")
                        for line in contents:
                            file.write(line)
                        file.close()
                        Completion(code, Id, date, grade).add_completion()
                        print("Record updated!")
                    else:
                        print("New grade is not higher.")
            elif selection == "5":
                student_id = search_student_full()
                show_records(student_id)
            elif selection == "0":
                break
            else:
                print("Please enter a number between 0 and 5.")
    except FileNotFoundError:
        print("Error: Some of the files are not found!")
    except KeyboardInterrupt:
        print("Error: User interrupted with keyboard!")
    except Exception as e:
        print("Some unexpected error:", str(e))
        
if __name__ == "__main__":
    main()
