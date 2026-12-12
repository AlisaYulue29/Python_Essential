# i = 5
# while i <= 5:
#     print("Hello Python", i)
#     i = i + 1

password = ""
while password != "1234" :
    password = input("Enter Password : ")
print("Login Successfully")

while True:
    password = input("Ente Password : ")
    if password == "1234":
        print("Login Successful")
        break
    print("Wrong Password, Try Again")