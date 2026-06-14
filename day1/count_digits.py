import math


n=326832582
num=n
count=0
while num!=0:
    count=count+1
    num=num//10

print(f"Count:{count}")

print("========log==========")

import math

def count_num(num):
    return (math.floor(math.log10(num)+1))

num = 4500
print(count_num(num))  # Output: 4
