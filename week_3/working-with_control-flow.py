age = 20
if age >= 18:
    print("you are eligible to vote")
wallet = 400
price = 500
if wallet >= price:
    print("purchase successful")
else:
    print("insufficient balance")
score = 85
if score >= 70:
    print("garde A")
elif score >= 50:
    print("grade B")
else:
    print("grade C")
age = 19
citizen= True
if age >= 18:
    if citizen:
        print("you can vote")
    else:
        print("you must be a citizen to vote")
else:
    print("too young to vote")
fruits = ["apple", "banana", "orange"]
# iterates through each element in a LIST.
for fruit in fruits:
    print(f"i like {fruit}")
## some use cases
# iterating through shopping list.
# checking availability of product
# displaying student names, etc
# iterates through eacg element in a TUPLE. This work like list, but remeber that tuple are immutable
coordinates = (0.34654, -0.48585, 0.57477)
for point in coordinates:
    print(f"point: {point}")
## some usecases
# storing fixed sensor reading
# displaying fixed seating position
# iterates through each element in a DICTIONARY. remember that dictionaries have high key-value pairs.
student = {"name": "tunde", "age": 16, "grade": "A"}
for key, value in student.items():
    print(f"{key}: {value}")
## some usecases
# reading database records.
# showing user profile details.
# checking configuration settings, etc
# iterates through each element in a STRING. rememeber that strings are sequnces of characters.
word = "PYTHON"
for char in word:
    print(char) 
# using while loop
## documenting thought
# let the loop start with the count = 1
# let it keep printing until count is greater than 5
# let the loop termintaes when the condition is no longer true
## my code
count = 1
while count <= 5:
    print("number:", count)
    count += 1
# incrementing with 'while'
num = 1
while num <= 10:
    print(num,end=" ")
    num +=1
#  decrementing with 'while'
timer = 10
while timer  > 0:
    print("countdown:", timer)
    timer -= 1
while with user input
## keep asking until the user enters a correct password.
password = ""
while password != "python123":
    password = input("enter the password: ")
print("access granted!")
# keep asking the user for a name until they type "exit"
while True:
    name = input("enter your name (type 'exit') to quit): ")
    if name.lower() == "exit":
        print("goodbye!")
          break
    print(f"hello, {name}")



for num in range(1, 10):
    if num == 5:
        break
    print(num)



for num in range(1, 6):
    if num == 3:
        continue
    print(num)


for num in range(1, 6):
    if num == 3:
        pass
    else:
        print(num)



# try and think through this
while True:
    print("\nMenu:")
    print("1. Say Hello")
    print("2. Say Goodbye")
    print("3. Exit")

    choice = input("choose an option: ")
    if choice == "1":
        print("Hello")
    elif choice =="3":
        print("existing program...")
        break
    else:
        print("invalid choice. try again.")



#  try and use while True valiidation
while True:
    age = input("enter your age: ")
    if age.isdigit():
        print(f"your age is {age}")
        break
    else:
        print("invalid input. please enter a number")


# lets make a guess
secret = "python"
while True:
    guess = input("guess the secret word: ")
    if guess.lower() == secret:
        print("correct! you guessed the word.")
        break
    else:
        print("wrong! try again.")


# do you remember this
balance = 1000
while True:
    print("\nATM Menu:")
    print("1. check balance")
    print("2. withdraw")
    print("3. Exit")

    choice = input("enter choice: ")

    if choice == "1":
        print(f"your balance is: {balance}")
    elif choice =="2":
        amount = int(input("enter eithdrawal amount: "))
        if amount <= balance:
            balance -= amount
            print(f"withdrawal successful. new balance: {balance}")
        else:
            print("insufficient funds. ")
    elif choice == "3":
        print("thank you for using our atm. goodbye!")
        break
    else:
        print("invalid option. try again")

    