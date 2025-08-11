# Ask user to input the length of the three sides of the triangle.
x = float(input("Enter the first side\n"))
y = float(input("Enter the second side\n"))
z = float(input("Enter the third side\n"))
# if all sides are equal print Equilateral
if x==y and y==z:
    print("Equilateral")
# if two sides are equal print Isosceles
elif x==y or y==z or x==z:
    print("isoceles")
# if no sides are equal print Scalene
else:
    print("scalene")
