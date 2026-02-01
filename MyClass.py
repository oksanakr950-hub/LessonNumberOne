class Student:
    def __init__(self, name, height, age, mark):
        self.name = name
        self.height = height
        self.age = age
        self.mark = mark


Mila = Student(name="Mila", height=167, age=13, mark=12)
print(Mila.name, Mila.height, Mila.age, Mila.mark)

Kyrylo = Student(name="Kyrylo", height=152, age=12, mark=12)
print(Kyrylo.name, Kyrylo.height, Kyrylo.age, Kyrylo.mark)

Oksana = Student(name="Oksana", height=172, age=12, mark=12)
print(Oksana.name, Oksana.height, Oksana.age, Oksana.mark)

Alina = Student(name="Alina", height=162, age=13, mark=12)
print(Alina.name, Alina.height, Alina.age, Alina.mark)