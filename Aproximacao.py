def isprime(x : int):
    for i in range(2,x-1):
        if x % i == 0:
            return False
    return True

n = 1000
s = 5
soma = 0
mult = 1

for i in range(1,n):
    soma += 1/(i**s)

for i in range(2,n):
    if isprime(i):
        mult *= 1/(1-(i**(-s)))

print(soma)
print(mult)