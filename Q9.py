#Number is prime or not
# divisible by 1 or itself
num = int(input("Enter a value :: "))
isPrime = True
for i in range(2, int(num ** 0.5) + 1):
    if num % i == 0:
        isPrime = False
        break
if isPrime and num > 1:
    print(num, " is a prime number")
else:
    print("Not prime")