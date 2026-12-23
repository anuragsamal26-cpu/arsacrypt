def trial_division(n):
    for i in range(2,int(n ** 0.5)+1):
        if n % i == 0:
            return i, n//i
    return None    
def fermat_factorisation(n):
    a= int(n ** 0.5) + 1
    
    while True:
       b = (a**2 -n) ** 0.5
       if b-int(b)==0:
           return int(a+b) , int(a-b)
       a= a+1        
print(trial_division(77))
print(trial_division(143))
print(fermat_factorisation(221))