def add(a, b):
    return a+b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Cannot devide by Zero"
    return a / b

# Main Program
while True:
    print("===== Calculator ======")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")
    choice = input("Choose : ")
    if choice == "0":
        print("Goodbye")
        break
    if choice not in ["1", "2", "3","4","0"]:
        print("Invalid Choice")
        continue
    num1 = float(input("First Num: "))
    num2 = float(input("Second Num: "))
    if choice == "1":
        result = add (num1, num2)
    elif choice == "2" :
        result = subtract(num1, num2)
    elif choice == "3":
        result = multiply(num1, num2)
    elif choice == "4":
        result = divide(num1,num2)
    print(f"\nResult: {result}\n")