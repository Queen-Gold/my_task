# # # Using curly braces
# # fruits = {"apple", "banana", "mango"}
# # print(fruits)
# # # Using the set() constructor
# # numbers = set([1, 2, 3, 4])
# # print(numbers)
# # # Creating an empty set (must use set(), not{})
# # empty_set = set()
# # print(empty_set)
# # # from a string (duplicates removed automatically)
# # letters = set("mississipi")
# # print(letters)
# # # set operation 
# # # Adding operation
# # colors = {"red", "blue"}
# # colors.add("green")
# # print(colors)
# # # removing elements
# # # colors.remove("blue")
# # # colors.discard("yellow")
# # print(colors)
# # Pop an Elements
# colors = {"red", "blue", "green"}
# removed = colors.pop()
# print("Removed:", removed)
# print("Remaining:", colors)
# # clear a set
# colors.clear
# print(colors)
# # mathematical set operaion
# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}
# # union
# print(set1 | set2)
# print(set1.union(set2))
# # intersection 
# print(set1 & set2)
# print(set1.intersection(set2))
# # difference
# print(set1 - set2)
# print(set1.difference(set2))
# # symmetric difference
# print(set1 ^ set2)
# print(set1.symmetric_difference(set2))
# working 
# adding visitors
visitors.add("chinedu")
visitors.add("aisha")
visitors.add("chinedu")
print("visitors:", visitors)
#collecting unique visitors to an event
visitors = set()
name = "aisha"
if name in visitors:
    print(f"{"aisha"} attended the event. ")
else:
    print(f"{"aisha"} did not attend the event.")
