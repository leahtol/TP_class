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


    
if __name__=="__main__":
    try:
        classe = Class("P20")
        student = Student("Matthieu", "Mazière")
        classe.add_student(student)
        new_student = classe.get_student("Matthieu", "Mazière")
        assert student == new_student
        new_student = classe.get_student("Jérôme", "Adnot")
        assert new_student is None
    except Exception as e:
        print("OOPS - Something's wrong")
        print(f"Error message : {e}")
    else:
        print('Congrats ! Your implementation works !')

