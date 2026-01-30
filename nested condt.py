p1..

num = int(input("Enter a number: "))

if num >= 0:
    if num == 0:
        print("Number is Zero")
    else:
        print("Number is Positive")
else:
    print("Number is Negative")


p2..

a, b, c = map(int, input("Enter three numbers: ").split())

if a > b:
    if a > c:
        print(f"Largest number is {a}")
    else:
        print(f"Largest number is {c}")
else:
    if b > c:
        print(f"Largest number is {b}")
    else:
        print(f"Largest number is {c}")

p3..

num = int(input("Enter a number: "))

if num % 2 == 0:
    if num > 0:
        print("Even and Positive")
    else:
        print("Even and Negative")
else:
    if num > 0:
        print("Odd and Positive")
    else:
        print("Odd and Negative")
p4..

age = int(input("Enter age: "))

if age >= 18:
    if age >= 65:
        print("Eligible to vote (Senior Citizen)")
    else:
        print("Eligible to vote (Adult)")
else:
    print("Not eligible to vote")


p5..

year = int(input("Enter a year: "))

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Leap Year")
        else:
            print("Not a Leap Year")
    else:
        print("Leap Year")
else:
    print("Not a Leap Year")


p6..

marks = int(input("Enter marks: "))

if marks >= 90:
    if marks >= 95:
        print("Grade: A+")
    else:
        print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
else:
    print("Fail")


p7..

a, b, c = map(int, input("Enter three sides of the triangle: ").split())

if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")


p8..

char = input("Enter a character: ").lower()

if char in "aeiou":
    print("Vowel")
else:
    print("Consonant")


p9..

age = int(input("Enter age: "))

if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
else:
    print("Adult")

p10..

num = int(input("Enter a number: "))

if num % 5 == 0:
    if num % 11 == 0:
        print("Divisible by both 5 and 11")
    else:
        print("Divisible by 5 but not 11")
else:
    print("Not divisible by 5 and 11")


p11..

num = int(input("Enter a number: "))

if num % 3 == 0:
    if num % 7 == 0:
        print("Multiple of both 3 and 7")
    else:
        print("Multiple of 3")
elif num % 7 == 0:
    print("Multiple of 7")
else:
    print("Not a multiple of 3 or 7")


p12..

bmi = float(input("Enter BMI: "))

if bmi < 18.5:
    print("Underweight")
elif bmi < 24.9:
    print("Normal weight")
elif bmi < 29.9:
    print("Overweight")
else:
    print("Obese")


p13..

units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 1.5
elif units <= 300:
    bill = (100 * 1.5) + (units - 100) * 2.5
else:
    bill = (100 * 1.5) + (200 * 2.5) + (units - 300) * 3.5

print(f"Total Bill: ${bill}")


p14..

salary = int(input("Enter salary: "))
experience = int(input("Enter years of experience: "))

if experience > 5:
    bonus = salary * 0.10
elif experience > 3:
    bonus = salary * 0.05
else:
    bonus = 0

print(f"Bonus: ${bonus}")


p15..

num = int(input("Enter a number: "))

if 10 <= num <= 50:
    print("Within range")
else:
    print("Out of range")


p16..

age = int(input("Enter age: "))

if age < 5:
    print("Free Entry")
elif age < 18:
    print("Child Ticket: $10")
elif age < 60:
    print("Adult Ticket: $20")
else:
    print("Senior Citizen Ticket: $15")


p17..

a, b, c = map(int, input("Enter three angles: ").split())

if a + b + c == 180:
    print("Valid Triangle")
else:
    print("Invalid Triangle")


p18..

signal = input("Enter signal color (Red, Yellow, Green): ").lower()

if signal == "red":
    print("Stop")
elif signal == "yellow":
    print("Get Ready")
elif signal == "green":
    print("Go")
else:
    print("Invalid Signal")


p19..

balance = 1000
amount = int(input("Enter withdrawal amount: "))

if amount <= balance:
    if amount % 100 == 0:
        balance -= amount
        print(f"Transaction Successful. New Balance: ${balance}")
    else:
        print("Enter amount in multiples of 100")
else:
    print("Insufficient balance")


p20..

password = input("Enter password: ")

if len(password) >= 8:
    if any(char.isdigit() for char in password):
        if any(char.isupper() for char in password):
            print("Strong Password")
        else:
            print("Add at least one uppercase letter")
    else:
        print("Add at least one number")
else:
    print("Password too short")
