# q2b.py
while True:
    try:
        N = int(input("Enter value of N (positive integer): "))
        if N > 0:
            break
        print("N must be greater than zero.")
    except ValueError:
        print("Invalid input. Please enter an integer.")

total = 0.0
i = 1
while i <= N:
    total += i / (i + 1)
    i += 1

print(f"Sum of the first {N} terms: {total:.6f}")