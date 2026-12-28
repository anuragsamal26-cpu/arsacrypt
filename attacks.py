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
    
def pollards_rho(n):
    x=2
    y=2
    c=1
    while True:
     x = pow(x**2 +c , 1, n)
     y = pow(y**2 +c,1,n)
     y = pow(y**2 +c,1,n)
     f= gcd(abs(x-y),n)
     if 1<f<n:
         return f, n//f
     elif f==n:
         c =c+1
         x=2
         y=2

def shared_prime(n1, n2):
    common_factor = gcd(n1, n2)
    if 1< common_factor <n1 and common_factor< n2 :

       factors_1 = ( common_factor , n1//common_factor)
       factors_2 = ( common_factor, n2//common_factor)
       return factors_1, factors_2
           
                 
print(trial_division(77))
print(trial_division(143))
print(fermat_factorisation(221))
print(pollards_rho(323))
print(shared_prime(91, 77))