while True:
    try:
        first_number = float(input("enter the number"))
        second_number = float(input("enter the number"))
        choose = input("choose the operation (+, -, *, /): ")
    except ValueError:
        print("Please enter a valid number.")
        exit()
    print(f"ur first number is{first_number}")
    print(f"ur first number is{second_number}")
    try:
        if choose == '+':
            print(first_number + second_number)
        elif choose == '-':
            print(first_number - second_number)
        elif choose == '*':
            print(first_number * second_number)
        elif choose =='/':
            print(first_number/second_number)

        else:
            print("invalid operation")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    continue_choice = input("Do you want to continue? (yes/no): ")
    if continue_choice.lower() == "no":
        print("Calculator closed!")
        break
    