import graphics.rectangle

from graphics import circle

from graphics.graphics_3D.cuboid import *
from graphics.graphics_3D.sphere import *

print("---RECTANGLE---")
l=int(input("Enter length: "))
b=int(input("Enter breadth: "))
print("Rectangle area: ",graphics.rectangle.area(l, b))
print("Rectangle perimeter: ",graphics.rectangle.perimeter(l, b))

print("---CIRCLE---")
r=int(input("Enter radius: "))
print("Circle area: ",round(circle.area(r),2))
print("Circle perimeter: ",round(circle.perimeter(r),2))

print("---CUBOID---")
lc=int(input("Enter length: "))
bc=int(input("Enter breadth: "))
hc=int(input("Enter height: "))
print("Cuboid area: ",area(lc,bc,hc))
print("Cuboid perimeter: ",perimeter(lc,bc,hc))

print("---SPHERE---")
rs=int(input("Enter radius: "))
print("Sphere area: ",round(s_area(rs),2))
print("Sphere perimeter: ",round(s_perimeter(rs),2))


