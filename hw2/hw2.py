# 2.3
grade = 94
if grade >= 90:
    print(f"Congratulations! Your grade of {grade} earns you an A in this course.")

print()
# 2.4
left = 27.5
right = 2
print("Addition (+):", left + right)
print("Subtraction (-):", left - right)
print("Multiplication (*):", left * right)
print("True Division (/):", left / right)
print("Floor Division (//):", left // right)
print("Exponentation (**):", left ** right)

print()
# 2.5
radius = 2
pi = 3.14159

diameter = radius * 2
circumference = 2 * pi * radius
area = pi * radius ** 2

print("Circle of Radius:", radius)
print("Diameter:", diameter)
print("Circumference:", circumference)
print("Area", area)

print()
# 2.6

try:
    num = int(input("Enter an Integer: "))
    if num % 2 == 0:
        print(num, "is even.")
    else:
        print(num, "is odd.")
except Exception as e:
    print("Skipped 2.6 input or invalid entry:", e)

print()
# 2.7
if 1024 % 4 == 0:
    print("1024 is not a multiple of 4")
else:
    print("2 is not a multiple of 10")

print()
# 2.8
print("Number\tSquare\tCube")
for number in range(6):
    square = number ** 2
    cube = number ** 3
    print(f"{number}\t{square}\t{cube}")
