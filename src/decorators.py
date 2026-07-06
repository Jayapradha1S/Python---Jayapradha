'''def decorator(func):
    def wrapper(*args,**kwargs):
        v=func()
        print (v**2)
    return wrapper
@decorator
def num():
    return 5

num()
# decorating a class
def decorator(cls):
    print("Decorating Class")
    return cls


@decorator
class Student:  
    def __init__(self,num):
        self.num=num
        print(num)
    print("before decorator")

S=Student(70)
'''

class Student:

    @staticmethod
    def welcome(a,b):
        print(a+b)
S=Student()
S.welcome(1,2)

b=Student()
b.welcome(2,3)