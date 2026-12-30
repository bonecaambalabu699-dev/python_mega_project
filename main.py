import random,os,json
os.system('cls')
path = "D:\study\py_mega_project\student_management_system\student_info.json"

sub_dict = {
    "General Science": sorted(["Biology", "Chemistry", "Physics", "Mathematics", "English"]),
    "Computer Science": sorted(["CS", "Physics", "Electronics", "Mathematics", "Chemistry", "English"]),
    "Commerce": sorted(["Accountancy", "Business Studies", "Economics", "Mathematics", "English", "Informatics Practices"]),
    "Arts": sorted(["History", "Geography", "Political Science", "Sociology", "Psychology", "English"]),
    "Bsc Cs": sorted(["C Programming", "C++", "Java", "Python", "Data Structures", "DBMS", "Operating Systems", "Computer Networks", "Mathematics", "Web Development"]),
    "Bsc Ds": sorted(["Python", "Statistics", "Mathematics", "Data Structures", "DBMS", "Data Analytics", "Machine Learning", "Data Visualization", "Probability", "Big Data"]),
    "Bsc Nursing": sorted(["Anatomy", "Physiology", "Biochemistry", "Nutrition", "Nursing Foundation", "Psychology", "Microbiology", "Pharmacology", "Pathology", "Medical Surgical Nursing"]),
    "Bca": sorted(["C Programming", "C++", "Java", "Python", "DBMS", "Computer Networks", "Operating Systems", "Web Development", "Software Engineering", "Mathematics"]),
    "Ba": sorted(["English", "History", "Political Science", "Economics", "Sociology", "Psychology", "Geography", "Philosophy", "Public Administration", "Education"]),
    "Bcom": sorted(["Financial Accounting", "Business Economics", "Corporate Accounting","Cost Accounting", "Financial Management", "Income Tax", "Auditing", "Business Statistics", "Banking"]),
    "Msc": sorted(["Advanced Mathematics", "Research Methodology", "Statistics", "Specialization Electives", "Dissertation"]),
    "Mca": sorted(["Advanced Java", "Python", "Cloud Computing", "Data Structures", "DBMS", "Artificial Intelligence", "Software Engineering", "Computer Networks"]),
    "Mcom": sorted(["Advanced Accounting", "Corporate Finance", "Business Economics", "Taxation", "Auditing", "Financial Management", "Research Methodology"]),
    "Ma": sorted(["Research Methodology", "Advanced Sociology", "Political Theory", "History", "Economics", "Psychology", "Dissertation"])
}
# junior clg class
class junior_clg:
    def __init__(self,name,stud_class,stream,id):
        self.name = name
        self.stud_class = stud_class
        self.stream = stream
        self.id = id
        self.subject = sub_dict[self.stream]
        self.file_json()

    # database junior college
    def file_json(self):
        with open(path,'r') as f:
                file_data = json.load(f)
        if any(student["name"] == self.name or student['id'] == self.id for student in file_data["students"].values()):
            print("Student exists")
        else: 
            global student_no
            student_no = "student" + str(file_data["stud_count"])
            file_data["stud_count"] += 1
            file_data["students"][student_no] = {
                "name":self.name,
                "class":self.stud_class,
                "stream":self.stream,
                "id":self.id,
                "subject":self.subject
            }
            with open(path,'w') as f:
                json.dump(file_data,f,indent=3)
            print("Admisson Successful")

    # display info junior college
    def display(self):
        trys = 1
        while trys<=3:
            verification = input("enter your id:- ")
            if verification != self.id:
                trys += 1
                continue
            else:
                print(f"\nName:-{self.name}\nStream:-{self.stream }\n{self.id}\nSubjects:-{self.subject}")
 
# UG class
class ug_class(junior_clg):
    def __init__(self,name,year,course,id):
        self.name = name
        self.year = year
        self.course = course
        self.id = id
        self.subject = sub_dict[self.course]
        self.file_json()

    # database of UG and PG
    def file_json(self):
        with open(path,'r') as f:
            file_data = json.load(f)
        if any(student["name"] == self.name or student['id'] == self.id for student in file_data["students"].values()):
            print("Student exists")
        else:
            student_no = "student" + str(file_data["stud_count"])
            file_data["stud_count"] += 1
            file_data["students"][student_no] = {
                "name":self.name,
                "year":self.year,
                "course":self.course,
                "id":self.id,
                "subject":self.subject
            }
            with open(path,'w') as f:
                json.dump(file_data,f,indent=3)
            print("Admisson Successful")

    # display info UG and PG
    def display(self):
        trys = 1
        while trys <=3 :
            verification = input("enter your id:- ")
            if verification != self.id:
                trys += 1
                continue
            else:
                print(f"\nName:- {self.name}\nCourse:- {self.course }\nYear:- {self.year}\nId:- {self.id}\nSubjects:- {self.subject}")

