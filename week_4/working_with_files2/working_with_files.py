from pathlib import Path

workspace = Path("workspace_files")
workspace.mkdir(exist_ok=True)
file_path = workspace / "notes.txt"
file_path
# (A) Create or overwrite using 'w'
f = open(file_path, "w", encoding="utf-8")
f.write("This is the first line in notes.txt\n")
f.close()
f = open(file_path, "w", encoding="utf-8")
f.write("Replaced the old content with this line.\n")
f.close()
f = open(file_path, "w", encoding="utf-8")
f.write("Shopping List:\n")
f.write(" - Rice\n")
f.write(" - Beans\n")
f.write(" - Garri\n")
f.close()
f = open(file_path, "a", encoding="utf-8")
f.write(" - Groundnut oil\n")
f.write(" - Maggi\n")
f.close()
# Read the whole file
f = open(file_path, "r", encoding="utf-8")
content = f.read()
f.close()
print(content)
# Read line-by-line
f = open(file_path, "r", encoding="utf-8")
print("First line:", f.readline().rstrip())
print("Second line:", f.readline().rstrip())
print("last line:", f.readline().rstrip())
f.close()
f = open(file_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()
print("Lines list:", [line.rstrip() for line in lines])
# Iterate over lines (memory-friendly)
f = open(file_path, "r", encoding="utf-8")
for line in f:
    print("->", line.rstrip())
f.close()

from pathlib import Path
workspace = Path("workspace_files")
workspace.mkdir(exist_ok=True)
file_path = workspace / "kennie.txt"
# # Write safely
with open(file_path, "w", encoding="utf-8") as f:
    f.write("My Todo List:\n")
    f.write(" - Revise Python file handling\n")
    f.write(" - Practice error handling within a function")
    f.write(" - Practice JSON & CSV\n")
from pathlib import Path

workspace = Path("workspace_files")
file_path = workspace / "kennie.txt"

# Check if our file exists
if file_path.exists():
    print(f"Found the file: {file_path.name}")
    
    # Get some information about the file
    file_size = file_path.stat().st_size
    print(f"File size: {file_size} bytes")
    
    # Read and show the content
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        print(f"Content preview: {content}...")  # First 50 characters
else:
    print(f"File {file_path.name} doesn't exist")
    print("You might want to create it first!")

import json
from pathlib import Path

workspace = Path("workspace_files")

# Create some student data (like a mini database)
student_data = {
    "name": "Oyindamola",
    "age": 16,
    "courses": ["Python", "Data Science", "Web Development"],
    "grades": {"Python": "A", "Data Science": "B+", "Web Development": "A-"},
    "is_graduated": False
}

# Save the data to a JSON file
json_file = workspace / "student_data.json"
with open(json_file, "w", encoding="utf-8") as f:
    json.dump(student_data, f, indent=2)  # indent=2 makes it pretty and readable

print("Student data saved to JSON file!")

# Now read it back
with open(json_file, "r", encoding="utf-8") as f:
    loaded_data = json.load(f)

# print(loaded_data)

print("\nData read from JSON file:")
print(f"Student name: {loaded_data['name']}")
print(f"Age: {loaded_data['age']}")
print(f"Courses: {', '.join(loaded_data['courses'])}")
print(f"Python grade: {loaded_data['grades']['Python']}")