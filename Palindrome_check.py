#This is a basci palindrome check program
#It is repeatative . Press Q to stop

while True:
    Word = input("Enter the word to check palindrome: ")
    if Word == "q" or Word == "Q" :
        break
    else: 
        Char_list = list(Word)

        If_Palindrome = False
        length = len(Char_list)

        for i in range (length//2):
            if Char_list[i].upper() == Char_list[length - i - 1].upper():
                If_Palindrome = True
            else : 
                break

        if (If_Palindrome):
            print("The word you enter is palindrome")
        else:
            print("The word is not palindrome")