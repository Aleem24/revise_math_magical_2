def findFactors(number):
    factorsList = []
    for i in range(2, int(float(number)**0.5)+1):
        if(number % i == 0):
            factorsList.append(i)
    return factorsList

def isPrime(number):
    if number == 1:
        return False
    numberOfFactors = len(findFactors(number))
    if numberOfFactors > 0:
        return False
    elif numberOfFactors == 0:
        return True
    
def primeInRange(start, end):
    primeList = []
    for i in range(start, end+1):
        if isPrime(i) == True:
            primeList.append(i)
    return primeList 


start = int(input("Enter the starting value from where you want to find the prime numbers: "))
end = int(input("Enter the ending value till what you want to find the prime numbers: "))
# print(f"This is a prime number = {isPrime(num)}")

print(primeInRange(start, end))
print(f"There are {len(primeInRange(start, end))} prime numbers in between {start} and {end}!!")