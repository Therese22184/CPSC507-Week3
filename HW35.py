#The Author is Therese Burns

def os_in_word(x):
    number = 0
    for ch in x:
        if ch == "o":
            number = number+1
        else:
            number = number
    print(number)

os_in_word("bonobos")
