
import random
#This line imports the random module so we can randomly choose characters

name = input("Please enter your name: ")
#This line asks the user to enter their name and store it in the variable called name
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#This line creates a string that contains all uppercase letters
lowercase = "abcdefghijklmnopqrstuvwxyz"
#This line create a string that contains all lowercase letters
numbers = "0123456789"
#This line creates a string that contains integers 0-9
special = "!@#$%^&*"
#This line creates a string that contains special characters


password = ""
#This line create an empty string where the password entered by the user will be stored


for i in range(2):
#This for loop, loops 2 times to add 2 uppercase letters to the password
    password += random.choice(uppercase)
#This line randomly chooses one uppercase letter and adds it to the password


for i in range(3):
#This for loop runs 3 times to add 3 lowercase letters to the password
    password += random.choice(lowercase)
#This line randomly chooses one lowercase letter and adds it to the password


for i in range(2):
#This for loop runs 2 times to add 2 number to the password
    password += random.choice(numbers)
#This line randomly chooses one number and adds it to the password


password += random.choice(special)
#This line randomly chooses one special character and add it to the password

password_list = list(password)
#This line converts the password string into a list so the characters can be shuffled

random.shuffle(password_list)
#This shuffles the password list so the characters are in a random order

password = "".join(password_list)
#This line joins the random shuffled list back together to create the final password string


print("Thank you,", name + "! Your password is:", password)
#This line prints the final message with the user's name and generated password