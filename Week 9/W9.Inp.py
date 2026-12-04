while True:
    try:
        n = int(input("Please enter a number to use as a limit: "))

        if n > 0:
            break
        else:
            print("Please enter a positive number to use as a limit: ")

    except ValueError:
            print("Please enter a positive number to use as a limit: ")


i = 0

while i**2 <= n:
    if i % 2 == 0:
        print(i**2)
    i = i + 1
