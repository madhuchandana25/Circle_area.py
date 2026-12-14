# Circle_area.py
print("25331A05P0 || Area of Circle")
import math
r = float(input("Enter the radius of the circle: "))
area = math.pi * r ** 2
print("Radius:", r)
print("Area:", round(area, 2))

if area < 50:
    print("A small circle!")
elif area < 200:
    print("A medium-sized circle!")
else:
    print("That's a big circle!")
