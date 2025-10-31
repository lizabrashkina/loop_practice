# calculate average

def calculate_average(numbers):

    numbers = numbers.split(",")
    sum = 0
    count = 0
    for num in numbers:

        num = int(num)
        sum += num
        count += 1
        
    average = int(sum / count)
    print(average)
    return average

numbers = input("Enter numbers separated by comma you want to count the average for: ")

calculate_average(numbers)