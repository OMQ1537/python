# 1Q.Positive vs. Non-Positive: Given nums = [4, -2, 0, 7, -9, 3],
# print whether each element is positive or zero/negative.

#my code

# num=[1,4,7,0,-8,-0,-10]

# for i in range(8):
#     #print(num[i])
#     if num[i]>0:
#         print(num[i],"is Positive")
#     elif num[i]<0:
#         print(num[i],"is Negative")
#     elif num[i]==0:
#         print(num[i],"is Zero")

#gemini code

# nums = [4, -2, 0, 7, -9, 3]

# for n in nums:
#     if n > 0:
#         print(n, "is positive")
#     else:
#         print(n, "is zero or negative")


# 2Q.Greater Than 50: Given scores = [45, 80, 50, 92, 18, 61], 
# print which values are greater than 50 and which are not.

#my code

# scores=[90,51,55,27,30,58,7,99]
# for i in range(len(scores)):
#     if scores[i]>50:
#         print(scores[i],"is greater than 50")
#     elif scores[i]<50:
#         print(scores[i],"is less than 50")

#gemini code

# scores = [45, 80, 50, 92, 18, 61]

# for i in range(len(scores)):
#     if scores[i] > 50:
#         print(scores[i], "is greater than 50")
#     else:
#         print(scores[i], "is not greater than 50")


# 3Q.Divisible by 5: Given nums = [10, 12, 25, 33, 40, 7],
# print whether each number is divisible by 5 or not.

#my code

# num=[15,9,45,60,98,7,89]

# for i in range(len(num)):
#     if num[i]%5==0:
#         print(num[i],"is Divisible by 5")
#     else:
#         print(num[i],"is not Divisble by 5")

#gemini code

# nums = [10, 12, 25, 33, 40, 7]

# for n in nums:
#     if n % 5 == 0:
#         print(n, "is divisible by 5")
#     else:
#         print(n, "is not divisible by 5")

# 4Q.Count Even Numbers: Given nums = [5, 4, 8, 1, 3, 9, 2, 10, 6, 7],
# count and print how many even numbers are in the list.

#my code

# num=[2,7,0,12,45,26,12,55,88,97]

# for i in range(len(num)):
#     count(num[i])
#     if num[i]%2==0:
#         print(num[i],"is Divisible by 2")

#gemini code(doubt:explaination of code)

# nums = [5, 4, 8, 1, 3, 9, 2, 10, 6, 7]
# even_count = 0

# for i in range(len(nums)):
#     if nums[i] % 2 == 0:
#         even_count = even_count + 1

# print("Even count:", even_count)


# 5Q.Sum of Positives: Given nums = [6, -3, 8, -1, 0, 5], 
# add only the positive numbers into total and print total.

# my code

# num=[8,2,-9,4,-8,-9,1]

# for i in range(len(num)):
#     if num[i]>0:
#         x=num[i]
#     sum(x)
#     print(x)

# gemini code

# nums = [6, -3, 8, -1, 0, 5]
# total = 0

# for n in nums:
#     if n > 0:
#         total = total + n

# print("Sum of positives:", total)



# 6Q.Pass or Fail: Given marks = [35, 78, 29, 90, 40, 15],
# print "Pass" for marks >= 40 and "Fail" otherwise.

#my code

# marks=[35,20,55,90,12,31,39,55]
# for i in range(len(marks)):
#     if marks[i]>=40:
#         print(marks[i],"Pass")
#     else:
#         print(marks[i],"Fail")

# gemini code

# marks = [35, 78, 29, 90, 40, 15]

# for m in marks:
#     if m >= 40:
#         print(m, "Pass")
#     else:
#         print(m, "Fail")


# 7Q.Multiple of 3 or 7: Given nums = [3, 14, 10, 21, 8, 9], 
# print whether each number is a multiple of 3 or 7 (or), or neither.

#my code

# num=[4,9,3,7,8,12,46,49]
# for i in range(len(num)):
#     if num[i]%3==0:
#         print(num[i],"is divisible by 3")
#     if num[i]%7==0:
#         print(num[i],"is divisible by 7")
#     else:
#         print(num[i],"is neither Divisble by 3 and 7")

#gemini code
# nums = [3, 14, 10, 21, 8, 9]

