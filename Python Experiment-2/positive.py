# Ask user how many numbers to check
n = int(input("Enter how many numbers you want to check: "))

# Loop through n numbers
for i in range(n):
    num = int(input(f"Enter number {i+1}: "))

    # Check positive or negative
    if num > 0:
        print("→ The number is Positive.")
    elif num < 0:
        print("→ The number is Negative.")
    else:
        print("→ The number is Zero.")

    # Check odd or even
    if num % 2 == 0:
        print("→ It is Even.\n")
    else:
        print("→ It is Odd.\n")