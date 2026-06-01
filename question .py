# Q1: Palindrome Checker
while True:
    num_str = input("Enter five-digits integer: ")
    if not num_str.isdigit() or len(num_str) != 5:
        print(f"Entered integer {num_str} is not a five digit integer, try again.")
        continue
    num = int(num_str)
    if num <= 0:
        print(f"Entered integer {num} is not positive, try again.")
        continue
    break

if num_str == num_str[::-1]:
    print("Entered integer is palindrome")
else:
    print("Entered integer is not palindrome")