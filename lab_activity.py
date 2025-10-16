# Task 1: Basic Calculator

# Ask user for two numbers
a = float(input("Enter first number (a): "))
b = float(input("Enter second number (b): "))

# Display results
print(f"a = {a}, b = {b}")
print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")
print(f"Floating-Point Division: {a / b}")
print(f"Integer Division: {a // b}")
print(f"Modulus: {a % b}")
print(f"Exponentiation: {a ** b}")



# Task 2: Order of Operations Challenge

# Evaluate expressions to check operator precedence
result1 = 5 + 3 * 2 ** 2
result2 = (5 + 3) * 2 ** 2
result3 = 10 % 3 + 5 * 2

# Display results
print(f"Result 1: {result1}")
print(f"Result 2: {result2}")
print(f"Result 3: {result3}")



# Task 3: Unit Conversion Challenge

# Ask user for inches
inches = int(input("Enter the number of inches: "))

# Compute equivalent feet and remaining inches
feet = inches // 12
remaining_inches = inches % 12

# Display result
print(f"{inches} inches is equal to {feet} feet and {remaining_inches} inches.")



# Task 4: Movie Ticket Price Decider

base_price = 12
age = int(input("Enter your age: "))
is_student = input("Are you a student? (True/False): ").strip().lower() == "true"

# Determine applicable discount
if age <= 12:
    discount = 3
elif age >= 65:
    discount = 4
elif is_student:
    discount = 2
else:
    discount = 0

# Compute final price
final_price = base_price - discount
print(f"Your ticket price is ${final_price}.")



# Task 5: Secure System Login Simulator

# Stored credentials
correct_username = "ben"
correct_password = "echague"
is_2fa_enabled = True
correct_2fa_code = "123456"

# User inputs
input_username = input("Enter username: ")
input_password = input("Enter password: ")
use_2fa = input("Is 2FA enabled? (y/n): ").lower() == "y"
input_2fa_code = input("Enter 2FA code: ") if use_2fa else ""

# Validate login conditions
if (input_username == correct_username and
    input_password == correct_password and
    (not is_2fa_enabled or input_2fa_code == correct_2fa_code)):
    print("Login successful!")
else:
    print("Login failed!")
    
    

# Bonus: Shipping Cost Calculator

weight = float(input("Enter order weight (lbs): "))
destination = input("Enter destination (domestic/international): ").lower()
membership = input("Enter membership type (standard/premium): ").lower()

base_cost = 10
total_cost = base_cost

# Add overweight fee if applicable
if weight > 20:
    total_cost += 5

# Double cost for international shipping
if destination == "international":
    total_cost *= 2

# Premium members get 20% off and skip international surcharge
if membership == "premium":
    total_cost = (base_cost + (5 if weight > 20 else 0)) * 0.8

# Display final shipping cost
print(f"Final Shipping Cost: ${total_cost:.2f}")