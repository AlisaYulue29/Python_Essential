# def greet(name):
#     print(f"Hello, {name} !")
# greet("Alice")

# def calculate_total (price, quantity):
#     return price * quantity
# result = calculate_total(300, 5)
# print(result)


# def is_pass(score):
#     return score >= 50
# result = is_pass(75)
# print(result)
# if is_pass(45):
#     print("Passed")
# else:
#     print("Fail")

# def create_student(name, age, score):
#     student = {
#         "name" : name,
#         "age" : age,
#         "score" : score
#     }
#     return student
# result = create_student("Annie", 23, 90)
# print(result["name"])
# print(result["age"])

def example():
    print("Step 1")
    print("Step 2")
    return 100
    
result = example()
print(result)

def calculate_average(scores):
    if len(scores) == 0:
        return 0 #ป้องกันการหารด้วย 0
    total = sum(scores)
    average = total / len(scores)
    return average
print(calculate_average([50, 90, 100]))
print(calculate_average([]))