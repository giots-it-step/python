print("homework #5\n")

print('სავარჯიშო 1: რიცხვის ფაქტორიალი.',"-"*80,sep='\n')

# 1. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება რიცხვს და გამოითვლის ამ რიცხვის ფაქტორიალს, შეგახსენებთ რომ ფაქტორიალი 
# არის ამ რიცხვის ნამრავლი ყველა მთელ რიცხვზე 1-მდე, ანუ 5-ის ფაქტორიალი არის 5 X 4 X 3 X 2 X 1 (დაწერეთ for ლუპის გამოყენებით)

while True:
    try:
        number = int(input("შეიყვანეთ რიცხვი ფაქტორიალის გამოსათვლელად: ").strip())
        if number <= 0:
            raise Exception()

        factorial = 1
        sequence_actions = ""
        for i in range(number , 0, -1):
            
            factorial *= i
            sequence_actions += f"{i} x "

        sequence_actions = sequence_actions.rstrip(" x ")

        print(f"{number}-ის ფაქტორიალი არის: {sequence_actions} = {factorial}")

        break

    except Exception:
        print("!!! შეიყვანეთ მთელი დადებითი რიცხვი ფაქტორიალის გამოსათვლელად: ")


input("\nგთხოვთ დააჭიროთ Enter-ს გაგრძელებისთვის...")

print('\nსავარჯიშო 2: გამრავლების ტაბულა.',"-"*80,sep='\n')
# 2. დაწერეთ გამრავლების ტაბულა ციკლების გამოყენებით, მაგალითად ასეთი სახით:
# 1 * 1 = 1
# 1 * 2 = 2
# 1 * 3 = 3
# .........
# 9 * 7 = 63
# 9 * 8 = 72
# 9 * 9 = 81


#version 1
n = int(input("შეიყვანეთ რიცხვი გამრავლების ტაბულისთვის (1-დან n-მდე), შენ მითხარი n : ").strip())
columns = int(input(f"მე უნდა დავაგენერირო 1-{n} რიცხვების გამრაველბის ტაბულა. \nიმისათვის რომ შენთვის მოსახერხებელ ფორმატში დავაგენერირო მითხარი რამდენი სვეტად გავანაწილო ტაბულა: ").strip())

c_width = len(str(n))*2 + len(str(n * n)) + 10


sep = " | "

string = ""

if (n+1) % columns != 0:
    additional_rows = 1
else:
    additional_rows = 0

horizontal_full_line =  "\n" + "-"*((c_width + len(sep)) * columns + len(sep))
horizontal_last_line =  "\n" + "-"*((c_width + len(sep)) * ((n) % columns) + len(sep))


for z in range(0, int((n+1)/columns) + additional_rows):
    if z*columns < n:
        string += horizontal_full_line 
        for j in range(1, (n+1)):
            string += "\n"+sep
            for i in range(1, columns + 1):
                if i+z*columns<=n:
                    cur_string = f" {i+z*columns} * {j} = {(i+z*columns) * j} "
                    string += cur_string + " "*(c_width - len(cur_string)) + " | "



if n % columns == 0 and z == int((n+1)/columns):
    string += horizontal_full_line 
else:
    string += horizontal_last_line

print(string)

input("\nგთხოვთ დააჭიროთ Enter-ს გაგრძელებისთვის...")

print('\nსავარჯიშო 3: მოლარე.',"-"*80,sep='\n')
# 3. ჩავთვალოთ რომ გვაქვს აპარატი, რომელშიც უნდა გადავიხადოთ რაღაც სერვისის გადასახადი, რომლის ღირებულებაც არის 50 ლარი,
# ხოლო აპარატი იღებს მხოლოდ 5, 10 და 20 ლარიან კუპიურებს და გვიბრუნებს ასევე ხურდას.

# დაწერეთ პროგრამა, რომელიც ბეჭდავს გადასახადი თანხის ოდენობას, შემდეგ მომხმარებელს სთხოვს მოათავსოს კუპიურა, თუ კუპიურა არ არის ვალიდური,
# დაბეჭდოს რომ შეიტანოს ვალიდური კუპიურა. თუ კუპიურა ვალიდურია, დაბეჭდოს რაც დარჩა გადასახდელი თანხა და კვლავ სთხოვოს მომხმარებელს კუპიურის 
# მოთავსება, მანამ სანამ, გადასახდელი თანხა არ განულდება. ბოლოს კი დაუწეროს რამდენი ეკუთვნის ხურდა. ანუ ბოლო იტერაციაზე თუ დარჩენილია 
# მაგალითად გადასახდელი თანხა 10 ლარი და მომხმარებელი შეიტანს 20 ლარიანს, დაუწეროს რომ ეკუთვნის 10 ლარი ხურდა.


price = 50

while True:
    try:
        accepted = int(input(f"გადასახადი თანხის ოდენობა არის {price} ლარი. გთხოვთ შეიტანოთ კუპიურა (5, 10 ან 20 ლარი): ").strip())
        if accepted not in [5, 10, 20]:
            raise Exception()

        price -= accepted

        if price > 0:
            print(f"გადასახდელი თანხა დარჩა: {price} ლარი.")
        else:
            change = abs(price)
            print(f"გადასახდელი თანხა განულდა. თქვენ მიიღებთ ხურდას: {change} ლარი.")
            break
        
    except Exception:
        print("შეიყვანეთ მხოლოდ რიცხვი (5, 10 ან 20 ლარი).")

print("\nhomework #5 დასრულებულია. ნახვამდის!")