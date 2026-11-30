try:

    first_number = float(input("enter the number"))
    second_number = float(input("enter the number"))
    choose = input("choose the operation (+, -, *, /): ")
except ValueError:
    print("Please enter a valid number.")

print(f"ur first number is{first_number}")
print(f"ur first number is{second_number}")

if choose == '+':
    print(first_number + second_number)

elif choose == '-':
    print(first_number-second_number)

elif choose =='*':
    print(first_number-second_number)

elif choose =='/':
    print(first_number-second_number)
else:
    print("invalid operation")
