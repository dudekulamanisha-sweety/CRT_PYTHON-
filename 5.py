class Student:
    def __init__(self,name,age): 
        self.name = name
        self.age = age
    def display(self,name,age):
        print("Name",name)
        print("Age",age)
Student1 = Student("Alice",20)
Student1.display("beguam",20)