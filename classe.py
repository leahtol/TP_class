from student import Student

class Class:
    def __init__(self, classname: str):
        self.classname = classname
        self.students = {}   # dict fullname -> Student

    def add_student(self, student: Student):
        fullname = f"{student.first_name} {student.last_name}"
        self.students[fullname] = student

    def __len__(self):
        return len(self.students)

    def __repr__(self):
        return f"Class {self.classname} - {len(self)} student(s)"
    def get_student(self,first_name: str, last_name: str):
        fullname = f"{first_name} {last_name}"
        if fullname in self.students.keys():
            return(self.students[fullname])
        else:
            return(None)
    def load_students_from_file(self, filename: str):
        with open(filename, 'r') as file:
            for line in file:
                first_name, last_name= line.strip().split(',')
                student= Student(first_name, last_name)
                self.add_student(student)

    def load_grades_from_file(self, filename: str):
        with open(filename, 'r') as file:
            for line in file:
                first_name, last_name,matiere,liste_note= line.strip().split(',')
                
                




    
try:
    classe = Class("P1920")
    classe.load_students_from_file('documents/classe.csv')
    classe.load_grades_from_file('documents/grades.csv')
    assert classe.get_student("Albert", "Einstein").compute_average("Physics") == 13.25
    assert classe.get_student("Richard", "Feynman").compute_average("Physics") == 12.
    assert classe.get_student("Pierre", "Curie").compute_average("Scubadiving") == 9.5
except Exception as e:
    print("OOPS - Something's wrong")
    print(f"Error message : {e}")
else:
    print('Congrats ! Your implementation works ! ')