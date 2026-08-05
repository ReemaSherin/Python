--------- Defining Functions ---------
# def  say_hello():
#     print("Welcome to Python")
# say_hello()

# def  add(a,b):
#     m=a+b
#     print(m)
# add(2,3)

# def  ntg(name):
#     a={name}
# ntg("reema")

# def  area_of_rectangle(length, width):
#     mul=length*width
#     print(mul)
# area_of_rectangle(3,4)

---------Parameters -------------

# def  multiple(n):
#     mul=a*b*c
#     print(mul)
# multiple(2,3,4)

# def describe_pet(animal, name):
#     print(f"My animal {animal} is named {name}")
# describe_pet("giraffe","siraj")

# def greet(name, age):
#     print(f"Hello {name}, you are {age} years old.")
# greet("Alice")

# def power(base, exponent):
#     p=base**exponent
#     print(p)
# power(2,3)

# def full_name(first, middle, last):
#     print(first+" "+middle+" "+last)
# full_name("M","Reema","Sherin")

-----------Positional Arguments ----------------

# def intro(name, city, hobby):
#     print(f"My name is {name}.I live in {city}.My hobby is playing {hobby}.")
# intro("reema","Guntur","Badminton")
# intro("Sherin","Vadlamudi","Cricket")

# def subtract(a, b):
#     print(a-b)
# subtract(10,3)
# subtract(3,10)

# def bio(first_name, last_name, age):
#     print(first_name+" "+last_name,age)
# bio("reema","sherin",18)

# def bio(first_name, last_name, age):
#     print(first_name+" "+last_name,age)
# bio("reema","sherin",18,26)
# (Type Error: bio() takes 3 positional arguments but 4 were given)

-------------Keyword Arguments ----------------

# def send_email(to, subject, body):
#     print(f"This is the mail to {to}.The subject is about {subject}.And the body {body}.")
# send_email(subject="Nothing just chumma",to="Sreeja",body="Be Happy")

# def create_profile(username, email, age):
#     print(f"username:{username}")
#     print(f"email:{email}")
#     print(f"age:{age}")
# create_profile(username="reshe",email="reshe@gmail.com",age=20)

# def book_ticket(name,fr,to,ticket):
#     print(f"name:{name}")
#     print(f"travelling from {fr} to {to}")
#     print(f"No.of tickets are {ticket}")
# book_ticket(name="Alice",fr="Delhi",to="Mumbai",ticket=2)

---------------Default Parameters --------------------------

# def power(base,exponent=2):
#     print(base**exponent)
# power(3)
# power(2,3)

# def connect(host, port=3306, protocol='TCP'):
#     print(f"This host {host} on port {port} having secure protocal {protocol}")
# connect("localhost")
# connect("192.168.1.1", 8080)
# connect("8.8.8.8", 53, "UDP")
# connect("database.internal", protocol="UDP")
# connect(host="://service.com", protocol="HTTP", port=443)
# connect(host="10.0.0.5", port=22, protocol="SSH")

# def discount_price(price, discount=10):
#     print((1-discount/100)*price)
# discount_price(100)
# discount_price(200,20)

# def multiply_all(*args):
#     ts=1
#     for num in args:
#         ts=ts*num
#     print(ts)
# multiply_all(1,2,3)

--------------Arbitrary Parameters ------------

# def multiply_all(*args):
#     pr=1
#     for n in args:
#         pr*=n
#         print(pr)
# multiply_all(1,2,3)

# def display_tags(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")
# display_tags(name="ree",age=18)

# def describe_person(name, *hobbies):
#     print(f"My name is {name} and my hobbies are {hobbies}")
# describe_person('reema','badminton','throwball')

# def f(*args):
#     print(type(args))
# f(1,2,3)

# def create_html_tag(tag, **attributes):
#     result = "<" + tag
#     for key, values in attributes.items():
#         result += f" {key}='{values}'"
#     result += ">"
#     print(result)
# create_html_tag('a', href='https://python.org', target='_blank')

