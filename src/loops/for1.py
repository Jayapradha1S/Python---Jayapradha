'''a=[1,2,3,4,5]
for i in a:
    print(i,end=" ")
print()
#range---------------
for i in range(5):
    print(i,end=" ")
print()

b=sum(range(20))
print(b)

for i in range(10,20,2):
    print(i,end=" ")
print()

print(len(a))


for i in range(10,0,-2):
    print(f"{i}",end=" ")
print()

for n in range(2, 10):
    for x in range(2, n):
        if n % x == 0:
            print(f"{n} equals {x} * {n//x}")
            break 
        
for i in range(2,3):
    print(i)
    print(7//2)'

# else clause-----------------
def call1():

    for i in range(1,10):
        if i ==5:
            return
        else:
            print(i,end=" ")
        print()
    else:
        print("hi")    
call1()

#match intro in python 3.10
def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"
print(http_error(4))
'''
