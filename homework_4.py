print("homework #4\n")

# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), შეყვანილი მონაცემების 
# საფუძველზე გამოითვლის BMI-ს(Body Mass Index). ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight

print("-"*50)
print("დავალება #1: BMI კალკულატორი\n")

try:
    weight = float(input("შეიყვანეთ თქვენი წონა (კგ): "))
    height = float(input("შეიყვანეთ თქვენი სიმაღლე (მ): "))     
    bmi = weight / (height ** 2)

except ValueError:
    print("გთხოვთ შეიყვანოთ რიცხვითი მნიშვნელობები.")

except ZeroDivisionError:
    print("სიმაღლე არ შეიძლება იყოს ნული.")

else:

    print()

    if ( weight <= 0 or height <= 0 ):
        print("წონა და სიმაღლე უნდა იყოს დადებითი რიცხვები.")

    elif ( weight > 500 or height > 3 ):
        print("გთხოვთ შეიყვანოთ რეალური მონაცემები და ყურადღება მიაციეთ შესაყვანი მონაცემების ერთეულებს.")   
        
    else:

        print(f"თქვენი BMI არის: {round(bmi, 2)}", end=" - ")

        if bmi < 19:
            print("თქვენ ხართ underweight.")
        elif 19 <= bmi <= 25:
            print("თქვენ ხართ normalweight.")
        else:
            print("თქვენ ხართ overweight.")


input("\nგთხოვთ დააჭიროთ Enter-ს გაგრძელებისთვის...\n")

# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.

print("-"*50)
print("დავალება #2: კალკულატორი\n")



try:

    value_1 = float(input("შეიყვანეთ პირველი რიცხვი: ").strip())
    value_2 = float(input("შეიყვანეთ მეორე რიცხვი: ").strip())
    operator = input("შეიყვანეთ ოპერატორი (+, -, *, /): ").strip()

    print()

    if operator == "+":
        result = value_1 + value_2
        print(f"{value_1} + {value_2} = {result}")

    elif operator == "-":
        result = value_1 - value_2
        print(f"{value_1} - {value_2} = {result}")

    elif operator == "*":
        result = value_1 * value_2
        print(f"{value_1} * {value_2} = {result}")

    elif operator == "/":
        result = value_1 / value_2
        print(f"{value_1} / {value_2} = {result}")

    else:
        print("შეცდომა: არასწორი ოპერატორი. გთხოვთ გამოიყენოთ მხოლოდ +, -, *, ან /.")

except ValueError:
    print("შეცდომა: გთხოვთ შეიყვანოთ რიცხვითი მნიშვნელობები.")

except ZeroDivisionError:
    print("შეცდომა: განაყოფი არ შეიძლება იყოს ნული.")

except Exception as e:
    print(f"შეცდომა: {e}")

else:
    print("ოპერაცია წარმატებით შესრულდა.")


input("\nგთხოვთ დააჭიროთ Enter-ს გაგრძელებისთვის...\n")

# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული რიცხვები. თუ რიცხვები განსხვავებულია, 
# იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!

print("-"*50)
print("დავალება #3: უმეტესი რიცხვი\n")

try:
    num1 = float(input("შეიყვანეთ პირველი რიცხვი: ").strip())
    num2 = float(input("შეიყვანეთ მეორე რიცხვი: ").strip())

    if num1 == num2:

        print("\nგთხოვთ შეიყვანოთ განსხვავებული რიცხვი.\n")

    else:

        num3 = float(input("შეიყვანეთ მესამე რიცხვი: ").strip())

        if num3 == num2 or num3 == num1:

            print("\nგთხოვთ შეიყვანოთ განსხვავებული რიცხვი.\n")  

        else:

            largest = num1

            if largest < num2:
                largest = num2

            if largest < num3:
                largest = num3

            print(f"\nყველაზე დიდი რიცხვია: {largest}")

except ValueError:

    print("\nშეცდომა: გთხოვთ შეიყვანოთ რიცხვითი მნიშვნელობები.")



print("\nhomework #4 დასრულებულია. ნახვამდის!")
