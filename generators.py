# from pdf

# 1

def fun(x):
    for i in range(1,x+1):
        yield i
n=int(input())
for num in fun(n):
    print(num)

# 2

def fun(x):
    for i in range(1,x+1):
        if (i%2==0):
            yield i
n=int(input())
for num in fun(n):
    print(num)

# 3

def fun(x):
    for i in range(len(x)):
        yield i
n=input()
for num in fun(n):
    print(n[num])

# 4

def fun(x):
    for i in range(len(x)-1,-1,-1):
        yield x[i]
n=input()
for num in fun(n):
    print(num)

# 5

def fun(x):
    for i in range(len(x)):
        if x[i].lower() in 'aeiou':
            yield i
n=input()
for num in fun(n):
    print(n[num])

# 6

def fun(x):
    for i in range(len(x)):
        if x[i] in '0123456789':
            yield i
n=input()
for num in fun(n):
    print(n[num])

# 7

def fun(x):
    for i in range(1,len(x)+1):
        yield i**2
n=list(map(int,input().split()))
for num in fun(n):
    print(num,end=" ")

# 8

def fun(x):
    while(x>0):
        dig=x%10
        x//=10
        yield dig
n=int(ipput())
for num in fun(n):
    print(num,end=" ")

# 9

def fun(x):
    t=0
    for num in x:
        t+=num
        yield t
n=list(map(int,input().split()))
for num in fun(n):
    print(num,end=" ")
