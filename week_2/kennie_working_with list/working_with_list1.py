# # Method 1: Usingsquare bracket
# empty_list = []
# print(empty_list)
# # Method 2: Using the list  () constructor
# empty_list2 = list()
# print(empty_list2)
# # Liist of integers
# numbers = [1, 2, 3, 4, 5]
# print(numbers)
# #List of strings
# fruits = ["banana", "apple", "cherry"]
# print(fruits)
# # Mixed data types 
# mixed_list = ["Alice", 25, 5.8, True]
# print(mixed_list)
# # From a string (each charcter becomes an element)
# chars = list("hello")
# print(chars)
# my_tuple = (10, 20,30) 
# list_from_tuple = list(my_tuple)
# print(list_from_tuple)
# # Square of numbers 0-4
# squares = [x**2 for x in range(5)]
# print(squares)
# # Even numbers between 0-10
# evens = [x for x in range(11) if x % 2 == 0]
# print(evens)
# # Matrix-like list
# matrix = [[1, 2], [3, 4], [5, 6]]
# print(matrix)
# # Accessing element in anested list
# print(matrix[0])
# print(matrix[0][1])
# fruits =  ["mango", "orange", "banana"]
# print(fruits)
# print(fruits[0])
# print(fruits[2])
# # Allows duplicates 
# items = ["rice", "beans", "yam", "rice"]
# print(items)
# numbers = [1, 2, 3]
# numbers[1] = 20
# print(numbers)
# mixed = [10, "Nigeria",  3.14, True]
# print(mixed)
# nested_list = [[1, 2, 3, 4, 5, 6], ["a", "b", "c", "d", "e", "f"]] 
# print(nested_list)
# print(nested_list[1][5])
# # dynamic size 
# names = ["Ada"]
# names.append("bola")
# names.append("chidi")
# print(names)

Prime_numbers = [x for x in range (20) if x % 2 == 0]
print(Prime_numbers)