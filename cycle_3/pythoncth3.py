color1=input("Enter colors for list1: ").split()
color2=input("Enter colors for list2: ").split()
print("Colors in list 1 and not in list 2: ")
for color in color1:
 if color not in color2:
  print(color)