# for n in nums:
#     if n % 3 == 0 or n % 7 == 0:
#         print(n, "is a multiple of 3 or 7")
#     else:
#         print(n, "is neither a multiple of 3 nor 7")



# 8Q.Three-Way Sign Check: Given nums = [-5, 0, 12, -1, 8, 0], 
# count how many numbers are positive, negative, and zero using if/elif/else.

#my code

# num=[2,-9,8,-5,0,14,-8]

# for i in range(len(num)):
#     if num[i]>0:
#         print(num[i],"is Positive")
#     elif num[i]<0:
#         print(num[i],"is negative")
#     elif num[i]==0:
#         print(num[i],"is Zero")
    
#gemini code
# nums = [-5, 0, 12, -1, 8, 0]
# pos = 0
# neg = 0
# zero = 0

# for n in nums:
#     if n > 0:
#         pos = pos + 1
#     elif n < 0:
#         neg = neg + 1
#     else:
#         zero = zero + 1

# print("Positive:", pos, "Negative:", neg, "Zero:", zero)

# 9Q.Discount Eligibility: Given prices = [120, 450, 99, 500, 250],
#  print "Discount" if a price is >= 250 and "No Discount" otherwise.

#my code

# prices=[150,200,300,1000,259,500,99]

# for i in range(len(prices)):
#     if prices[i]>=250:
#         print("Discount for",prices[i])
#     else:
#         print("No Discount for",prices[i])

#gemini code

# prices = [120, 450, 99, 500, 250]

# for p in prices:
#     if p >= 250:
#         print(p, "Discount")
#     else:
#         print(p, "No Discount")

# 10Q.Even Index Check: Given nums = [11, 22, 33, 44, 55, 66], 
# print only the elements located at even indices (i % 2 == 0).

#my code

# num=[11, 22, 33, 44, 55, 66]

# for i in range(len(num)):
#     if num[i]%2==0:
#         print(num[i])

#gemini code(doubt code explaination)
# nums = [11, 22, 33, 44, 55, 66]

# for i in range(len(nums)):
#     if i % 2 == 0:
#         print("Index", i, "->", nums[i])
 

# 11Q.Reverse a Word: Given word = "python",
#  build rev = "" using a reverse for loop and print rev.

#my code

# word="python"

# rev=""

# for i in range(len(word)-1,-1,-1):
#     ch=word[i]
#     rev=rev+ch

# print(rev)

# gemini code
# word = "python"
# rev = ""

# for i in range(len(word) - 1, -1, -1):
#     ch = word[i]
#     rev = rev + ch

# print(rev)


# 12Q.Vowel Counter: Given text = "education",
#  count and print how many vowels (a, e, i, o, u) are in text.

#my code

# text="education"
# vowels=0
# for i in range(len(text)):
#     if text[i] in "aeiou":
#         vowels=vowels+1
# print("There are",vowels,"vowels in text")

# gemini code
# text = "education"
# vowels = 0

# for ch in text:
#     if ch in "aeiou":
#         vowels = vowels + 1

# print("Vowel count:", vowels)

# 13Q.Consonant Counter: Given text = "computer", 
# count how many characters are not in "aeiou".

#my code

# text="computer"
# vowels=0

# for i in range(len(text)):
#     if text[i] not in "aeiou":
#         vowels=vowels+1
# print(vowels)

# gemini code
# text = "computer"
# consonants = 0

# for ch in text:
#     if ch not in "aeiou":
#         consonants = consonants + 1

# print("Consonant count:", consonants)

# 14Q.Space Counter: Given sentence = "hi there friend",
# count how many spaces (" ") appear in the string.

#my code

# sentence="hi there world,I am a Programmer"
# spaces=0
# for i in range(len(sentence)):
#     if sentence[i] in " ":
#         spaces=spaces+1
# print(spaces)

# gemini code
# sentence = "hi there friend"
# spaces = 0

# for ch in sentence:
#     if ch == " ":
#         spaces = spaces + 1

# print("Spaces:", spaces)


# 15Q.Target Letter Check: Given word = "banana", 
# count how many times "a" appears in word.

#my code


# word="banana"
# count=0

# for i in range(len(word)):
#     if word[i] in "a":
#         count=count+1
# print(count)

# gemini code
# word = "banana"
# count_a = 0

# for ch in word:
#     if ch == "a":
#         count_a = count_a + 1

# print("Count of 'a':", count_a)

