"""
OOP - Object Oriented Programming
It is a programming approach in which we organize code 
using classes and objects.

OOP helps us write code that is reusable, organized, secure
and easier to maintain.

Q. What is Class and an Object?

Class - A blueprint or template used to create objects.
Object - An instance of a classes

Class- A class is collection of objects. Classes are blueprints
for creating objects. A class defines a set of attributes
and methods that the created objects(instance) can have.
- Classes are created by keyword class.
- Attributes are the variables that belong to a class
- Attributes are always public and can be accessed using the
  dot(.) operator. Example: Myclass.Myattribute

Object
- An object is an instance of a Class. It represent a specific
  implementation of the class and holds its own data.

For example, Car is class and Honda car or Tata car can 
be objects of that class.

------------------------
class Car:
    def start(self):
        print('Car is starting')

# Creating an object
c1 = Car()

# Calling the method
c1.start()

----------------------------

class Car:
    
    # Properties
    doors = 4
    wheels = 4
    engine = 'quadrajet'
    maker = 'BMW'

# behaviour/action
# method - function written inside a class

    def start_engine(self):
        print('Engine Started')
   

# to execute above plan we need an object
# To create an object we need to call class

d = Car()  # here d is object

# Object - It is an Instance of a class, means using an object
# user can access members of a class, outside it.
d.start_engine()
print(d.doors)
print(d.wheels)

-------------------------

What is self?

self is a reference variable inside a method declaration
It helps user to access members of a class inside a method.
Also it helps the objects to access the members associated
with self. 

We use it to access the object's variables and methods inside
the class.

Q. Why do we use self?
We use self to store and access data bellonging to a 
particular object.



Global variable - which we can access inside a class, inside 
a method and outside the class as well

Recursion :
It is a property of a function in which
function call itself again n again
But in python we have recursion limit of
1000 iterations, if that call exceeds then
u will get RecursionError


Object :
Object is a reference variable which helps 
u to access members of a class outside
Self is a reference variable which helps
u to access members of a class inside a
method

Q. Why to use/declare a self?
Self is used to access the members of the class
inside a method

Constructor - class calling
Q. what is the purpose of constructor?
A constructor is a special method in a class that is
automatically called when an object of the class is created.
It is used to initialize the attributes of the class and 
set up any necessary state for the object.
The constructor allows you to define default values for the
object's properties and perform any setup tasks.

What is Dunder method?
Dunder method is a special method in python which is used to 
perform some special operations.
Magic methods are also known as 'dunder' methods because they 
have double underscores at the beginning and end of their
 names.

 
We can pass values through a constructor
Ex.

class sample:
    def __init__(self,name):
        self.name = name
        print('Name is:', self.name)
s1 = sample('Suraj')
# u can access instance variable using object as well 
print('Using object:' ,s1.name)

------------------

# How to pass an argument to method class 
# sample:
# creating an object of the class, calling the
# method with arguments


OOP Pillars:
1. Inheritance
2. Encapsulation
3. Polymorphism
4. Abstraction

1. Inheritance:
- It is a way of creating a new class for using details of
an existing class
- It is used for building a Parent Child relationship between
classes
- Existing class is a Parent class
- new class is a child class --derived class

Example:


# Parent class
class Father:
    atm_pin = 1234

    def car(self):
        print('Fathers Car is BMW')

class Child(Father): 
    # Child class is inheriting members of 
    # Father/Parent class
    pass

c1 = Child()
print(c1.atm_pin)
c1.car()

----------

Method Overriding

Method Overriding occurs when a child(subclass) defines a
method with the same name, parameters, and return type as
a method in its parent(superclass). When you call the method
on a subclass object, the subclass version is executed,
replacing(overriding) the parent's version.

key points:
- Used to customize or extend the behaviour of inherited methods.
- Decide at runtime (runtime polymorphism)
- You can still call the parents method using super().

Inheritance Types:
1. Single Inheritance
2. Multiple Inheritance
3. Multilevel Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance

2. Encapsulation: Data hiding is the main concept of 
encapsulation. 
It restricts direct access to some of an object's components,
 which can prevent the accidental modification of data. 
 In Python, encapsulation is implemented using 
 private and 
 protected access modifiers.

 But Python does not have strict access modifiers like 
 some other languages (Public, Private, Protected). 
 Instead, it uses underscore conventions to 
 indicate the intended level of access.
---------------------------
class Test:
    a = 100 # public variable
    _b = 200  # protected variable
    __c = 300  # private variable


t1 = Test()
print(t1.a)  # Public access
print(t1._b)  # Protected access
#print(t1.__c)  # Private access

# To access the private variable, 
# you can use name mangling: _className___variableName
print(t1._Test__c)  # Accessing private variable using name mangling 

3. Polymorphism: Poly(many) + Morphism (Forms)
One norm with multiple forms. 
Definition: It is the ability of a function, object or method 
to take on many forms. It allows us to define methods in
the child class with the same name as defined in their
parent class. 
It is the ability of an object to take on many forms. 
---------------------------------------------
Polymorphism = Overloading

What is Overloading?
When a class contains a same method/constructor/operator with 
different set of arguments then it should show a different 
behaviour

In overloading we have 3 types
1. Operator Overloading - YES
---------------
# lets take some examples of Operator Overloading
# addition of 2 numbers
print(100 + 200)

# addition of 2 str (Concatenation)
print('100' + '200')

# addition of 2 lists (Concatenation)
print([1,2,3] + [10,20,30])
----------------------------
2. Method Overloading - NO
3. Constructor Overloading- NO
---------------------------------------
2. Method Overloading - Is not possible
Why?
Ans: # Python calls last recent method only

class Sample:
    def add(self,a,b):
        return a+b
    
    def add(self, x,y,z):
        return x+y-z

    def add(self,p):
        return p+100

s1 = Sample()
# Python calls last recent method only
print(s1.add(90))

print(s1.add(1,2,3)) # you will get error


4. Abstraction: Information Hiding


Exception Handling
===================================================
Exception hanlding= Error Handling
------------------------------------
As python is interpreted language, so if problem is at the top then
rest of the code will not be executed

Example:
print(100/0)
print('hello')
a = [1,2,3,4]
for i in range(3):
    print('suraj')

In above example first line is error prone- rest of the python code
will not be executed. So handle this problem we have exception handling
in python. 
------------------------------------------------
How to handle the error??
- In python we have 4 different blocks
try: # compulsory
    //code to test
except: # compulsory
    //handle error here
else:  # optional
    // if there is no error 
finally: # optional
    // will execute always- irrespective of the exception
    // means either exception  occurs or nt- finally block will be execute

Exception handling: is used to hide run time error 
and make our code more user friendly.


Example: 
try:
    num = int(input('enter new value:'))
    print(100/num)
except:
    print('Error occured.!!!')
    num = int(input('enter new value:'))
    print(100/num)

print('hello')
a = [1,2,3,4]
for i in range(3):
    print('suraj')
-----------------
# Named Exception handling
try:
    num = int(input('enter new value:'))
    print(100/num)
except ZeroDivisionError as  msg:
    print('Error occured-',msg)
    num = int(input('enter new value:'))
    print(100/num)
except ValueError as msg:
    print('Error:',msg)
    print(100/50)

------------------------

#  how to handle multiple errors in single except
class Sonali(Exception):
    def __init__(self,msg):
        self.msg =msg
        
# Named Exception handling
try:
    num = int(input('enter new value:'))
    if num <0:
        raise Sonali('Maza Exception')
except Sonali as  msg: # As Exception is a Parent/Base class
    # it can handle all exceptions
    print('Error occured-',msg)
    num = int(input('enter new value:'))
    print(100/num)

--------------------------------

Generate an Exception-
To generate an exception we have raise keyword

raise Exception('This is my own error')
----------------------------
Example: UPI payment

balance = 5000
try:
    amount = float(input('Enter the amount to send:'))

    if amount > balance:
        raise ValueError('Insufficient Balance')
    
    # if above condition  is nt True then continue
    balance -= amount
    print('Payment Sucessfull')
    print('Remaining Balance:Rs.',balance)
    
except ValueError as msg:
    print('Payment Failed:',msg)

----------------------------


"""

