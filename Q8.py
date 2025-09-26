#Factorial of a no. (product of all positive int)
#n * (n-1) * (n-2)*......*1
n = 10
Fact = 1
for i in range(1, n+1):
  Fact = Fact * i #Fact*= i
print(f"Factorial of {n} is {Fact}")