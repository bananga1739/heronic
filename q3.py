# q3.py
count_pos = 0
sum_pos = 0
max_pos = None

count_neg = 0
sum_neg = 0
max_neg = None

any_input = False

while True:
    try:
        num = int(input("Enter an integer, end inputs by 999: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        continue

    if num == 999:
        break

    any_input = True

    if num >= 0:
        count_pos += 1
        sum_pos += num
        if max_pos is None or num > max_pos:
            max_pos = num
    else:
        count_neg += 1
        sum_neg += num
        if max_neg is None or num > max_neg:
            max_neg = num

if not any_input:
    print("You didn't enter any number, program terminated")
else:
    print("\n==== Positive numbers info====")
    if count_pos > 0:
        print(f"The number of positives is: {count_pos}")
        print(f"The sum of positives is: {sum_pos}")
        print(f"The average of positives is: {sum_pos / count_pos:.2f}")
        print(f"Maximum value of positives is: {max_pos}")
    else:
        print("No any Positive number has been entered")

    print("\n==== Negative numbers info====")
    if count_neg > 0:
        print(f"The number of negatives is: {count_neg}")
        print(f"The sum of negatives is: {sum_neg}")
        print(f"The average of negatives is: {sum_neg / count_neg:.2f}")
        print(f"Maximum value of negatives is: {max_neg}")
    else:
        print("No any negative number has been entered")