# 1Q.Positive, Negative, or Zero: Given n = -15,
#  write a conditional check to print whether n is positive, negative, or zero.


#my code
# n=0
# if n>0:
#     print("The n is positive")
# elif n<0:
#     print("The n is negative")
# else:                         (doubt:can we write conditons in else like n=0)
#     print("The n is zero")

#gemini code
# n = -15

# if n > 0:
#     print(f"{n} is positive")
# elif n < 0:
#     print(f"{n} is negative")
# else:
#     print("The number is zero")


# 2Q.Divisibility by Both 3 and 5: Given num = 30, 
# check whether num is divisible by both 3 and 5, only one of them, or neither.

#my code

# num=22
# if num%5 and num%3:
#     print("It is Divisible by both 3 and 5")
# elif num%5 or num%3:
#     print("It is Divisible by 3 or 5")
# else:
#     print("It is not Divisible")

# (doubt:for divisibility what is better / or %)

#gemini code

# num = 30

# if num % 3 == 0 and num % 5 == 0:
#     print(f"{num} is divisible by both 3 and 5")
# elif num % 3 == 0:
#     print(f"{num} is divisible by 3 only")
# elif num % 5 == 0:
#     print(f"{num} is divisible by 5 only")
# else:
#     print(f"{num} is divisible by neither 3 nor 5")


# 3Q.Largest of Three Numbers: Given a = 45, b = 82, and c = 67,
# print which variable holds the largest value.

#my code

# a=7
# b=92
# c=102

# if a>b and a>c:
#     print("a is the Largest Value")
# elif b>a and b>c:
#     print("b is the Largest Value")
# elif c>a and c>b:
#     print("c is the Largest Value")

#gemini code

# a = 45
# b = 82
# c = 67

# if a >= b and a >= c:
#     print(f"Largest is a = {a}")
# elif b >= a and b >= c:
#     print(f"Largest is b = {b}")
# else:
#     print(f"Largest is c = {c}")


# 4Q.Leap Year Check: Given year = 2024,
#  determine whether it is a leap year (divisible by 400, or divisible by 4 and not by 100).

#my code

# year=2000
# if year%400 or year%4 and year%100!=0:
#     print("This is a Leap Year")
# else:
#     print("This is not a Leap Year")

#gemini code

# year = 2024

# if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
#     print(f"{year} is a leap year")
# else:
#     print(f"{year} is not a leap year")


# 5Q.Last Digit Check: Given value = 187, 
# check whether its last digit (using % 10)
# is greater than 5 or less than or equal to 5.

#gemini code
# value = 187
# last_digit = value % 10

# if last_digit > 5:
#     print(f"Last digit ({last_digit}) is greater than 5")
# else:
#     print(f"Last digit ({last_digit}) is 5 or less")


# 6Q.Absolute Difference Threshold: Given x = 12 and y = 29, 
# check if the absolute difference between x and y is strictly greater than 10.

#my code

# x=40
# y=9

# if x-y>=10:
#     print("Greater than 10")
# else:
#     print("less than 10")

#gemini code

# x = 12
# y = 29

# if y > x:
#     diff = y - x
# else:
#     diff = x - y

# if diff > 10:
#     print(f"Absolute difference ({diff}) is greater than 10")
# else:
#     print(f"Absolute difference ({diff}) is 10 or less")

#7Q.Type Check Before Math: Given raw = "42", 
# check if raw is an int (type(raw) is int or isinstance); 
# if it is, double it, otherwise print a message that it is not an integer.

#my code

# raw=42
# if raw==int:
#     print(f"{raw}is an integer")

#gemini code

# raw = "42"
# if type(raw) is int:
#     result = raw * 2
#     print(f"Doubled value: {result}")
# else:
#     print(f"Cannot double: '{raw}' is not an integer")


# 8Q.Eligible to Vote and Drive: Given age = 17 and has_id = True, 
# check if the person is at least 18 and has an ID, 
# or only one of those conditions is met.

#my code
# age=24
# has_id=False

# if age>=18:
#     print("The person is eligible for voting")
# elif has_id==True:
#     print("ID Available")
# elif age>=18 or has_id==True:
#     print("only one conditon is met")

#gemini code
# age = 17
# has_id = True

# if age >= 18 and has_id:
#     print("Eligible for both voting and driving")
# elif age >= 18 or has_id:
#     print("Only one eligibility condition is met")
# else:
#     print("Not eligible for either")




