## Today we will learn about the difference between the regular method, class method and static method.
## For changing a regular method into a class method we will use a decorator called @classmethod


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

    @classmethod
    def set_raise_amt(cls, amount):
        cls.raise_amount = amount

    @classmethod
    def from_string(cls, emp_str):
        first, last, pay = emp_str.split("-")
        return cls(first, last, int(pay))

    @staticmethod
    def is_workday(day):
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True


emp_1 = Employee("Aayush", "Jha", 50000)
emp_2 = Employee("Rishu", "jha", 500000)


import datetime as dt

my_date = dt.date(2026, 2, 25)

print(Employee.is_workday(my_date))

# Employee.set_raise_amt(
#     1.06
# )  # This changes the value of raise amount of the entire class since by default it automatically takes the first instance as class.
# Also this is same as saying Employee.raise_amt = 1.06. We can run the class method using the instance too. For eg. we can run :-

# emp_1.set_raise_amt(1.07) ## This will also change the value not just for the instance but for the entire class.

# print(Employee.raise_amount)
# print(emp_1.raise_amount)
# print(emp_2.raise_amount)


# print(
#     Employee.__dict__
# )  ## This allows us see the dictionary of the class which contains all the attributes and methods of the class. This is a built-in attribute which is used to see the dictionary of the class.
# print(
#     emp_1.__dict__
# )  ## This allows us to see the dictionary of the instance which contains all the attributes and methods of the instance. This is a built-in attribute which is used to see the dictionary of the instance.

# # Employee.raise_amount = 1.05  ##### By doing this we can change the raise amount of the entire class (so we can change the value of the entire class by changing the value of the class variable.)


# # emp_1.raise_amount = 1.06  ## We can also change the value of an instance by changing the value of the class variable for that instance.

# print(emp_1.pay)
# emp_1.apply_raise()  # Earlier this returned None since we were not returning anything from the method but now since we are updating the pay attribute of the employee in the method, so it will return the updated pay of the employee after applying the raise.
# ## This will apply the raise to the employee and update the pay attribute of the employee.
# print(emp_1.pay)

# print(
#     emp_1.raise_amount
# )  # So instances don't contain the attribute or rather the class variable . But they acess it from the class itself so it runs without any error.


# print(Employee.num_of_amount)


# We can use class methods as alternative constructors what we mean by it is that we can use class method to provide multiple ways of creating our objects

# for example we can pass an string and create a new object.

# emp_str_1 = "Johm-Doe-30000"
# emp_str_2 = "John-Wick-40000"

# # first, last, pay = emp_str_1.split("-")  # This tells python to split the string at "-"

# new_emp_1 = Employee.from_string(emp_str_1)

# print(new_emp_1.email)
# print(new_emp_1.pay)
