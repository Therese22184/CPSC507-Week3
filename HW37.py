#The Author is Therese Burns

def word_triangle(x):
    z=len(x)
    while z>0:
        print(x)
        z = z-1
        x = x[0:z]

word_triangle("hello")
