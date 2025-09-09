import math  # Import math module for square root function

def is_prime(n):
    if n < 2:  # Numbers less than 2 are not prime
        return False
    for i in range(2, int(math.sqrt(n))+1):  # Check divisibility up to sqrt(n)
        if n % i == 0:  # If n is divisible by any number, it's not prime
            return False
    return True  # If no divisor is found, the number is prime

# Get user input
num = int(input("Enter a number to check if it's prime: "))

# Check and print the result
if is_prime(num):
    print(f"{num} is a prime number !")
else:
    print(f"{num} is not a prime number !")


#def is_prime_slow(n):
    #if n < 2:
        #return False
    #for i in range(2, n):
        #if n % i == 0:
            #return False
    #return True

#print(is_prime_slow(13))