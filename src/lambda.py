num=[1,2,3,4,5,6]
res=list(filter((lambda x: x%2==0),(num)))
print(res)

a=list(map(lambda x:x*x,num))
print(a)