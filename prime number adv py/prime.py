n = int(input ("enter first number: "))
p = int(input ("enter your second number: "))

for num in range(n,p):

    is_prime = True

    for i in range(n, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num, end=" ")
        