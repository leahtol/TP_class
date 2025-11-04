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

    #def load_grades_from_file(self, filename: str):




    
if __name__=="__main__":
    
    try:
        classe = Class("P1920")
        classe.load_students_from_file('documents/classe.csv')
        if len(classe) != 38:
            raise Exception('OOPS - There is an issue in your load_from_file method')
    except Exception as e:
        print("OOPS - Something's wrong")
        print(f"Error message : {e}")
    else:
        print('Congrats ! Your implementation works ! ')