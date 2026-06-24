class Student:
    major = "CS"

    def __init__(self, name):
        self.name = name


s1 = Student("John")
s2 = Student("David")

print(s1.major)
print(s2.major)

print(s1.name)
print(s2.name)

Student.major = "Math"
print(s1.major)
print(s2.major)

s1.major = "English"
print(s1.major)
print(s2.major)