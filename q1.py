# q1.py
while True:
    try:
        num = int(input("Enter five-digits integer: "))

        if num < 0:
            print(f"Entered integer {num} is not positive, try again")
            continue

        if not (10000 <= num <= 99999):
            print(f"Entered integer {num} is not a five digit integer, try again")
            continue


        break
    except ValueError:
        print("Invalid input. Please enter a whole number.")

# Checking palindrome
s_num = str(num)
if s_num == s_num[::-1]:
    print(f"Entered integer {num} is palindrome")
else:
    print(f"Entered integer {num} is not palindrome")
