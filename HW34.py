#The Author is Therese Burns

def hashtags(x):
    number = 0
    for ch in x:
        if ch == "#":
            number = number+1
        else:
            number = number
    print(number)
    


hashtags("#here is my test #to see if my #code #works properly")
