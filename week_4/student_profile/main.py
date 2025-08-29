# main.py project entry point
import data
import utils
# add some students
data.add_student("paul", "AI Engineering")
data.add_student("blessing", "AI Development")
# print formatted student records
for s in data.get_students():
    print(utils.format_student(s))