
# name = input("What's your name : ")
# print(type(name))
# age = int(input("Enter your age : "))
# print("Next year you will be", age + 1)

price = float(input("Enter Price : "))
quantity = int(input("Enter quantity : "))
total = price * quantity
print("Total price : ", total)

# f-string จะง่ายต่อการจัดรูปแบบผลลัพธ์
print(f"Total price {total} THB")

#กำหนดจุดทศนิยม
print(f"Total price {total:.3f} THB")