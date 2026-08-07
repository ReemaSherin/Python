
def multiply_all(*args):
    pr=1
    for n in args:
        pr*=n
        print(pr)
multiply_all(1,2,3)

def display_tags(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
display_tags(name="ree",age=18)

def describe_person(name, *hobbies):
    print(f"My name is {name} and my hobbies are {hobbies}")
describe_person('reema','badminton','throwball')

def f(*args):
    print(type(args))
f(1,2,3)

def create_html_tag(tag, **attributes):
    result = "<" + tag
    for key, values in attributes.items():
        result += f" {key}='{values}'"
    result += ">"
    print(result)
create_html_tag('a', href='https://python.org', target='_blank')

def mixed(a, b, *args, **kwargs):
    print("a =", a)
    print("b =", b)
    print("args =", args)
    print("kwargs =", kwargs)
mixed(29,30,'dancing','badminton',name='sreeja',age=21)