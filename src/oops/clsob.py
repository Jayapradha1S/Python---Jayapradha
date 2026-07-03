"""
a=[1,2,4,5]
b=a
b.append(2)
print(a)



def app():
    x=10 
    def pa():
        #scope of variable LEGB---enclosing outercls v used in inner cls here vice verca by using nonlocal"
        nonlocal x
        x=20
    pa()
    print(x)
app()



#class variable--------instance variable
class Den:
    speed=120  #class variable all obj access same variable
    def __init__(self,name):
        self.name=name #each obj has different value
        print(name)
        
s=Den("jay")
print(s.speed)

"""
class Student:
    
    def display(self,name):
        self.name=name
        print(f"Hello {self.name}")


s=Student()
s.display("jay")

print(isinstance(s,Student))
