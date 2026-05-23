def find_gcd(a, b):
    # Euclidean algorithm to find GCD
    while b:
        a, b = b, a % b
    return a

def find_lcm(a, b):
    # LCM formula: (a * b) / GCD(a, b)
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // find_gcd(a, b)

# Get input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = find_lcm(num1, num2)
print(f"The LCM of {num1} and {num2} is {result}")
