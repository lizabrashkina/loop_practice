# is a number prime

def is_prime(number):

    

    if number <= 1:
        print(False)

    is_prime_flag = True
    
    for i in range(2, number):
        if number % i == 0:
            is_prime_flag = False
            
            break
    print(is_prime_flag)
    return is_prime_flag

number = int(input("Enter a positive number: "))

is_prime(number)