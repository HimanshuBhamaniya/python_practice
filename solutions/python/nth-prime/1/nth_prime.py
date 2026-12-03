def prime(n):
    '''This function finds the prime number at nth place.'''
    if n < 1:
         raise ValueError('there is no zeroth prime')
    count = 0
    num = 2
    while True:
        if is_prime(num):
            count += 1
            if count == n:
                return num
        num += 1
        
def is_prime(n):
    '''This function checks if the given number is prime or not.'''
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True