# def mixed(a, b, *args, **kwargs):
#     print("a =", a)
#     print("b =", b)
#     print("args =", args)
#     print("kwargs =", kwargs)
# mixed(29,30,'dancing','badminton',name='sreeja',age=21)

---------------- Function References - --------------
# count=len
# list_l=["Reema","Pravi","Harshi"]
# s=count(list_l)
# print(s)

# def run_twice(func, value):
#     print(func(func(value)))
# def add(x):
#     return x+5
# res=run_twice(add,5)
# print(res)

# def upp(s):
#     print(s.upper())
# def low(s):
#     print(s.lower())
# def title(s):
#     print(s.title())
# fun={'upper':upp,'lower':low,'title':title}
# text=input("Enter the text: ")
# ch=input("upper/lower/title : ")
# if ch in fun:
#     res=fun[ch](text)
#     print(res)
# else:
#     print(invalid)

# def  make_multiplier(m):
#     def multiplybyanynumber(n):
#         return m*n
#     return multiplybyanynumber
# res=make_multiplier(3)
# print(res(2))

# Can you store the same function under multiple names in a dictionary? Test it and explain what happens.
# Yes, you can store the same function under multiple names in a dictionary. All those keys will point to the same function object.
# def greet(name):
#     return "Hello " + name
# functions = {
#     "g1": greet,
#     "g2": greet,
#     "welcome": greet
# }
# print(functions["g1"]("Reema"))
# print(functions["g2"]("Reema"))
# print(functions["welcome"]("Reema"))
# print(functions["g1"] is functions["g2"])

----------------- Lambda Function - -----------------------

# cube=lambda x: x*x*x
# print(cube(3))

# x=int(input())
# y=int(input())
# fun=lambda x,y:x if x>y else y
# print(fun(x,y))

# fun= lambda n:n%2==0
# print(fun(4))
# print(fun(3))

# list1=[(1,'banana'),(2,'apple'),(3,'cherry')]
# list1.sort(key=lambda s:s[1])
# print(list1)

# def square(n):
#     return n * n
# cube = lambda x: square(x)
# print(cube(3))

# Only one expression is allowed
# Cannot have a function name (anonymous function)
# Limited readability and documentation
-----------------Higher order functions - ------------
----map, reduce, filter -------
# c=[210,230,300]
# def cel(c):
#     f=(c*(9/5)+32)
#     return f
# k=list(map(cel,c))
# print(k)

# l=[[1,2],[3,4],[5,6]]
# f=list(map(lambda x:x+[5],l))
# print(f)

# l="Hello"
# def find_asc(l):
#     asc=[]
#     for ch in l:
#         a=ord(ch)
#         asc.append(a)
#     print(asc)
# k=list(map(find_asc,l))
# print(k)

# from functools import reduce
# l= ['cat', 'elephant', 'dog', 'rhinoceros']
# k=reduce(lambda x,y: x if len(x)>len(y) else y,l)
# print(k)

# from functools import reduce
# l=[1,2,3,4,5]
# k=reduce(lambda x,y: x*y,l )
# print(k)

# from functools import reduce
# nums=[1,2,3,4]
# k=reduce(lambda x,y:x+y,nums,10)
# print(k)

# nums = [12, 15, 7, 18, 20, 21, 25]
# k=list(filter(lambda x:x if x%3==0 or x%5==0 else 0,nums))
# print(k)

# a = [1, 2, 3, 4]
# b = [10, 20, 30, 40]
# k=list(map(lambda a,b:a+b,a,b))
# print(k)

# from functools import reduce
# l = [5, 10, 15, 20, 25, 30]
# result = reduce(lambda x, y: x + y,map(lambda x: x**2,filter(lambda x: x % 5 == 0, l)))
# print(result)

# l=[10, 350, 10, 350, 20]
# k=list(map(lambda x: id(x),l))
# print(k)

