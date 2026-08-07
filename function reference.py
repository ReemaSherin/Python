count=len
list_l=["Reema","Pravi","Harshi"]
s=count(list_l)
print(s)

def run_twice(func, value):
    print(func(func(value)))
def add(x):
    return x+5
res=run_twice(add,5)
print(res)

def upp(s):
    print(s.upper())
def low(s):
    print(s.lower())
def title(s):
    print(s.title())
fun={'upper':upp,'lower':low,'title':title}
text=input("Enter the text: ")
ch=input("upper/lower/title : ")
if ch in fun:
    res=fun[ch](text)
    print(res)
else:
    print(invalid)

def  make_multiplier(m):
    def multiplybyanynumber(n):
        return m*n
    return multiplybyanynumber
res=make_multiplier(3)
print(res(2))

# Can you store the same function under multiple namesin a dictionary? Test it andexplain what happens.
# Yes, you can store the same function under multiple names in a dictionary. All those keys will point to the same function object.
def greet(name):
    return "Hello " + name
functions = {
    "g1": greet,
    "g2": greet,
    "welcome": greet
}
print(functions["g1"]("Reema"))
print(functions["g2"]("Reema"))
print(functions["welcome"]("Reema"))
print(functions["g1"] is functions["g2"])