# Homework 3

# ***************************************************************0
# 1. მოცემულია ტექსტი:
# sentence = "Python is an interesting programming language"

# შეასრულეთ შემდეგი მოქმედებები:
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
# 4. შეცვალეთ interesting სიტყვით powerful.
# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.

print("Homework #3\n")

print("დავალება #1:\n")

sentence = "Python is an interesting programming language"

print("მოცემული ტექსტი: ", sentence , "\n")

print("სტრინგის სიგრძე:",   len(sentence))

print("პირველი 10 სიმბოლო:", sentence[:10])

print("ბოლო 10 სიმბოლო:", sentence[-10:])

sentence = sentence.replace("interesting", "powerful")
print("შეცვლილი ტექსტი:", sentence )

print("დიდი ასოებით:", sentence.upper())

print("პატარა ასოებით:", sentence.lower())



input("\nPress Enter to continue...\n")


# *******************************************************************************************
# 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
# - name
# - surname
# - age
# - city
# - favorite_language
# - hobby

# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# ========== MY PROFILE ==========

# Name: Giorgi Beridze
# Age: 22
# City: Tbilisi
# Favorite programming language: Python
# Hobby: Reading books

# ================================

print("\nდავალება #2:\n")

name                = input("შეიყვანეთ თქვენი სახელი: ")
surname             = input("შეიყვანეთ თქვენი გვარი: ")
age                 = input("შეიყვანეთ თქვენი ასაკი: ")
city                = input("შეიყვანეთ თქვენი ქალაქი: ")
favorite_language   = input("შეიყვანეთ თქვენი საყვარელი პროგრამირების ენა: ")
hobby               = input("შეიყვანეთ თქვენი ჰობი: ")

print("\n========== MY PROFILE ==========\n")
print("Name:",  name, surname)  
print("Age:",   age)
print("City:",  city)
print("Favorite programming language:", favorite_language)
print("Hobby:", hobby)
print("\n===============================\n")


print("Homework #3 დასრულებულია! ნახვამდის :) ")