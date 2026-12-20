def modular_exponentiation (base, exponent, modulus):
    return pow(base, exponent, modulus)

def gcd(a, b):
    if a==0:
        return b
    else:
        return gcd(b%a,a)
    
p=5
q=11

n=p*q
phi = (p-1)*(q-1)

e=3
d=27
while True:
    try:
        message=int(input("enter a number: "))
        if 0<= message <n:
            break
        else:
            print("invalid message!! enter a number from 0 to ",n-1)
    except ValueError:
        print("invalid message!! enter a number")
#encryption
ciphertext = modular_exponentiation(message, e, n)

#decryption
decrypted_message = modular_exponentiation(ciphertext, d, n)

print("RSA learning example:")
print("public key:", (e, n))
print("private key:", (d, n))
print("Original message:", message)
print("Encrypted message:", ciphertext)
print("Decrypted message:", decrypted_message)
print("gcd of e and phi:", gcd(e,phi))
