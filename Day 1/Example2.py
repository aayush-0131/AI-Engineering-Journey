## Now we will create class using the Constructor method( i.e., using "__init__")
## First instance inside the class is "self" which is used to refer to the instance of the class and it is used to access the variables and methods of the class. This is the default convention used in python but we can use any name instead of "self" but it is not recommended to do so.
## After "self" we can initialise the other orguments that we want to use in our class. We can also set default values for the arguments in the constructor method.


class Employee:

    num_of_amount = 0
    raise_amount = 1.04  ## This is a class variable which is shared by all the instances of the class. This variable is used to store the raise amount for the employees and it is shared by all the instances of the class.

    def __init__(self, first, last, pay):
        self.first = first  ## these self.first, self.last are instance variables which are used to store the values of the instance of the class. These variables are unique for each instance of the class.
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"

        Employee.num_of_amount += 1

    def fullname(self):
        return "{} {}".format(
            self.first, self.last
        )  ### This is a method which will return the full name of the employee when called. This is how we can create a method in our class.

    # def apply_raise(self):
    #     self.pay = int(
    #         self.pay * 1.04
    #     )  ## Self is an instance which automatically get's taken up by default.

    def apply_raise(self):
        # self.pay = int(self.pay * Employee.raise_amount)                  We can use any of these two methods. Either we can access class variable using the class name or we can use the self instance to access it. Both works fine.
        self.pay = int(self.pay * self.raise_amount)


emp_1 = Employee("Aayush", "Jha", 50000)
emp_2 = Employee("Rishu", "jha", 500000)

# print(
#     emp_1.fullname()
# )  ## We use parantheses since this is a method and not an attribute. If we do not use parantheses then it will return the method itself and not the result of the method.

# print(Employee.fullname(emp_1))

Employee.raise_amount = 1.05  ##### By doing this we can change the raise amount of the entire class (so we can change the value of the entire class by changing the value of the class variable.)


emp_1.raise_amount = 1.06  ## We can also change the value of an instance by changing the value of the class variable for that instance.

print(emp_1.pay)
emp_1.apply_raise()  # Earlier this returned None since we were not returning anything from the method but now since we are updating the pay attribute of the employee in the method, so it will return the updated pay of the employee after applying the raise.
## This will apply the raise to the employee and update the pay attribute of the employee.
print(emp_1.pay)

print(
    emp_1.raise_amount
)  # So instances don't contain the attribute or rather the class variable . But they acess it from the class itself so it runs without any error.


print(Employee.num_of_amount)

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
