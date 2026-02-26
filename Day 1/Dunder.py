class Employee:
  raise_amt=1.04

  def __init__(self,first,last,pay):
    self.first=first
    self.last= last
    self.pay=pay
    self.email = first+'.'+last+'@gmail.com'

  def fullname(self):
    return '{} {}'.format(self.first,self.last)


  def apply_raise(self):
    self.pay = int(self.pay *self.raise_amt)


  def __repr__(self):                       # We use this dunder method to return a string which is a representation of the object which can be used to recreate the object. This is used for debugging and development. This is more for developers.
    return "Employee('{}', '{}', {})". format(self.first,self.last,self.pay)


  def __str__(self):                       # We use this dunder method to return a string which is a nice and readable representation of the object which is more for end users.
    return '{} - {}'. format(self.fullname(), self.email)

  def __add__(self,other):                # This will return the combined salary of both the employees.
    return self.pay+other.pay             # If we didn't have this method then python wouldn't know what to add and since strings can't be added together like number so it will give us an error

  def __len__(self):
    return len(self.fullname())


emp_1 =Employee('A','J',50000)
emp_2= Employee('R','J',60000)


print(emp_1.fullname())
print(len(emp_1))
# print(emp_1 + emp_2)

# print(emp_1)
# print(repr(emp_1))
# print(str(emp_1))

# print(emp_1.__repr__)
# print(emp_1.__str__)



## Various Other Dunder Methods

# We can print the sum of two numbers in the following ways :-
#1.
# print(1+2)
# Both return the same answer
#2.
# print(int.__add__(1,2))               # For accessing integer addition

## For strings we use the following :
# 1.
# print("A"+"B")
# Both return the same result
#2.
# print(str.__add__("A","B"))

##Method for finding the length of a string:-
#1.
# print(len("text"))
#2.
# print("text".__len__())