# 9Q.Truthy / Falsy Check: Given username = "", 
# use a conditional statement to print "Valid username" if it is truthy
#or "Username cannot be empty" if it is falsy.

#my code
# username="omarqutubuddin"
# if username==True:
#     print("Valid Username")
# elif username==False:
#     print("Username cannot be empty")
# else:
#     print("provide a username please")

#gemini code
# username = "asjdsn"

# if username:
#     print("Valid username")
# else:
#     print("Username cannot be empty")




# 10Q.Temperature & Weather Advisory: Given temp_c = 38.5 (a float) and is_humid = True (bool),
# print a heat warning if temp_c >= 35 and is_humid is True, 
# a mild warm message if temp_c >= 25, or "Cool weather" otherwise.

#my code
# temp_c=28
# is_humid=True

# if temp_c>=35 and is_humid==True:
#     print("Heat Warning")
# elif temp_c>=25:
#     print("Cool Weather")

#gemini code
# temp_c = 38.5
# is_humid = True

# if temp_c >= 35 and is_humid:
#     print("Heat warning: high temperature and humidity")
# elif temp_c >= 25:
#     print("Mild warm weather")
# else:
#     print("Cool weather")


# 11Q.Identity vs. Equality: Given x = 100 and y = 100.0, 
# compare them using == and is inside if/elif/else branches and print what matches.

#my code
# x=100
# y=100.45

# if x==y:
#     print("Equal")
# elif x!=y:
#     print("Not Equal")

#gemini code
# x = 100
# y = 100.0

# if x == y and x is y:
#     print("Equal in value and same object in memory")
# elif x == y:
#     print("Equal in value, but different objects")
# elif x is y:
#     print("Same object in memory, but not equal in value")
# else:
#     print("Neither equal in value nor same object")


# 12Q.String Length Check: Given code = "PY2026", check if the length of code is equal to 6, 
# shorter than 6, or longer than 6.

#my code
# code="PY"
# l=(len(code))
# print(l)
# if l==6:
#     print("Equal Length")
# elif l<=6:
#     print("Shorter Length") 
# elif l>=6:
#     print("Longer Length")

#gemini code
# code = "PY2026"
# length = len(code)

# if length == 6:
#     print(f"'{code}' has exact length 6")
# elif length < 6:
#     print(f"'{code}' is shorter than 6 characters ({length})")
# else:
#     print(f"'{code}' is longer than 6 characters ({length})")


# 13Q.Case & Character Check: Given ch = "A", 
# check whether ch is an uppercase letter ("A" <= ch <= "Z"), 
# a lowercase letter ("a" <= ch <= "z"), or something else.

#my code

# ch="J"
# if ch==("A"<=ch<="Z"):
#     print("Capital Letter")
# elif ch==("a" <= ch <= "z"):
#     print("Small Letter")

#gemini code
# ch = "A"

# if "A" <= ch <= "Z":
#     print(f"'{ch}' is an uppercase letter")
# elif "a" <= ch <= "z":
#     print(f"'{ch}' is a lowercase letter")
# else:
#     print(f"'{ch}' is not an ASCII letter")


# 14Q.Substring Presence: Given msg = "Welcome to Python 3",
# check if "Python" is present in msg (case-sensitive) and print an appropriate message.

# my code
# msg="Welcome to Python 3"
# if "Welcome" in msg:
#     print("yes it is there")
# else:
#     print("Its not there")

#gemini code
# msg = "Welcome to Python 3"

# if "Python" in msg:
#     print("Substring 'Python' found in message")
# else:
#     print("Substring 'Python' not found in message")



# 15Q.Grade Boundary Check: Given score = 84.5 (float),
# assign and print a grade ("A" for 90 and above, "B" for 80 to 89.9, "C" for 70 to 79.9,
# and "Below C" otherwise) using if, elif, and else.

#my code

# score=100
# if score>=90:
#     print("A")
# elif score>=80:
#     print("B")
# elif score>=70:
#     print("C")
# else:
#     print("FAIL")

#gemini code
# score = 84.5

# if score >= 90:
#     grade = "A"
# elif score >= 80:
#     grade = "B"
# elif score >= 70:
#     grade = "C"
# else:
#     grade = "Below C"

# print(f"Score {score} -> Grade {grade}")


