def modular_exponentiation (base, exponent, modulus):
    return pow(base, exponent, modulus)

def gcd(a, b):
    if a==0:
        return b
    else:
        return gcd(b%a,a)

def modular_inverse(e, phi):
    old_r = phi
    r=e

    old_s=0
    s=1

    while r != 0:
        q= old_r//r
        new_r = old_r%r
        new_s = old_s -(q*s)

        old_r = r
        r = new_r

        old_s = s
        s = new_s

    if old_r != 1:
        return None
    return old_s % phi       

def public_exponent_generator(phi):
    for e in range(2, phi):
        if gcd(e, phi)==1 :
            return e
        
def is_prime(a):
    if a<2:
        return False
    for i in range(2, a):
        if a%i==0:
            return False
    return True

def generate_keys(p, q):
    n=p*q
    phi = (p-1)*(q-1)
    e= public_exponent_generator(phi)
    d= modular_inverse(e, phi)
    return (e, n), (d, n)

def encrypt(message, public_key):
    e,n =public_key
    return modular_exponentiation(message, e, n)
def decrypt(ciphertext, private_key):
    d, n = private_key
    return modular_exponentiation(ciphertext, d, n)

while True:
    p=int(input("enter a prime number: "))

    if is_prime(p):
        break
    else:
        print("invalid number!!")

while True:
    q=int(input("enter a prime number: "))

    if is_prime(q):
        if q!=p:
            break
        elif q==p:
            print("enter different prime number")
    else:
        print("invalid number!!")

n=p*q
while True:
    try:
        message=int(input("enter a number: "))
        if 0<= message <n:
            break
        else:
            print("invalid message!! enter a number from 0 to ",n-1)
    except ValueError:
        print("invalid message!! enter a number")

public_key, private_key = generate_keys(p, q)

#encryption
ciphertext =encrypt(message, public_key) 
#decryption
decrypted_message =decrypt(ciphertext, private_key)

print("RSA learning example:")
print("public key:", public_key)
print("private key:", private_key)
print("Original message:", message)
print("Encrypted message:", ciphertext)
print("Decrypted message:", decrypted_message)