# 16Q.Uppercase Check: Given text = "PyThOn", 
# print each character along with whether it is uppercase ("A" <= ch <= "Z") or not.

#my code


# text="PythOn"
# for i in range(len(text)):

#     if "A"<=text[i]<="Z":
#         print(text[i])

# gemini code
# text = "PyThOn"

# for ch in text:
#     if "A" <= ch <= "Z":
#         print(ch, "is uppercase")
#     else:
#         print(ch, "is not uppercase")



# 17Q.Digit vs. Non-Digit: Given code = "a1b2c3", 
# count how many characters are digits ("0" <= ch <= "9").

#my code


# code="a1b5do0a9"
# count=0

# for i in range(len(code)):
#     if "0"<=code[i]<="9":
#         count=count+1
# print(count)

# gemini code
# code = "a1b2c3"
# digits = 0

# for ch in code:
#     if "0" <= ch <= "9":
#         digits = digits + 1

# print("Digit count:", digits)



# 18Q.Build Filtered String: Given text = "a-b-c-d", 
# build a new string clean = "" containing everything except "-".

#my code


# text="a-b-c-d"
# # for i in text:
# if "-" in text:
#     print(text.replace("-",""))

# gemini code
# text = "a-b-c-d"
# clean = ""

# for ch in text:
#     if ch != "-":
#         clean = clean + ch

# print(clean)

# 19Q.First-Last Match Loop Check: Given word = "radar", 
# reverse it into rev with a loop, then check if word == rev: to print whether it is a palindrome.

#my code


# word="space"
# rev=""

# for i in range(len(word)-1,-1,-1):
#     ch=word[i]
#     rev=rev+ch
# print(rev)

# if word==rev:
#     print("palindrome")
# else:
#     print("It is not a Palindrome")

# gemini code
# word = "radar"
# rev = ""

# for i in range(len(word) - 1, -1, -1):
#     rev = rev + word[i]

# if word == rev:
#     print("yes it is palindrome")
# else:
#     print("It is not a palindrome")

# 20Q.Case-Insensitive Palindrome Prep: Given word = "Level",
# build a lowercase reversed string rev with a loop and compare it to word.lower().

#my code

# word="LeveL"
# rev=""

# for i in range(len(word)-1,-1,-1):
#     ch=word[i]
#     rev=rev+ch

# print(rev)

# if rev==word:
#     print(word.lower())

#gemini code(doubt:code explaination)

# word = "Level"
# low = word.lower()
# rev = ""

# for i in range(len(low) - 1, -1, -1):
#     rev = rev + low[i]

# if low == rev:
#     print("yes it is palindrome")
# else:
#     print("It is not a palindrome")

# 21Q.Sum of Evens Only: Given nums = [1, 2, 3, 4, 5, 6],
# calculate the sum of only the even numbers.

#my code

# num=[2,6,7,5,1,4,9,11,15,555,8888,9999]
# count=0

# for i in range(len(num)):
#     if num[i]%2==0:
#         count=count+1
# print(count)                #doubt:how should I print all the even numbers,
#                              # this code shows only the count of even numbers
# gemini code

# nums = [1, 2, 3, 4, 5, 6]
# even_sum = 0

# for n in nums:
#     if n % 2 == 0:
#         even_sum = even_sum + n

# print("Sum of evens:", even_sum)


# 22Q.Count Numbers in Range: Given nums = [5, 12, 18, 25, 30, 8],
# count how many values satisfy 10 <= x <= 25.

#my code

# num=[4,9,10,17,45,689,786,1111]
# count=0
# for i in range(len(num)):
#     if 10<=num[i]<=25:
#         count=count+1
# print(count)                   #doubt:why are we writing print statement after the for and if statement
                                
#gemini code

# nums = [5, 12, 18, 25, 30, 8]
# count = 0

# for x in nums:
#     if 10 <= x <= 25:
#         count = count + 1

# print("Count in range:", count)



# 23Q.Replace Negatives in Print: Given nums = [4, -1, 7, -5, 2],
# print 0 whenever a number is negative, otherwise print the number itself.

#my code

# num=[4,88,-909,76,-102,1,-989]
# for i in range(len(num)):
#     if num[i]<0:
#         print(num.replace("x","0"))
#     else:
#         print(num[i])
        
#gemini code                    Doubt:Explaination of the code
# nums = [4, -1, 7, -5, 2]

