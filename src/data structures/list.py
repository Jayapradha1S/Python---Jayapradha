'''a=[1,2,3,4]
b=[]
for i in range(len(a)-1,-1,-1):
    b.append(a[i])
print(b)

#----------------------flatten list------------------------
d=[i for e in c for i in e]
print(d)
c=[[1,2,3],[2,3,4],[5,6,7]]
f=[]
for i in c:
    for j in i:
        f.append(j)
print(f)
'''
#nested list comprehension
g=[[1,2,3],[4,5,6]]
for i in range(0,len(g)):
    a=g[i]
    for j in range(0,len(a)):
        b=a[j]
        a[j]=b*b
print(g)


h=[[x*x for x in row]for row in g]
print(h)