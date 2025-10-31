# count vowels

def count_vowels(text):
    
    text = text.lower()
    text_list = list(text)
    count = 0
    for char in text_list:
        if char == "a" or char == "e" or char == "i" or char == "o" or char == "u":
            count += 1
        else:
            count = count
    print(count)
    return count

text = input("Enter your text: ")

count_vowels(text)