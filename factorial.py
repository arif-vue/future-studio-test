import sys
sys.set_int_max_str_digits(100000)

def factorial(n):
    r=1
    for i in range(2,n+1):
        r*=i
    return r

n=int(input())
print(factorial(n))
