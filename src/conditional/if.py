'''a=[10,20,30,120,230]
if (a[0]==10 and a[1]==20):
    print("correct")


'''
a=[1,2,3,23]
for i in a:
    c=0
    for j in range(1,i+1):
        if(i%j==0):
            c+=1
    if (c==2):
        print(i)