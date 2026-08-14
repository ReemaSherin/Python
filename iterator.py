class A:
    def __init__(self,start,end):
        self.start=start
        self.end=end
    def __iter__(self):
        return self
    def __next__(self):
        if self.start<=self.end:
            self.start+=1
            return self.start-1
        else:
            raise StopIteration

class list_iter:
    def __init__(self,l):
        self.l=l
        self.index=0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index<len(self.l):
            i=self.index
            self.index+=1
            return self.l[i]
        else:
            raise StopIteration
l=list_iter([1,2,4,909,78,53,65])
for i in l:
    print(i)

class Even:
    def __init__(self, l):
        self.l = l
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.l):
            i = self.index
            self.index += 1
            if self.l[i] % 2 == 0:
                return self.l[i]
        else:
            raise StopIteration
l = Even([1, 2, 4, 909, 78, 53, 65])
for i in l:
    print(i)

class Vowels:
    def __init__(self, l):
        self.l = l
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.l):
            i=self.index
            self.index+=1
            if self.l[i].lower() in 'aeiou':
                return self.l[i]
        else:
            raise StopIteration
l=Vowels("ReemaSherin")
for i in l:
    print(i)

class Highest:
    def __init__(self, l):
        self.l=l
        self.index = 0
        self.high=l[0]
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.l):
            i=self.index
            self.index+=1
            if self.l[i] > self.high:
                self.high=self.l[i]
            return self.high
        else:
            raise StopIteration
l=Highest([7,5,3,8,6,9,2,10])
for i in l:
    print(i)

