def greet(name = "kennie"):
    return f"Hello, {name}! i am creating my own module"

def reverse_string(string):
    return string[:: -1]

def count_characters(string):
    return len(string)
print(greet())

def count_words(string):
    return len(string.split())



print("\n=== string function ===")
