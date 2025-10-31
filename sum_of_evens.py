# sum of evens

def sum_of_evens(min_num, max_num):
    total = 0
    
    for num in range(min_num, max_num+1):

        if num % 2 == 0:
            total += num
        else:
            continue
    
    total = int(total)
    print(total)
    return total
    
min_num = int(input("Enter the minimum number: "))
max_num = int(input("Enter the maximum number: "))

sum_of_evens(min_num, max_num)