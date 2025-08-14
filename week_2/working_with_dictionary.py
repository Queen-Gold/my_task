# # using curly braces
# student = {
#     "name": "kennie",
#     "age" : 20,
#     "course": "computer science"
# }
# print(student)
# # using the dict() constructor
# student_info = dict(name= "kennie", age = 25, course="maths")
# print(student_info)
# # empty dictionary
# empty_dict ={}
# print(empty_dict)
# # create a dictionary of numbers and their squares
# squares = {x: x**2 for x in range (1,6)}
# print(squares)
# # from existing dictionary
# students ={"Ada": 85, "john": 40, "musa": 65}
# # filter student who passed (score >= 50)
# passed_students = {name: score for name, score in students.items() if score >= 50}
# print(passed_students)
# # using string keys
# names = ["Ada", "john", "musa"]
# lengths = {name: len(name) for name in names}
# print(lengths)
# # define a dictionary
student = {"name" :"ada", "grade": 20, "course": "computer science"}
# using a key
print(student["name"])
# using get() method (avoid error if key is missing)
print(student.get("age"))
print(student.get("grade", "not found"))
# using pop()
student.pop("grade")
# # suing popitem() - removes last inserted key-value
# student.popitem()
# # using del keyword
# del student["course"]
# # using clear() - removes all items
# student.clear()
# print(student)
person = {"name": "emeka", "age": 30, }
# keys ()
print(person.keys())
# values()
print(person.values())
# update()
print(person.items())
# update
person.update({"age": 31, "city": "lagos"})
print(person)
# # nested dictionary
# students = {
#     "name": "Ada", 
#      "age": 20,
#     # "students2": {"name": "john", "age": 22}
# }
# # print({students["students1"]}["name"])
# # print(students["students1"]["age"])
# print(f"{students["name"]}, is {students['age']} years old ")
# looping through dictionaries
# define a dictionary
student = {"name": "ada", "age": 20, "course": "computer science"}
# loop through keys
for key in student:
    print(key)
# loop through values
for value in student.values():
    print(value)
# loop through key-value pairs
for key, value in student.items():
    print(f"{key}: {value}")
# stroring a student's biodata
student = {
    "name": "chinedu",
    "age": 19,
    "department": "engineering",
    "subjects": "maths" " " "physics" " " "chemistry" ,
    "is_full_time": True
}
# print(f"name: {student['name']}")
# print(f'{student["name"]} is {student["age"]} years old and he is studying {student ["department"]} {student["is_full_time"]}.')
# student = {"name": "chinedu", "age": 19, "department": "engineering", "subjects":["maths","physics","chemistry"], "is_full_time": True}
print(F"{student["name"]} is {student['age']} years old , his jamb subject combination are {student ['subjects']} to study mechanical {student["department"]} at the federal university oye-ekiti.")
