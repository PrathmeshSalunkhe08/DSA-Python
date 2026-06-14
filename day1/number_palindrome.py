n = -121

def palindrome(num):
    reverse = 0
    num = n  
    
    if num<0:
        return False
    while num != 0:
        last_digit = num % 10
        reverse = (reverse * 10) + last_digit
        num = num // 10
    return n==reverse
print(palindrome(n))  
