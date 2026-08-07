
def intro(name, city, hobby):
    print(f"My name is {name}.I live in {city}.My hobby is playing {hobby}.")
intro("reema","Guntur","Badminton")
intro("Sherin","Vadlamudi","Cricket")

def subtract(a, b):
    print(a-b)
subtract(10,3)
subtract(3,10)

def bio(first_name, last_name, age):
    print(first_name+" "+last_name,age)
bio("reema","sherin",18)

def bio(first_name, last_name, age):
    print(first_name+" "+last_name,age)
bio("reema","sherin",18,26)
(Type Error: bio() takes 3 positional arguments but 4 were given)