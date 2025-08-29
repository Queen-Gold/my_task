# range 
for i in range(3):
    print(i)
# zip()
names = ["Esther", "precious", "kennie"]
scores = [85,90,75]
for n,s in zip(names,scores):
    print(n, "scored", s)

# map()
nums = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, nums))
print(squared)
# filter()
even_nums = list(filter(lambda x: x % 2 == 0, nums))
print(even_nums)
#  student performance & feedback system
# step 1: input student data
name1 = input("enter first student name: ")
score1 = int(input("enter score for " + name1 + ": "))
                   
name2 = input("enter second name: ")
score2 = int(input("enter score for " + name2 + ": "))

name3 = input("enter third student name: ")
score3 = int(input("enter score for " + name3 +": "))

# step 2: store in lists
names = [name1, name2, name3]
scores = [score1, score2, score3]

# step 3: display data
print("/nstudent data:")
for index, (n,s) in enumerate(zip(names,scores)):
    print(f"{index +1}. {n} -{s}")
# step 4: summary using built_ins
total = sum(scores)
average = round(total/ len(scores), 2)
highest = max(scores)
lowest = min(scores)
print("\nperforamnce summary:")
print("total score:", total)
print("average score:", average)
print("lowest score:", lowest)

# step 5: rankking (using sorted and zip)
ranked = sorted(zip(scores, names), reverse=True)
print("\nranking:")
for rank, (score, name) in enumerate(ranked, 1):
    print(f"{rank}. {name} - {score}")

# step 6: check data types
print("\ndata types checks:")
print("type of names:", type(names))
print("types of score:", type(scores))
print("ID of names list:", id(names))
print("ID of names  list:", id(score))

# step 7: filter passing student (>=50)
passing = list(filter(lambda s: s >= 50, scores))
print("\npassing scores:", passing)

# step 8: map names to uppercase
upper_names = list(map(lambda n: n.upper(), names))
print("uppercase:", upper_names)

# step 9: use help() to show documentation of len
print("\nhelp on len():")
help(len)


student performance & feedback system
# step 1: input student data
name1 = input("enter first student name: ")
score1 = int(input("enter score " + name1 + ": "))
name2 = input("enter second student name: ")
score2 = int(input("enter score for " + name2 + ": "))


def greet(): 
    print("hello, welcome to ai fellowship!")

# function with an argument - the placeholder
def greet(name):
    print("hello", name, "welcome to python learning!")
# calling with parameter
greet("class rep")
greet("ridwan")

def green(name):
    print("hello", name)

 # function call
result = greet("esther")

# you wil notice that it did not store the name
print("result:", result)

def add(a,b):
    return a + b
# function call
result = add(4,6)
print("the sum is:", result)

def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1

# using the generator
for number in count_up_to(5):
    print(number)

def introduce(name, track):
    print("my name is", name)
    print("i am learning", track," . ")
# functiom call
introduce("ngozi", "AI Development")
# change the arrangement and watch the output
introduce(track = "AI Development", name = "ngozi")
def introduce(name, track = "AI Development"):
    print("My name is"), name
    print("I am learning", track)
# function call
# without specifying the default argument, but watch the output
introduce("paul")
# Specify the default argument and watch the output
introduce("tunji paul", track = "AI Development")
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    print("Sum:", total)
add_numbers(2, 4, 6)
add_numbers(10, 20, 30, 40)
def student_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
# function call - take note of the output
student_details(name="peter", track = "AI Development", interest= "block chain")
def participant_profile(name, age, track="AI Development", *skills, **extra_info):

    profile = f"\n--- bootcamp participant profile ---\n"
    profile += f"name: {name}\n"
    profile += f"age: {age}\n"
    profile += f"track:{track}\n"
    
    if skills:
        profile += "skills: " + ", ".join(skills)+ "/n"
    else:
        profile += "skills: not eyt specified\n"
    # extra info (from **kwargs)
    if extra_info:
        profile += "additional info:\n"
        for key, value in extra_info.items():
            profile += f" - {key.capitalize()}: {value}\n"
    return profile

# lets use lamba to sort the tupke within a list
students = [("ayo", 20), ("bola", 18), ("chika", 22)]
sorted_student = sorted(students, key=lambda student: student[1])
print(sorted_student)
students_sorted_descending = sorted(students, key=lambda student: student[1], reverse=True)
print(students_sorted_descending)

