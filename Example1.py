## For creating an empty class use "Pass"
class Employee:
    pass


emp_1 = Employee()
emp_2 = Employee()

print(emp_1)
print(emp_2)

## So "Employee" is a class variable and emp_1 and emp_2 is instance variable

## Now we are creating various instances for our class
emp_1.first = "Aayush"
emp_1.last = "Jha"
emp_1.email = "Aayush.Jha@gmail.com"
emp_1.pay = 50000


emp_2.first = "rishu"
emp_2.last = "jha"
emp_2.email = "rishu.jha@gmail.com"
emp_2.pay = 60000

print(emp_1.email)
print(emp_2.email)