# pg class
class pg_class(ug_class):
    def __init__(self,name,year,course,id):
        super().__init__(name,year,course,id)


def assigner(name,year,course,id,level):
    student_no = "student" + str(data["stud_count"])
    if level == "pg":
        student_obj = pg_class(name,year,course,id)
    else:
        student_obj = ug_class(name,year,course,id)
    student_obj.display()


# junior class assigner
def jun_obj():
    while True:
        try:
            name = input('Enter your name:- ').title()
            if not name:
                print("INVALID NAME")
                continue
            std = input("Enter your class from (11th and 12th) :- ").lower()
            if std not in ["11th","12th"] or not std:
                print("INVALID STANDARD or CLASS")
                continue
            id = "KNC" + str(random.randint(10000,1000000)) + "JnClg7809"
            print(f"your id is:- {id}")
            stream = input("choose your stream from [General Science, Computer Science, Commerce, Arts]:- ").title()
            if stream not in ["General Science", "Computer Science", "Commerce", "Arts"] or not stream:
                    print("INVALID INPUT")
                    continue
            prev_marks = int(input("enter your previous class percentage:- ").replace("%",""))
            if prev_marks < 0 or prev_marks > 100:
                print("MARKS NOT ACCEPTABLE")
                continue
            else:
                if prev_marks <= 45:
                    section = "E"
                elif prev_marks <= 60:
                    section = "D"
                elif prev_marks <= 70:
                    section = "C"
                elif prev_marks <= 80:
                    section = "B"
                elif prev_marks <= 100:
                    section = "A"
                else:
                    print("MARKS NOT ACCEPTABLE")
                    continue
            stud_class = std + " " + section
            student_no = junior_clg(name,stud_class,stream,id)
            student_no.display()
            print("admission successful")
        except ValueError as e:
            print("VALUE ERROR",e)
            continue


# ug class assigner
def ug_obj():
    while True:
        try:
            name = input('Enter your name:- ').title()
            if not name:
                print("INVALID NAME")
                continue
            year = "1st"
            id = "KNC" + str(random.randint(10000,1000000)) + "UG7089"
            print(f"your id is:- {id}")
            course = input("choose your course from range [Bsc Cs, Bsc Ds, Bsc Nursing, Bca, Ba, Bcom]:- ").title()
            if course not in ['Bsc Cs', 'Bsc Ds', 'Bsc Nursing', 'Bca', 'Ba', 'Bcom']:
                print("INVALID INPUT")
                continue
            assigner(name,year,course,id,level)
            break
        except ValueError as e:
            print("VALUE ERROR",e)
            continue

#pg class assigner
def pg_obj():
    while True:
        try:
            name = input('Enter your name:- ').title()
            if not name:
                print("INVALID NAME")
                continue
            year = "1st"
            id = "KNC" + str(random.randint(10000,1000000)) + "pB2oo2zq"
            print(f"your id is:- {id}")
            course = input("choose your course from range [Msc, Mca, Mcom, Ma]:- ").title()
            if course not in ['Msc','Mca','Mcom','Ma']:
                print("INVALID INPUT")
                continue
            assigner(name,year,course,id,level)
            break
        except ValueError as e:
            print("VALUE ERROR",e)
            continue

# object creation
with open(path,'r') as f:
    data = json.load(f)
while (len(data["students"]) <= data["total_seats"]):
    try:
        while True:
            level_dict = {
                "junior college":jun_obj,
                "ug":ug_obj,
                "pg":pg_obj
            }
            level = input("in which u want to take admission in ['Junior college','UG','PG']:- ").strip().lower()
            if level not in level_dict or not level:
                print("INVALID CHOICE")
                continue
            level_dict[level]()
    except ValueError as e:
        print("VALUE ERROR",e)
        continue