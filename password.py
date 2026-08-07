#Password Validation
users = []
def register(func):
    def inner(username, password, age):
        if username in users:
            print("Username already exists")
            return
        if age <= 18:
            print("Age should be greater than 18")
            return
        sp = ['@','*','!','#','$','%','&','_','-','=','+','/']
        if len(password) < 8:
            print("Password must contain at least 8 characters")
            return
        up = list(filter(lambda x: x.isupper(), password))
        sc = list(filter(lambda x: x in sp, password))
        dg = list(filter(lambda x: x.isdigit(), password))
        if up and sc and dg:
            users.append(username)
            func(username, password, age)
        else:
            print("Weak Password")

    return inner

@register
def registration(username, password, age):
    print("Registration Successful")
    print("Username:", username)
    print("Age:", age)

registration("pravi", "Hello@123", 20)
registration("reema", "Hello@123", 25)
registration("Harshini", "hello123", 18)
registration("harshitha", "Hello@123", 16)
registration("Priyamani", "Pass#456", 22)

#Password validator
def validation(func):
    def inner(*args):
        # print(args)
        # l = []
        # for i in args:
        #     if isinstance(i,int):
        #         l.append(i)
        # l = tuple(l)

        l = tuple(filter(lambda x: isinstance(x,int),args))
        return func(*l)
    return inner
@validation
def just(*args):
    print(f"args: {args}")
    return sum(args)
print(just(1,2,3,'66',[45],123,'78'))
def password_validator(func):
    def inner(psd:str):
        sp = ['@','*','!','#','$','%','&','_','-','=','+','/']
        if len(psd)>=8:
            up = list(filter(lambda x: x.isupper(),psd))
            sc = list(filter(lambda x:x in sp, psd))
            dg = list(filter(lambda x: x.isdigit(),psd))
            print(up,sc,dg,sep='\n')
            if up and sc and dg:
                print("Strong Password")
                func(psd)
            else:
                print("Weak Password")
        else:
            print("password must contain 8 characters")
    return inner
@password_validator
def password(ps):
    print(f"password {ps} is accepted")
password("23456fghbnkH")
password("765FHGDk#$")
@register
def registration(us,psd,age):
    pass
#---------------------------------------
def register(func):
    uns = []
    def inner(us,psd,age):
        nonlocal uns
        if us not in uns:
            sp = ['@', '*', '!', '#', '$', '%', '&', '_', '-', '=', '+', '/']
            if len(psd) >= 8:
                up = list(filter(lambda x: x.isupper(), psd))
                sc = list(filter(lambda x: x in sp, psd))
                dg = list(filter(lambda x: x.isdigit(), psd))
                print(up, sc, dg, sep='\n')
                if up and sc and dg:
                    print("Strong Password")
                    if age >= 18:
                        func(us,psd,age)
                        uns.append(us)
                    else:
                        print("Age must be >= 18")
                else:
                    print("Weak Password")
            else:
                print("password must contain 8 characters")
        else:
            print("User name already exists")
    return inner
@register
def registration(us,psd,age):
    print(f"{us}'s Registration Successful")
registration("cherry","CG4576#@$",19)
registration("cherry","CG4576#@$",19)
import functools
def Dec(func):
    @functools.wraps(func)
    def inner(x,y):
        return func(x,y)
    return inner
@Dec
def ann(x:str,y:str) -> list:
    """Just a doc"""
    print(x+y)
    return [x,y]
print(ann.__name__)
print(ann.__doc__)
print(ann.__annotations__)