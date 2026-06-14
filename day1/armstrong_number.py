n=153
num=n
count=0
while num!=0:
    count+=1
    num=num//10
def armstrong(n,count):
    sum=0
    num=n 
    while num!=0:
        last_digit=num%10
        sum=sum+last_digit**count
        num=num//10

    return n==sum

print(armstrong(n,count))
        

