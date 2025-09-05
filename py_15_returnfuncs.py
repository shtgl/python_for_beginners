# VERSION 1
class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname

    def studentInfo(self):
        print(f"{self.fname}, {self.lname}")

class Student(Person):
    pass

student1 = Student("John", "Doe")

# THE PRINTED OUTPUT OF THE FUNCTION THAT PRINTS SOMETHING ALSO RETURNS NONE
print(student1.studentInfo())


# VERSION 2
class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname

    def studentInfo(self):
        return f"{self.fname}, {self.lname}"

class Student(Person):
    pass

student1 = Student("John", "Doe")

# THE PRINTED OUTPUT OF THE FUNCTION THAT PRINTS SOMETHING WITHOUT RETURNING NONE
print(student1.studentInfo())