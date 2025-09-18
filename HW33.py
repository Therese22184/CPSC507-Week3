#The Author is Therese Burns

def check_text_length(x):
    y=len(x)
    if y > 140:
        print("The text message is too long")
    else:
        print(x)

check_text_length("hello")
check_text_length("here is an example of a message that is too long, i will keep typing to make sure this message exceeds one hundred and forty characters, and will have the code display the correct message. I will continue typing until this message is too long to be displayed, this will take a long time")

