import random 

my_tasks = []
my_tasks.append("სავარჯიში #1. რიცხვების ჯამი და საშუალო")
my_tasks.append("სავარჯიში #2. ლისტის უნიკალური ელემენტები")
my_tasks.append("სავარჯიში #3. სიების გენერაცია")   
my_tasks.append("სავარჯიში #4. თანამშრომლების ასაკის ძიება")

print(f"\nhomework #6:","-"*80,sep='\n')
for index, task in enumerate(my_tasks, start=1):
    print(f"{index}. {task}")
print("-"*80,sep='\n')

while True:
  
    choice = input(f"\nგთხოვთ აირჩიოთ რომელ სავარჯიშოს გსურთ შეასრულოთ: {1}-{len(my_tasks)};  '0' - პროგრამის დასრულება; 'm' - სავარჯიშოების მენიუ : ").strip()

    if choice == '0':
        print("\nhomework #6 დასრულებულია. ნახვამდის.\n")
        break

    elif choice == 'm':
        
        print(f"\nსავარჯიშოები:","-"*80,sep='\n')
        for index, task in enumerate(my_tasks, start=1):
            print(f"{index}. {task}")
        print("-"*80,sep='\n')

    elif choice == '1':

        print('\nსავარჯოში #1. რიცხვების ჯამი და საშუალო',"-"*80,sep='\n')
        #1. შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, გამოთვალეთ ყველა რიცხვის ჯამი და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!

        while True:
            try:
                numbers = input("შეიყვანეთ მთელი რიცხვების სია, რომელიც უნდა იყოს მინიმუმ 5 ელემენტიანი, ელემენტები უნდა იყოს ერთმანეთისგან გამოყოფილი space-ით: ").strip().split()
                numbers = [int(i) for i in numbers]
                if len(numbers) < 5:
                    raise Exception()
                break
            except:
                print("\nგთხოვთ შეიყვანოთ მინიმუმ 5 მთელი რიცხვი, space-ით გამოყოფილი!")

        sum_numbers = 0
        for number in numbers:
            sum_numbers += number

        average = sum_numbers / len(numbers)

        print(f"\nთქვენ მიერ შეყვანილი რიცხვების ჯამი არის: {sum_numbers}, ხოლო საშუალო არის: {average}")


        input("\nსავარჯიში #1 დასრულებულია. გთხოვთ დააჭიროთ Enter-ს გაგრძელებისთვის...")

    elif choice == '2':

        print('\nსავარჯოში #2. ლისტის უნიკალური ელემენტები',"-"*80,sep='\n')
        # 2. მოცემულია სია ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1], დაწერეთ ლოგიკა, როემლიც ამ ლისტში დატოვებს უნიკალურ
        # ელემენტებს, ანუ არ განმეორდება ელემენტები. არ გამოიყენოთ set!

        my_list = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

        print(f"\nმოცემულია სია: {my_list}")

        unique_list = []
        for item in my_list:
            if item not in unique_list:
                unique_list.append(item)

        print(f"\nეს კი მისგან ამოღებული უნიკალური ელემენტების სიაა: {unique_list}")


        input("\nსავარჯიში #2 დასრულებულია. გთხოვთ დააჭიროთ Enter-ს გაგრძელებისთვის...")

    elif choice == '3':

        print('\nსავარჯიში #3. სიების გენერაცია',"-"*80,sep='\n')
        # 3. დააგენერირეთ 20 ელემენტიანი რიცხვების სია, რომელიც შევსებული იქნება -50 დან 50-მდე შემთხვევითი რიცხვებით და შექმნით მეორე 
        # სია, რომელიც პირველი სიიდან იქნება შევსებული მხოლოდ ლუწი რიცხვებით და დაბეჭდეთ ორივე სია.


        numbers_list = [random.randint(-50, 50) for _ in range(20)]
        even_numbers_list = [num for num in numbers_list if num % 2 == 0]

        print(f"\n20 ელემენტიანი random სია : {numbers_list}")
        print(f"\nლუწი რიცხვების სია პირველი სიიდან: {even_numbers_list}")

        input("\nსავარჯიში #3 დასრულებულია. გთხოვთ დააჭიროთ Enter-ს გაგრძელებისთვის...")

    elif choice == '4':

        print('\nსავარჯიში #4. ინტერაქცია tuple-ბის სიასთან',"-"*80,sep='\n')
        # 4. მოცემულია სია:
        # (სახელი, გვარი, ასაკი)
        # persons = [
        #     ('Kelly', 'Simpson', 26),
        #     ('Erika', 'Stephens', 24),
        #     ('Cheryl', 'Dunn', 30),
        #     ('Amy', 'Larsen', 49),
        #     ('Christine', 'Gordon', 23),
        #     ('Monica', 'Huff', 38),
        #     ('David', 'Nixon', 36),
        #     ('Cindy', 'Escobar', 41),
        #     ('Cindy', 'White', 33), 
        #     ('Joel', 'Hall', 43),
        #     ('Steven', 'Winters', 28),
        #     ('Alex', 'Cole', 68),
        #     ('Alex', 'Smith', 32),
        #     ('Alex', 'White', 42),
        #     ('Brittany', 'Thompson', 18),
        #     ('Ernest', 'Young', 43),
        #     ('Traci', 'Wells', 38),
        #     ('Andrew', 'Flores', 61),
        #     ('Christopher', 'Lewis', 29),
        #     ('Kevin', 'Willis', 57),
        #     ('Kayla', 'Lucas', 28),
        #     ('Michelle', 'Rush', 43),
        #     ('Thomas', 'Mason', 37)
        # ]

        # დაწერეთ უსასრულო ციკლი, რომელშიც მომხმარებელს ჰკითხავთ სახელს, თუ სახელი იქნება მოცემულ სიაში, შემდეგ ჰკითხეთ გვარი და გვარიც თუ იქნება,
        # დაბეჭდეთ მისი ასაკი, ხოლო თუ არ იქნება სახელი დაბეჭდეთ რომ არ არის მოცემული სახელი, შესაბამისად გვარი აღარ ჰკითხოთ, ანალოგიურად
        # მოიქეცით გვარის კითხვის შემთხვევაშიც. ციკლი უნდა გაჩერდეს იმ შემთხვევაში თუ მომხმარებელი შემოიყვანს სიტყვას "stop".

        customers = [
            ('Kelly', 'Simpson', 26),
            ('Erika', 'Stephens', 24),
            ('Cheryl', 'Dunn', 30),
            ('Amy', 'Larsen', 49),
            ('Christine', 'Gordon', 23),
            ('Monica', 'Huff', 38),
            ('David', 'Nixon', 36),
            ('Cindy', 'Escobar', 41),
            ('Cindy', 'White', 33), 
            ('Joel', 'Hall', 43),
            ('Steven', 'Winters', 28),
            ('Alex', 'Cole', 68),
            ('Alex', 'Smith', 32),
            ('Alex', 'White', 42),
            ('Brittany', 'Thompson', 18),
            ('Ernest', 'Young', 43),
            ('Traci', 'Wells', 38),
            ('Andrew', 'Flores', 61),
            ('Christopher', 'Lewis', 29),
            ('Kevin', 'Willis', 57),
            ('Kayla', 'Lucas', 28),
            ('Michelle', 'Rush', 43),
            ('Thomas', 'Mason', 37)
        ]

        while True:
            name = input("\nმოიძიე შენი თანამშრომლის წლოვანება სახელისა და გვარის მიხედვით. ჯერ სახელი შეიყვანე, ან შეიყვანე 'stop' ძიების დასასრულებლად: ").strip().capitalize()
            if name.lower() == 'stop':
                print("\n#4 სავარჯიშო დასრულებულია.")
                break

            surname = input("გთხოვთ შეიყვანოთ გვარი: ").strip().capitalize()
            if surname.lower() == 'stop':
                print("\n#4 სავარჯიშო დასრულებულია.")
                break

            found = False
            for customer in customers:
                if customer[0].lower() == name.lower() and customer[1].lower() == surname.lower():
                    print(f"\n{name} {surname}-ის ასაკი არის: {customer[2]}")
                    found = True
                    break

            if not found:
                print(f"\n{name} {surname}-ის მონაცემები არ მოიძებნა.")


    else:
        print(f"\nERROR: გთხოვთ შეიყვანოთ სწორი ნომერი 1-დან {len(my_tasks)}-ის ჩათვლით, ან შეიყვანოთ '0' პროგრამის დასასრულებლად.")