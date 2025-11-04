from collections import defaultdict

class Student:
    def __init__(self, first_name: str, last_name: str):
        self.first_name=first_name
        self.last_name=last_name
        self.matiere={}
        pass
    def __repr__(self):
            return f"{self.first_name} {self.last_name}, grades: {self.matiere}"
    
    def add_grade(self,topic: str, grade: float):
        self.topic=topic
        self.grade=grade
        if self.topic in self.matiere.keys():
            self.matiere[self.topic].append(self.grade)
        else:
            self.matiere[self.topic]=[self.grade] 

try:
    student = Student("Achille", "Talon")
    student.add_grade("History", 10.)
    student.add_grade("History", 12.)
except Exception as e:
    print('OOPS - There is an issue in your add_grade method.')
    print(f"Error message : {e}")
else:
    print(student,'Congrats ! Your implementation works !')
