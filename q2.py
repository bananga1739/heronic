# q2a.py
while True:
    try:
        N = int(input("Enter value of N (positive integer): "))
        if N > 0:
            break
        print("N must be greater than zero.")
    except ValueError:
        print("Invalid input. Please enter an integer.")

total = 0.0
for i in range(1, N + 1):
    total += i / (i + 1)

print(f"Sum of the first {N} terms: {total:.6f}")