def trial_division(n):
    for i in range(2,int(n ** 0.5)+1):
        if n % i == 0:
            return i, n//i
    return None    
def is_prime(a):
    if a<2:
        return False
    for i in range(2, a):
        if a%i==0:
            return False
    return True
def fermat_factorisation(n):
    if n<2:
        return None
    if is_prime(n):
        return None
    a= int(n ** 0.5) + 1
    while True:
       b = (a**2 -n) ** 0.5
       if b-int(b)==0:
           return int(a+b) , int(a-b)
       a= a+1  

def gcd(a,b):
    if b==0:
        return a
    else:
        return gcd(b,a%b)
   
                 
print(trial_division(77))
print(trial_division(143))
print(fermat_factorisation(221))