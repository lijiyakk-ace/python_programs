def add(a,b):
  return a+b
def sub(a,b):
  return a-b
def mul(a,b):
  return a*b
def div(a,b):
  if b==0:
    print("Division by zero not possible")
  else:
    return a/b

def main():
  while True:
    print("---OPERATION MENU---")
    print("1.Addition")
    print("2.Substraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")

    ch=int(input("Enter your choice: "))

    if(ch==5):
      print("Exiting...")
      break

    a=int(input("Enter a: "))
    b=int(input("Enter b: "))

    if ch==1:
      print("Result: ", add(a,b))
    elif ch==2:
      print("Result: ", sub(a,b))
    elif ch==3:
      print("Result: ", mul(a,b))
    elif ch==4:
      print("Result: ", div(a,b))
    else:
      print("Invalid choice")
