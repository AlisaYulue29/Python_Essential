correct_password = "hello123"

# กำหนดจำนวนครั้งสูงสุดที่ใส่รหัสผิดได้
max_attempts = 3

for attempt in range(max_attempts):
    user_password = input("Enter password: ")

    if user_password == correct_password:
        print("Access Granted")
        break  
    else:
        print("Access Denied")
else:
    print("Account Locked")