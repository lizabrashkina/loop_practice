# sort list

def sort_list(numbers):
    numbers = numbers.split(",")
    numbers_list = []
    for num in numbers: 
        i = int(num) 
        numbers_list.append(i) 

    final_list = []
    while numbers_list:
        smallest = min(numbers_list)
        numbers_list.remove(smallest)
        final_list.append(smallest)

    print(final_list)
    return final_list

numbers = input("Enter numbers separated by comma: ")
sort_list(numbers)