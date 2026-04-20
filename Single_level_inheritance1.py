"""🔹 1. Single-Level Inheritance (Parent → Child)

Person → Student

Person → attributes: name, age

Student → attributes: student_id, course

Methods: display details of the student.

Employee → Manager

Employee → attributes: name, salary

Manager → attributes: department

Methods: work() for Employee, manage() for Manager.
"""



class Person:
    def __init__(self,name, age):
        self.name = name
        self.age =age
class Student(Person):
    def __init__(self, Student_id, course, name, age):
        self.Student_id = Student_id
        self.course = course
        super().__init__(name,age)#super keyword automatically binds it 
    def display(self , server): #all those attributes are already stored in the  obkect we dont need to pass
        print(self.Student_id,self.name, self.course,self.age,server)
    #self tells which onject attributes to be used and self tells that use the current object attribute     

Student1 = Student(1, "Computer science", "Sahil", 23)
Student1.display("PRE-PROD")