for i in range(1,51):
    if i%3==0 and i%5==0 :
        print("FezzBuzz")
    elif i%3==0:
        print("Fezz")
    elif i%5==0:
        print("Buzz")
    else:
        print(i)