# from functools import reduce
# l= ['P', 'y', 't', 'h', 'o', 'n']
# k=reduce(lambda x,y:x+y,l)
# print(k)

-------------------------------------------------------------------------------------------
# fl=float(5.6)
# a=fl*1000
# print(a)

# n=int(input())
# form=(n*(9/5)+32)
# print(form,end="F")

# a,b,c=list(map(int,input().split()))
# if a>b and a>c:
#     print("a is big")
# elif b>a and b>c:
#     print("b is big")
# else:
#     print("c is big")

# n=int(input())
# if (n>=100 and n<=1000):
#     if(n%2==0):
#         print(n%3)
#     else:
#         print(n%2)
# else:
#     print("Not in range")

# n=int(input())
# if (n>0 and n<=100):
#     if (n>=91 and n<=100):
#         print("Super Smart")
#     elif (n>=81 and n<=90):
#         print("Smart")
#     elif (n>=71 and n<=80):
#         print("Smart enough")
#     elif (n>=61 and n<=70):
#         print("Just smart")
#     elif (n>=36 and n<=60):
#         print("no smart")
#     else:
#         print("dump")
# else:
#     print("not in range")

# a=int(input())
# b=int(input())
# ch=int(input("1:add,2:sub,3:mul,4:div = "))
# match ch:
#     case 1:
#         print(a+b)
#     case 2:
#         print(a-b)
#     case 3:
#         print(a*b)
#     case 4:
#         if b!=0:
#             print(a/b)
#         else:
#             print("Division Error")
#     case _:
#         print("Invalid Choice")

# for i in range(0,33):
#     print("CVCORP")

# for i in range(250,551):
#     if (i%11==0):
#         print(i,end=" ")

# sum1=0
# for i in range(56,154):
#     sum1=sum1+i
# print(sum1)

# for i in range(700,901):
#     if (i%2==0):
#         print(i,end=" ")
------------------------------------------------------
# c=0
# n=int(input("Enter a number: "))
# for i in range(n):
#     if(i%2==0):
#         c+=1
#         print(i)
# print(c)

# for i in range(2,20,4):
#     print(i)

# sum1=0
# n=int(input("Enter a number: "))
# for i in range(n):
#     sum1+=i**2
# print(sum1)

# n=int(input("Enter the number: "))
# for i in range(1,n+1):
#     if(i%2==0):
#         print("B",end=" ")
#     else:
#         print("A",end=" ")

# sum1=0
# n=int(input("Enter a number: "))
# for i in range(n):
#     if(i%2==0):
#         sum1+=i
#         print("Even Numbers:",i)
# print("Sum of even Num: ",sum1)

# n=int(input("Enter the number: "))
# sum1=0
# tt=0
# for i in range(n):
#     if (i%2==0):
#         sum1+=i
#         tt+=1
#         print("even:",i,end=" ")
#         print("sum:",sum1,end=" ")
#         print("tot",tt)
# avg=(sum1//tt)
# print("Avg of even num: ",avg)

# n=int(input("Enter the number: "))
# for i in range(n):
#     if(i%3==0):
#         print(i)

# # xyz+xyz+xyz=zzz
# Password Validation
# users = []
# def register(func):
#     def inner(username, password, age):
#         if username in users:
#             print("Username already exists")
#             return
#         if age <= 18:
#             print("Age should be greater than 18")
#             return
#         sp = ['@','*','!','#','$','%','&','_','-','=','+','/']
#         if len(password) < 8:
#             print("Password must contain at least 8 characters")
#             return
#         up = list(filter(lambda x: x.isupper(), password))
#         sc = list(filter(lambda x: x in sp, password))
#         dg = list(filter(lambda x: x.isdigit(), password))
#         if up and sc and dg:
#             users.append(username)
#             func(username, password, age)
#         else:
#             print("Weak Password")

#     return inner

# @register
# def registration(username, password, age):
#     print("Registration Successful")
#     print("Username:", username)
#     print("Age:", age)

