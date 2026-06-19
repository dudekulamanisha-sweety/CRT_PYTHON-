class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)

student1 = Student("manisha begum", 20, 85)
student2 = Student("sweety", 19, 92)

student1.display()

print("manisha begum")

student2.display()

print("sweety")
