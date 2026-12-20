def modular_exponentiation (base, exponent, modulus):
    return pow(base, exponent, modulus)

p=5
q=11

n=p*q
phi = (p-1)*(q-1)

e=3
d=27

message = int(input("enter your message number: "))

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
