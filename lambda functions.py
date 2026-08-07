cube=lambda x: x*x*x
print(cube(3))

x=int(input())
y=int(input())
fun=lambda x,y:x if x>y else y
print(fun(x,y))

fun= lambda n:n%2==0
print(fun(4))
print(fun(3))

list1=[(1,'banana'),(2,'apple'),(3,'cherry')]
list1.sort(key=lambda s:s[1])
print(list1)

def square(n):
    return n * n
cube = lambda x: square(x)
print(cube(3))

# Only one expression is allowed
# Cannot have a function name (anonymous function)
# Limited readability and documentation