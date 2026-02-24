#Today We will learn about inheritance.

#Inheritance allows us to create subclasses and get the functionality of the parent class and then overwrite it or create new functionality without affecting the parent class.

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

class Developer(Employee):                ## This is how we create a subclass. We put paranthesis to show it is a subclass and then inside the paranthesis we enter the class from which we have to inherit from.
  raise_amt = 1.10                        ## This is called method resolution order.
  #By changing the raise amount in our subclass it didn't had any effect on the parent class. But making any change in the parent class has an effect on the subclass.

  def __init__(self,first,last,pay, prog_lang):
    super().__init__(first,last,pay)            #This is one way of calling the parents.
    # Employee.__init__(self,first,last,pay)     ## This is another way of calling the parents.Since we already defined first,last and pay in the parents class so it will just call and inherit it.
    self.prog_lang=prog_lang


class Manager(Employee):
  def __init__(self,first,last,pay,Employees=None):
    super().__init__(first,last,pay)
    if Employees is None:
      self.Employees = []
    else:
      self.Employees = Employees

  def add_emp(self,emp):                #Method to add employee to the list of employees under the manager.
    if emp not in self.Employees:
      self.Employees.append(emp)

  def remove_emp(self,emp):             #Method to remove employee from the list of employees under the manager.
    if emp in self.Employees:
      self.Employees.remove(emp)

  def print_emps(self):
    for emp in self.Employees:
      print('-->', emp.fullname())



#This is called intiantiating.
dev_1 = Developer('A','J',50000,'python')       # Now since we have added the prog_lang attribute to developer so it will be accepting one prog_lang attribute too.
dev_2 = Employee('R','J',60000)
dev_3= Developer('S','J',70000,'JAVA')

mgr_1= Manager('A','k',90000,[dev_1])


# print(mgr_1.email)

# mgr_1.add_emp(dev_2)              # This is how we can add an employee
# mgr_1.remove_emp(dev_2)           # This is how we can remove an employee

# mgr_1.print_emps()

# print(help(Developer))        ## Very useful code . Allows us to visualise how inheritance is actually happening.

# print(dev_1.email)
# print(dev_2.email)
# print(dev_1.prog_lang)




# print(Developer.__dict__)

# print(dev_1.pay)
# dev_1.apply_raise()
# print(dev_1.pay)

# print(dev_2.pay)
# dev_2.apply_raise()
# print(dev_2.pay)

print(isinstance(mgr_1,Manager))        # Tells us if something is an instance of a class or not

print(issubclass(Manager,Employee))

