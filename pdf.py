fl=float(5.6)
a=fl*1000
print(a)

n=int(input())
form=(n*(9/5)+32)
print(form,end="F")

a,b,c=list(map(int,input().split()))
if a>b and a>c:
    print("a is big")
elif b>a and b>c:
    print("b is big")
else:
    print("c is big")

n=int(input())
if (n>=100 and n<=1000):
    if(n%2==0):
        print(n%3)
    else:
        print(n%2)
else:
    print("Not in range")

n=int(input())
if (n>0 and n<=100):
    if (n>=91 and n<=100):
        print("Super Smart")
    elif (n>=81 and n<=90):
        print("Smart")
    elif (n>=71 and n<=80):
        print("Smart enough")
    elif (n>=61 and n<=70):
        print("Just smart")
    elif (n>=36 and n<=60):
        print("no smart")
    else:
        print("dump")
else:
    print("not in range")

a=int(input())
b=int(input())
ch=int(input("1:add,2:sub,3:mul,4:div = "))
match ch:
    case 1:
        print(a+b)
    case 2:
        print(a-b)
    case 3:
        print(a*b)
    case 4:
        if b!=0:
            print(a/b)
        else:
            print("Division Error")
    case _:
        print("Invalid Choice")

for i in range(0,33):
    print("CVCORP")

for i in range(250,551):
    if (i%11==0):
        print(i,end=" ")

sum1=0
for i in range(56,154):
    sum1=sum1+i
print(sum1)

for i in range(700,901):
    if (i%2==0):
        print(i,end=" ")

c=0
n=int(input("Enter a number: "))
for i in range(n):
    if(i%2==0):
        c+=1
        print(i)
print(c)

for i in range(2,20,4):
    print(i)

sum1=0
n=int(input("Enter a number: "))
for i in range(n):
    sum1+=i**2
print(sum1)

n=int(input("Enter the number: "))
for i in range(1,n+1):
    if(i%2==0):
        print("B",end=" ")
    else:
        print("A",end=" ")

sum1=0
n=int(input("Enter a number: "))
for i in range(n):
    if(i%2==0):
        sum1+=i
        print("Even Numbers:",i)
print("Sum of even Num: ",sum1)

n=int(input("Enter the number: "))
sum1=0
tt=0
for i in range(n):
    if (i%2==0):
        sum1+=i
        tt+=1
        print("even:",i,end=" ")
        print("sum:",sum1,end=" ")
        print("tot",tt)
avg=(sum1//tt)
print("Avg of even num: ",avg)

n=int(input("Enter the number: "))
for i in range(n):
    if(i%3==0):
        print(i)