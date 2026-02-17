## Now we will create class using the Constructor method( i.e., using "__init__")
## First instance inside the class is "self" which is used to refer to the instance of the class and it is used to access the variables and methods of the class. This is the default convention used in python but we can use any name instead of "self" but it is not recommended to do so.
## After "self" we can initialise the other orguments that we want to use in our class. We can also set default values for the arguments in the constructor method.


class Employee:

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"


emp_1 = Employee("Aayush", "Jha", 50000)
emp_2 = Employee("Rishu", "jha", 500000)

print(emp_1)
print(emp_2)
print(emp_1.email)
print(emp_2.email)
