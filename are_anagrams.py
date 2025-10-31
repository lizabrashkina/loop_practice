# are words anagrams

def are_anagrams(word1, word2):
    
    # convert second word to a list of characters
    word2_list = list(word2)
    flag = True
    for char in word1:
        if char in word2_list:
            word2_list.remove(char)  # remove the first occurrence
        else:
            flag = False
            print(flag)
            return flag

    if not word2_list:
        flag = True  # if list is empty, all letters matched
        print(flag)
    else:
        flag = False
        print(flag)
        return flag

# inputs
word1 = input("Enter first word: ").lower()
word2 = input("Enter second word: ").lower()

are_anagrams(word1, word2)