# registration("pravi", "Hello@123", 20)
# registration("reema", "Hello@123", 25)
# registration("Harshini", "hello123", 18)
# registration("harshitha", "Hello@123", 16)
# registration("Priyamani", "Pass#456", 22)

# Password validator
# def validation(func):
#     def inner(*args):
#         # print(args)
#         # l = []
#         # for i in args:
#         #     if isinstance(i,int):
#         #         l.append(i)
#         # l = tuple(l)

#         l = tuple(filter(lambda x: isinstance(x,int),args))
#         return func(*l)
#     return inner
# @validation
# def just(*args):
#     print(f"args: {args}")
#     return sum(args)
# print(just(1,2,3,'66',[45],123,'78'))
# def password_validator(func):
#     def inner(psd:str):
#         sp = ['@','*','!','#','$','%','&','_','-','=','+','/']
#         if len(psd)>=8:
#             up = list(filter(lambda x: x.isupper(),psd))
#             sc = list(filter(lambda x:x in sp, psd))
#             dg = list(filter(lambda x: x.isdigit(),psd))
#             print(up,sc,dg,sep='\n')
#             if up and sc and dg:
#                 print("Strong Password")
#                 func(psd)
#             else:
#                 print("Weak Password")
#         else:
#             print("password must contain 8 characters")
#     return inner
# @password_validator
# def password(ps):
#     print(f"password {ps} is accepted")
# password("23456fghbnkH")
# password("765FHGDk#$")
# @register
# def registration(us,psd,age):
#     pass
--------------------
# def register(func):
#     uns = []
#     def inner(us,psd,age):
#         nonlocal uns
#         if us not in uns:
#             sp = ['@', '*', '!', '#', '$', '%', '&', '_', '-', '=', '+', '/']
#             if len(psd) >= 8:
#                 up = list(filter(lambda x: x.isupper(), psd))
#                 sc = list(filter(lambda x: x in sp, psd))
#                 dg = list(filter(lambda x: x.isdigit(), psd))
#                 print(up, sc, dg, sep='\n')
#                 if up and sc and dg:
#                     print("Strong Password")
#                     if age >= 18:
#                         func(us,psd,age)
#                         uns.append(us)
#                     else:
#                         print("Age must be >= 18")
#                 else:
#                     print("Weak Password")
#             else:
#                 print("password must contain 8 characters")
#         else:
#             print("User name already exists")
#     return inner
# @register
# def registration(us,psd,age):
#     print(f"{us}'s Registration Successful")
# registration("cherry","CG4576#@$",19)
# registration("cherry","CG4576#@$",19)
# import functools
# def Dec(func):
#     @functools.wraps(func)
#     def inner(x,y):
#         return func(x,y)
#     return inner
# @Dec
# def ann(x:str,y:str) -> list:
#     """Just a doc"""
#     print(x+y)
#     return [x,y]
# print(ann.__name__)
# print(ann.__doc__)
# print(ann.__annotations__)
------------- Closures -----------------------
# def adding(x:str,y:str) -> str:
#     return x+y

# list, tuple, str, dict, int, float, bool

# print(adding("asd","asd"))
# print(adding.__annotations__)

# def add(x,y):
#     return x+y
# print(add.__name__)
# print(add)

# a = add
# print(add(10,20))
# print(a(10,20))

# def fun4():
#     def fun5():
#         print("Hello")
#     return fun5

# fun = fun4() # fun = fun5
# fun()

# def fun6():
#     def inner(name):
#         print(f"Hello {name}")
#     return inner

# l = fun6()
# l("Prabhas")


# def dec(x):
#     def inner(y):
#         print(x+y)
#         return y
#     return inner

