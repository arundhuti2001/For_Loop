#Fibonacci sequence upto 10 terms
#each term in the fibonacci sequence is the sum of the two preceding ones
a = 0 
b = 1
print(a , b , end=" ")

for _ in range(8):
    next_term = a + b
    print(next_term, end = " ")
    a , b = b, next_term