# for n in nums:
#     if n < 0:
#         print(0)
#     else:
#         print(n)

# 24Q.Double Small Numbers: Given nums = [3, 15, 8, 20, 1],
# print num * 2 if num < 10, else print num.

# my code

# num=[2,9,11,15,2.5,5,10,12]
# double=0

# for i in range(len(num)):
#     if num[i]<10:
#         double=double*2
#         print(double)

# gemini code
# nums = [3, 15, 8, 20, 1]

# for num in nums:
#     if num < 10:
#         print(num * 2)
#     else:
#         print(num)

# 25Q.Compare Against Target: Given nums = [10, 20, 30, 40, 50] and target = 30, 
# print "Equal", "Smaller", or "Greater" for each element.

#my code

# num=[22,29,30,25,99,1,45,23]
# target=30

# for i in range(len(num)):
#     if num[i]==target:
#         print(num[i],"is equal to 30")
#     elif num[i]>target:
#         print(num[i],"is greater than 30")
#     elif num[i]<target:
#         print(num[i],"is less than 30")

# gemini code
# nums = [10, 20, 30, 40, 50]
# target = 30

# for n in nums:
#     if n == target:
#         print(n, "Equal")
#     elif n < target:
#         print(n, "Smaller")
#     else:
#         print(n, "Greater")
    


# 26Q.Alternating Sign Print: Given nums = [2, 4, 6, 8, 10],
# print nums[i] with a + sign at even indices and - at odd indices.

#my code

# num=[1,5,2,6,0,22,999,101]

# for i in range(len(num)):
#     if num[i]%2==0:
#         print("+",num[i])
#     elif num[i]%2!=0:
#         print("-",num[i])

# gemini code
# nums = [2, 4, 6, 8, 10]

# for i in range(len(nums)):
#     if i % 2 == 0:
#         print("+" + str(nums[i]))
#     else:
#         print("-" + str(nums[i]))

# 27Q.Skip Zero in Product Check: Given nums = [2, 0, 3, 4],
# multiply only the non-zero values into prod = 1 and print prod.

#my code

# num=[22,0,55,9,0,45,2,0]
# prod=1

# for i in range(len(num)):
#     if num[i]>0:
#         print(num[i])
#         prod=prod*num[i]
# print(prod)

# gemini code
# nums = [2, 0, 3, 4]
# prod = 1

# for n in nums:
#     if n != 0:
#         prod = prod * n

# print("Product without zero:", prod)

# 28Q.Short vs. Long Words: Given words = ["hi", "hello", "go", "coding", "ok"],
# count how many strings have length <= 2.

#my code

# words=["hello","program","I","We","Ok","go","to","task"]
# count=0

# for i in range(len(words)):
#     if words[i]<=2:
#         count=count+1
# print(count)

# gemini code
# words = ["hi", "hello", "go", "coding", "ok"]
# short_count = 0

# for w in words:
#     if len(w) <= 2:
#         short_count = short_count + 1

# print("Short words:", short_count)



# 29Q.Check Any Negative Flag: Given nums = [3, 7, -2, 9, 1], 
# set has_neg = False before the loop, flip it to True if any item < 0,
# and print the result after the loop.

#my code

# num=[2,-9,8,-10,15,-20]
# has_neg=False

# for i in range(len(num)):
#     if num[i]<0:
#         has_neg=True
# print(num[i])

# gemini code                               Doubt:Explain the code

# nums = [3, 7, -2, 9, 1]
# has_neg = False

# for n in nums:
#     if n < 0:
#         has_neg = True

# if has_neg:
#     print("Contains at least one negative number")
# else:
#     print("No negative numbers")


# 30Q.Reverse Number String Check: Given num_str = "1221", 
# reverse it into rev using a loop and print whether it reads the same forwards and backwards.

#my code

# num_str="1221"
# rev=""

# for i in range(len(num_str)-1,-1,-1):
#     ch=num_str
#     rev=rev+ch
# print(rev)

# if num_str==rev:
#     print("Reads the same forwards and backwards")
# else:
#     print("it does not reads the same forward and backwards")

# gemini code
# num_str = "1221"
# rev = ""

# for i in range(len(num_str) - 1, -1, -1):
#     rev = rev + num_str[i]

# if num_str == rev:
#     print("Reads the same forwards and backwards")
# else:
#     print("Does not read the same forwards and backwards")
