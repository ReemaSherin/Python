# ----map, reduce, filter - ------
c=[210,230,300]
def cel(c):
    f=(c*(9/5)+32)
    return f
k=list(map(cel,c))
print(k)

l=[[1,2],[3,4],[5,6]]
f=list(map(lambda x:x+[5],l))
print(f)

l="Hello"
def find_asc(l):
    asc=[]
    for ch in l:
        a=ord(ch)
        asc.append(a)
    print(asc)
k=list(map(find_asc,l))
print(k)

from functools import reduce
l= ['cat', 'elephant', 'dog', 'rhinoceros']
k=reduce(lambda x,y: x if len(x)>len(y) else y,l)
print(k)

from functools import reduce
l=[1,2,3,4,5]
k=reduce(lambda x,y: x*y,l )
print(k)

from functools import reduce
nums=[1,2,3,4]
k=reduce(lambda x,y:x+y,nums,10)
print(k)

nums = [12, 15, 7, 18, 20, 21, 25]
k=list(filter(lambda x:x if x%3==0 or x%5==0 else 0,nums))
print(k)

a = [1, 2, 3, 4]
b = [10, 20, 30, 40]
k=list(map(lambda a,b:a+b,a,b))
print(k)

from functools import reduce
l = [5, 10, 15, 20, 25, 30]
result = reduce(lambda x, y: x + y,map(lambda x: x**2,filter(lambda x: x % 5 == 0, l)))
print(result)

l=[10, 350, 10, 350, 20]
k=list(map(lambda x: id(x),l))
print(k)

from functools import reduce
l= ['P', 'y', 't', 'h', 'o', 'n']
k=reduce(lambda x,y:x+y,l)
print(k)