# k = dec(50)
# print(k(30))
# print(k.__closure__)
# print(k.__closure__[0].cell_contents)
# k.__closure__[0].cell_contents = 100
# print(k.__closure__[0].cell_contents)
# print(k(30))
-------------- Methods ----------------
# PDF-6
# class Book:
#     total=0
#     def __init__(self,t,a):
#         self.title=t
#         self.author=a
#         Book.total+=1
#     @classmethod
#     def from_string(cls,book_str):
#         t,a=book_str.split()
#         if cls.is_valid(t):
#             b=Book(t,A)
#             return b
#         else:
#             print("Invalid title")
#     @staticmethod
#     def is_valid(t):
#         return len(t)>3


# PDF-8
# class course:
#     total=0
#     def __init__(self,sn):
#         self.studentname=sn
#     def enroll(self):
#         course.total+=1
#     @classmethod
#     def show_total(cls,b):
#         print(cls.total)
#     @staticmethod
#     def is_eligible(age):
#         if(age>=18):
#             return True
#         else:
#             return False
    
# PDF-9
# class BankAccount:
#     bank_name = "SBI"
#     def __init__(self, h, b):
#         self.holder = h
#         self.balance = b
#     def deposit(self, amount):
#         if BankAccount.validate_amount(amount):
#             self.balance += amount
#             print("Amount Deposited:", amount)
#             print("Balance:", self.balance)
#         else:
#             print("Invalid Amount")
#     @classmethod
#     def change_bank_name(cls, new_name):
#         cls.bank_name = new_name
#         print("Bank Name:", cls.bank_name)
#     @staticmethod
#     def validate_amount(amount):
#         return amount > 0
# a1 = BankAccount("Reshe", 5000)
# a1.deposit(1000)             
# print(BankAccount.bank_name) 
# BankAccount.change_bank_name("HDFC")
# print(BankAccount.bank_name) # HDFC
# print(BankAccount.validate_amount(500))   
# print(BankAccount.validate_amount(-100))

#PDF
# class HotelRoom:
#     base_price = 2000
#     def __init__(self, room_number, nights_booked, guest_name):
#         self.room_number = room_number
#         self.nights_booked = nights_booked
#         self.guest_name = guest_name
#     def calculate_bill(self):
#         return self.nights_booked * HotelRoom.base_price
#     @classmethod
#     def update_base_price(cls, new_price):
#         cls.base_price = new_price
#     @staticmethod
#     def valid_nights(nights):
#         return isinstance(nights, int) and nights > 0
# room1 = HotelRoom(101, 3, "Reshe")
# room2 = HotelRoom(102, 5, "Rahul")
# print("Base Price per Night:", HotelRoom.base_price)
# print("\nRoom 1")
# print("Room Number:", room1.room_number)
# print("Guest Name:", room1.guest_name)
# print("Nights Booked:", room1.nights_booked)
# print("Total Bill:", room1.calculate_bill())
# print("\nRoom 2")
# print("Room Number:", room2.room_number)
# print("Guest Name:", room2.guest_name)
# print("Nights Booked:", room2.nights_booked)
# print("Total Bill:", room2.calculate_bill())
# HotelRoom.update_base_price(2500)
# print("\nAfter Updating Base Price")
# print("New Base Price:", HotelRoom.base_price)
# print("Room 1 Updated Bill:", room1.calculate_bill())
# print("Room 2 Updated Bill:", room2.calculate_bill())
# print("\nValidation")
# print("4 Nights:", HotelRoom.valid_nights(4))
# print("-2 Nights:", HotelRoom.valid_nights(-2))
# print("3.5 Nights:", HotelRoom.valid_nights(3.5))

#PDF
# class Theatre:
#     def __init__(self,m,t):
#         self.movie=m
#         self.ticket=t
#         self.tickets_booked=0
#     def booking(self,t):
#         self.tickets_booked+=t
#     def __str__(self):
#         k= f"Movie : {self.movie}"
#         g=f"Tickets : {self.tickets_booked}"
#         return k,g
# t1=Theatre("The Atmos",22)
# t2=Theatre("Lenin",3)
# print(t1)
# print(t2)
# l=[t1,t2]
# print(l)
