## Now we will create class using the Constructor method( i.e., using "__init__")
## First instance inside the class is "self" which is used to refer to the instance of the class and it is used to access the variables and methods of the class. This is the default convention used in python but we can use any name instead of "self" but it is not recommended to do so.
## After "self" we can initialise the other orguments that we want to use in our class. We can also set default values for the arguments in the constructor method.


class Employee:

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"

    def fullname(self):
        return "{} {}".format(
            self.first, self.last
        )  ### This is a method which will return the full name of the employee when called. This is how we can create a method in our class.


emp_1 = Employee("Aayush", "Jha", 50000)
emp_2 = Employee("Rishu", "jha", 500000)

print(
    emp_1.fullname()
)  ## We use parantheses since this is a method and not an attribute. If we do not use parantheses then it will return the method itself and not the result of the method.

print(Employee.fullname(emp_1))


# print(
#     emp_1.fullname()
# )  ## We use parantheses since this is a method and not an attribute. If we do not use parantheses then it will return the method itself and not the result of the method.

# print(emp_1)
# print(emp_2)
# print(emp_1.email)
# print(emp_2.email)


## Everything that we have defined till now like the name, email and pay are called the attributes of our class.


## Now suppose we want to do some action in our class so for that we can add some methods in our class.


## Now suppose we need to do some action like display the full name of the employee so one way to do this manually is as following :-

# print("{} {}".format(emp_1.first, emp_1.last))        ## Since we are calling the function so we do not put '='
