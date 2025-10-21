e=7
g= int(input("guess the real number: "))


while g!=e:
    if g < e:
        print("Too low! Try again.")
    else :
        print("Too Hight! Try again.")
    g = int(input("try again: "))


print("Congratulations! You've guessed it.")