
#file=open(r"C:\Users\JayapradhaS\Documents\python-Jayapradha\src\fileh.txt","r")
'''for line in file:
    print(line)

def readf(file):
    for line in file:
        yield line

g=readf(file)
for i in g:
    print(f"{i} girel")'''

def fib(n):
    a,b=0,1
    for i in range(n):
        yield a
        a,b=b,a+b
d=fib(7)
#print(next(d))
for i in d:
    print(str(i) +" hello" )