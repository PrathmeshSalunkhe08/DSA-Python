list=[]
num=10

def factors(list,num):
    for i in range(1,num+1):
        if num%i==0:
            list.append(i)
        
    return list
print(factors(list,num))

print("===========optimal solution===========")
import math
list=[]
num=10

def factors(list,num):
    for i in range(1,(int(math.sqrt(num)))+1):
        if num%i==0:
            list.append(i)
            if num//i!=i:
               list.append(num//i)

    list.sort()  
    return list
print(factors(list,num))