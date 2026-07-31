# import random

# light = random.choice(["Red", "Yellow", "Green"])

# print("Traffic Light:", light)

# if light == "Red":
#     print("Stop")
# elif light == "Yellow":
#     print("Get Ready")
# else:
#     print("Go")


# print("=DRINK MENU ")
# print("1. Hot Drink")
# print("2. Cold Drink")
# print("3. Soft Drink")
# print("4. Alcohol")
# print("5. None of These")

# drink = input("Enter your choice: ").strip().lower()

# if drink == "hot drink":
#     print("You selected Hot Drink.")
#     print("Available: Tea")

# elif drink == "cold drink":
#     print("You selected Cold Drink.")
#     print("Available: Cold Coffee")

# elif drink == "soft drink":
#     print("You selected Soft Drink.")
#     print("Available: Coca-Cola")

# elif drink == "alcohol":
#     print("You selected Alcohol.")
#     print("Available: Beer")

# elif drink == "none of these":
#     print("No drink selected.")

# else:
#     print("Invalid Choice!")
    
    
    
# username = input("Enter Username: ")
# password = input("Enter Password: ")

# if username == "vansh" and password == "12345":
#     print("✅ Login Successful!")
#     print("📱 Phone Unlocked")
# else:
#     print("❌ Incorrect Username or Password")
#     print("🔒 Phone Locked")

# username = input("Enter Username: ")

# if username == "vansh":
#     password = input("Enter Password: ")

#     if password == "12345":
#         print("✅ Login Successful!")
#         print("📱 Phone Unlocked")
#     else:
#         print("❌ Incorrect Password")
#         print("🔒 Phone Locked")

# else:
#     print("❌ Incorrect Username")
#     print("🔒 Phone Locked")
  
  
  
   
# course = input("Enter Course: ").strip().lower()

# if course == "data science" or course == "ai ml" or course == "data analytics":
#     time = input("Enter Batch Time (Morning/Evening): ").strip().lower()

#     if time == "morning":
#         print(" Your course is:", course.title())
#         print(" Your batch time is: Morning (10 AM - 1 PM)")

#     elif time == "evening":
#         print(" Your course is:", course.title())
#         print(" Your batch time is: Evening (3 PM - 5 PM)")

#     else:
#         print(" Batch time not available.")

# else:
#     print(" Course not available.")




# course = input("Select course")
# if course== "data science" or course == "ai ml "or course == "data analytics ":
#     batch = input("Select batch").lower()
#     if batch== "morning" :
#         print("Evening time is 3-5   \n   Morning time is 10-1")
#     elif batch =="evening":
#         print("true")
#     else:
#         print("Timing not available")
# else:
#     print("Course is not available")
  
  
  
  
# course = input("Enter Course (Data Science / AI ML / Data Analytics): ").strip().lower()

# if course == "ai ml":
#     print("\nCourse Available!")
#     print("Specializations:")
#     print("1. AI")
#     print("2. ML")
#     print("3. Robotics")

#     time = input("\nEnter Batch Time (Morning/Evening): ").strip().lower()

#     if time == "morning":
#         print("\nYour course is AI ML")
#         print("Specialization: AI, ML, Robotics")
#         print("Batch Time: Morning (10 AM - 1 PM)")

#     elif time == "evening":
#         print("\nYour course is AI ML")
#         print("Specialization: AI, ML, Robotics")
#         print("Batch Time: Evening (3 PM - 5 PM)")

#     else:
#         print("Batch not available.")

# elif course == "data science":
#     print("\nCourse Available!")
#     print("Topics:")
#     print("1. Python")
#     print("2. Graph")
#     print("3. Pandas")

#     time = input("\nEnter Batch Time (Morning/Evening): ").strip().lower()

#     if time == "morning":
#         print("\nYour course is Data Science")
#         print("Topics: Python, Graph, Pandas")
#         print("Batch Time: Morning (10 AM - 1 PM)")

#     elif time == "evening":
#         print("\nYour course is Data Science")
#         print("Topics: Python, Graph, Pandas")
#         print("Batch Time: Evening (3 PM - 5 PM)")

#     else:
#         print("Batch not available.")

# elif course == "data analytics":
#     print("\nCourse Available!")
#     print("Topics:")
#     print("1. Bar Chart")
#     print("2. Data Cleaning")

#     time = input("\nEnter Batch Time (Morning/Evening): ").strip().lower()

#     if time == "morning":
#         print("\nYour course is Data Analytics")
#         print("Topics: Bar Chart, Data Cleaning")
#         print("Batch Time: Morning (10 AM - 1 PM)")

#     elif time == "evening":
#         print("\nYour course is Data Analytics")
#         print("Topics: Bar Chart, Data Cleaning")
#         print("Batch Time: Evening (3 PM - 5 PM)")

#     else:
#         print("Batch not available.")

# else:
#     print("Course not available.")  



# movie = input("Enter Movie Name: ")

# language = input("Choose Language (English/Hindi/Tamil): ").strip().lower()

# if language in ["english", "hindi", "tamil"]:

#     date = input("Enter Date (DD/MM/YYYY): ")
#     time = input("Choose Time (10 AM / 2 PM / 6 PM): ").strip().lower()

#     if time in ["10 am", "2 pm", "6 pm"]:
#         print(f"\n🎬 Movie Ticket Confirmed\nMovie : {movie}\nLanguage : {language.title()}\nDate : {date}\nTime : {time.upper()}")
#     else:
#         print("❌ Show time not available.")

# else:
#     print("❌ Language not available.")
    
    




# we_take = random.choice([1,2,3])
# yours = int(input("enter ur num 1 to 3"))

# if yours == we_take:print("u win")
# else : print("looser")



# ce = 0
# co = 0
# s = 0

# n = int(input("Enter how many numbers: "))

# for i in range(n):
#     num = int(input("Enter a number: "))
#     s = s + num

#     if num % 2 == 0:
#         ce = ce + 1
#     else:
#         co = co + 1

# print("Sum =", s)
# print("Count of Even Numbers =", ce)
# print("Count of Odd Numbers =", co)



# ce = 0
# co = 0
# se = 0
# so = 0
# s = 0

# n = int(input("Enter how many numbers: "))

# for i in range(n):
#     num = int(input("Enter a number: "))
#     s = s + num

#     if num % 2 == 0:
#         ce = ce + 1
#         se = se + num
#     else:
#         co = co + 1
#         so = so + num

# print("Total Sum =", s)
# print("Count of Even Numbers =", ce)
# print("Count of Odd Numbers =", co)
# print("Sum of Even Numbers =", se)
# print("Sum of Odd Numbers =", so)



# a = input("Enter a word: ")

# rev = ""

# for ch in a:
#     rev = ch + rev

# print("Reverse =", rev)

# if a == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")




# a = input("Enter a word: ")

# e = ""

# for i in a:
#     e = i + e

# if a == e:
#     print("Palindrome")
# else:
#     print("Not Palindrome")



# a = input("Enter a string: ").lower()

# vowel = 0
# consonant = 0
# space = 0
# word = 1

# for i in a:
#     if i in "aeiou":
#         vowel = vowel + 1
#     elif i == " ":
#         space = space + 1
#         word = word + 1
#     elif i:
#         consonant = consonant + 1

# print("Vowels:", vowel)
# print("Consonants:", consonant)
# print("Spaces:", space)
# print("Words:", word)

# print("\nCharacter Index:")

# for i in range(len(a)):
#     print("Index", i, ":", a[i])


# a = input("Enter first string: ")
# b = input("Enter second string: ")

# if len(a) != len(b):
#     print("Not Anagram")
# else:
#     c = 0

#     for i in a:
#         if a.count(i) == b.count(i):
#             c = c + 1

#     if c == len(a):
#         print("Anagram")
#     else:
#         print("Not Anagram")
    
    
# n = 10

# sum = n * (n + 1) // 2

# print( sum)  
      
      
      
# n = 10
# sum = 0

# for i in range(1, n + 1):
#     sum = sum + i

# print("Sum =", sum)  


# a = input("Enter a sentence: ")
# e = ""

# for i in a + " ":
#     if i != " ":
#         e = e + i
#     else:
#         for i in range(len(e) - 1, -1, -1):
#             print(e[i], end="")
#         print(" ", end="")
#         e = ""




# a = input("Enter first string: ")
# b = input("Enter second string: ")

# if len(a) != len(b):
#     print("Not Anagram")
# else:
#     c = 0

#     for i in a:
#         print("\nCurrent Character:", i)
#         print("Count in first string :", a.count(i))
#         print("Count in second string:", b.count(i))

#         if a.count(i) == b.count(i):
#             c = c + 1
#             print("Counts are same")
#         else:
#             print("Counts are different")

#         print("Current value of c =", c)

#     print("\nFinal value of c =", c)
#     print("Length of string =", len(a))

#     if c == len(a):
#         print("Anagram")
#     else:
#         print("Not Anagram")





# c=0
# while c<5:
#     if c == 2:
#         print("jj")
#     if c == 3:
#         pass
#         print("moo")
    
#     if c == 4:
#         break
#     c+=1
#     print(c)
    
# print("hh")
    
    
# i = 1

# while i <= 10:
#     print(i)
#     i = i + 2
    
# i = 1

# while i < 10:
#     i = i + 1

#     if i % 2 == 0:
#         continue

#     print(i)





# num = int(input("Enter a number: "))

# i = 1

# while i <= 10:
#     print(num, "x", i, "=", i*num)
#     i += 1



# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# t = a
# r = 0

# while t > 0:
#     d = t % 10
    
#     r = r * 10 + d
    
#     t = t // 10
   
# if r == b:
#     print("Yes.")
# else:
#     print("No")


# pin = 12345
# balance = 10

# p = int(input("Enter PIN: "))

# if p == pin:

#     while(True):

#         print("\n===== ATM MENU =====")
#         print("1. Balance Check")
#         print("2. Withdraw")
#         print("3. Deposit")
#         print("4. Exit")

#         ch = int(input("Enter Your Choice: "))

#         if ch == 1:
#             print("Current Balance =", balance)

#         elif ch == 2:
#             amt = int(input("Enter Withdraw Amount: "))

#             if amt <= balance:
#                 balance = balance - amt
#                 print("Withdraw Successful")
#                 print("New Balance =", balance)
#             else:
#                 print("Insufficient Balance")

#         elif ch == 3:
#             amt = int(input("Enter Deposit Amount: "))
#             balance = balance + amt
#             print("Deposit Successful")
#             print("New Balance =", balance)

#         elif ch == 4:
#             print("Thank You for Using ATM")
#             break

#         else:
#             print("Invalid Choice")

# else:
#     print("Wrong PIN")


# import random

# user = input("enter")
# c = random.choice('apl', 'bana','or')

# if  user == c:
#     print ('win')
# else:print("loser")




# n = int(input("Enter number of lines: "))

# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")
#     print()
    

# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for k in range(i):
#         print("*", end="")
#     print()


# password = input("Enter Password: ")

# capital = 0
# small = 0
# digit = 0
# special = 0

# if len(password) >= 8:

#     for ch in password:
#         if 'A' <= ch <= 'Z':
#             capital = 1
#         elif 'a' <= ch <= 'z':
#             small = 1
#         elif '0' <= ch <= '9':
#             digit = 1
#         else:
#             special = 1

#     if capital and small and digit and special:
#         if password == "Vansh123@qq":
#             print("Login Done")
#         else:
#             print("Incorrect Password")
#     else:
#         print("Weak Password")

# else:
#     print("Password must be at least 8 characters")
    




# def fahre(f):
#     c = (f - 32) * 5 / 9
#     return c


# f= float(input("Enter temperature in Fahrenheit: "))


# celsius = fahre(f)


# print("Temperature in Celsius =", celsius) 



# def table(n):
#     for i in range(1, 11):
#         print(n, "x", i, "=", n * i)

# num = int(input("Enter a number: "))
# table(num)


# import os

# filename = "student.txt"

# def create_file():
#     with open(filename, "w") as f:
#         data = input("Enter data: ")
#         f.write(data)
#     print("File created successfully.")

# def read_file():
#     try:
#         with open(filename, "r") as f:
#             print("\n----- File Data -----")
#             print(f.read())
#             print("---------------------")
#     except FileNotFoundError:
#         print("File does not exist.")

# def update_file():
#     try:
#         with open(filename, "a") as f:
#             data = input("Enter new data: ")
#             f.write("\n" + data)
#         print("Data updated successfully.")
#     except FileNotFoundError:
#         print("File does not exist.")


# def clear_file():
#     try:
#         open(filename, "w").close()
#         print("File data cleared.")
#     except FileNotFoundError:
#         print("File does not exist.")

# def delete_file():
#     if os.path.exists(filename):
#         os.remove(filename)
#         print("File deleted successfully.")
#     else:
#         print("File does not exist.")

# while True:
#     print("\n===== FILE MANAGEMENT =====")
#     print("1. Create File")
#     print("2. Read File")
#     print("3. Update File")
#     print("4. Clear File")
#     print("5. Delete File")
#     print("6. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         create_file()
#     elif choice == "2":
#         read_file()
#     elif choice == "3":
#         update_file()
#     elif choice == "4":
#         clear_file()
#     elif choice == "5":
#         delete_file()
#     elif choice == "6":
#         print("Thank You!")
#         break
#     else:
#         print("Invalid Choice!")



# import pandas as pd

# a = [8, 7, 9, 6]

# marks = pd.Series(a)

# print(marks)


# import pandas as pd

# a = {
#     "Ram": 80,
#     "Shyam": 75,
#     "Mohan": 90
# }

# marks = pd.Series(a , index=["x", "y", "z"])

# print(marks)



# import pandas as pd

# data = {
#     "Name": ["Ram", "Shyam", "Mohan"],
#     "Marks": [80, 75, 90],
#     "Age": [18, 19, 18]
# }

# df = pd.DataFrame(data)

# print(df)



# import pandas as pd

# data = {
#     "Employee_ID": ["E101","E102","E103","E104","E105",
#                     "E106","E107","E108","E109","E110"],

#     "Name": ["Rahul Sharma","Priya Verma","Amit Kumar","Neha Singh",
#              "Rohan Mehta","Sneha Gupta","Arjun Malhotra",
#              "Kavya Nair","Ankit Jain","Meera Kapoor"],

#     "Department": ["IT","HR","Finance","IT","Management",
#                    "Finance","IT","Management","HR","Finance"],

#     "Age": [25,30,35,28,40,32,27,45,29,38],

#     "Experience": [2,5,8,3,12,6,3,15,4,10],

#     "Salary": [35000,50000,75000,42000,120000,
#                65000,40000,150000,48000,90000],

#     "City": ["Delhi","Gurgaon","Noida","Gurgaon","Delhi",
#              "Noida","Gurgaon","Delhi","Gurgaon","Noida"]
# }

# df = pd.DataFrame(data)

# df.to_csv("employee_dataset.csv", index=False)

# print("=" * 80)
# print("EMPLOYEE DATASET CREATED SUCCESSFULLY")
# print("=" * 80)

# print("\n1. COMPLETE DATAFRAME\n")
# print(df)

# print("\n" + "=" * 80)
# print("2. FIRST 5 ROWS (HEAD)")
# print("=" * 80)
# print(df.head())

# print("\n" + "=" * 80)
# print("3. LAST 5 ROWS (TAIL)")
# print("=" * 80)
# print(df.tail())

# print("\n" + "=" * 80)
# print("4. DATAFRAME INFORMATION")
# print("=" * 80)
# df.info()

# print("\n" + "=" * 80)
# print("5. DATAFRAME USING TO_STRING()")
# print("=" * 80)
# print(df.to_string(index=False))

# print("\n" + "=" * 80)
# print("ALL PANDAS OPERATIONS COMPLETED SUCCESSFULLY")
# print("=" * 80)





# import numpy as np

# a = np.arange(1, 37)

# matrix = a.reshape(6, 6)

# print("6x6 Matrix:")
# print(matrix)

# print("\nShape:")
# print(matrix.shape)

# print("\nDimension:")
# print(matrix.ndim)

# print("\nTotal Elements:")
# print(matrix.size)

# print("\nData Type:")
# print(matrix.dtype)

# new_matrix = matrix.reshape(3, 12)

# print("\n3x12 Matrix:")
# print(new_matrix)




# import numpy as np

# a = np.arange(1, 101).reshape(10, 10)

# print(a)

# # print(a[0])


# # print(a[-1])

# # print(a[:, 0])

# # print(a[:, -1])

# # print(a[1:5, 2:7])

# # print(a[1::2, 1::2])

# # print(a[0::2, 0::2])

# print(a[::-1, ::-1])

# print(a[::-1, :])

# print(a[:, ::-1])



# import numpy as np

# a = np.arange(1, 26).reshape(5, 5)

# a = a.astype(str)      # convert numbers to strings

# a[1:4, 1:4] = ' '

# print(a)


# import numpy as np

# a = np.arange(1, 26).reshape(5, 5).astype(str)

# b = np.concatenate((a[:, :1], np.full((5, 3), ''), a[:, 4:]), axis=1)

# print(b)


# import numpy as np

# a = np.arange(1, 26).reshape(5, 5).astype(str)

# a = np.concatenate((a[:, :1], a[:, 4:]), axis=1)

# print(a)

# import numpy as np

# marks = np.array([45, 67, 89, 32, 90, 55, 76])

# result = np.select(
#     [marks < 40,
#      (marks >= 40) & (marks <= 59),
#      (marks >= 60) & (marks <= 79),
#      (marks >= 80) & (marks <= 89),
#      marks >= 90],
#     [0, 1, 2, 3, 4]
# )

# print(result)



# import numpy as np

# a = np.arange(1,26).reshape(5,5).astype(str)

# x = np.array([['6','','','','10'],
#               ['11','','','','15'],
#               ['16','','','','20']])

# result = np.concatenate((a[:1], x, a[4:]))

# print(result)           




# import numpy as np

# sales = np.array([12000, 45000, 67000, 15000, 54000, 89000])

# print(sales[sales > 50000])

# print(sales[(sales >= 20000) & (sales <= 60000)])

# print(sales[(sales < 20000) | (sales > 80000)])

# sales[sales > 60000] = 60000

# print(sales)



# import numpy as np

# marks = np.array([45, 67, 89, 32, 90, 55, 76])

# result = np.where(marks >= 40, 1, 0)
# result = np.where(marks >= 40, "Pass", "Fail")

# print(result)


# import numpy as np

# marks = np.array([45, 67, 89, 32, 90, 55, 76])

# result = np.where(marks >= 40, "Pass", "Fail")

# print("Result:", result)
# print("Min marks:", np.min(marks))
# print("Max marks:", np.max(marks))
# print("Index min", np.argmin(marks))
# print("Index max:", np.argmax(marks))




# import numpy as np

# a = np.array([[100, 200, 300],
#               [400, 500, 600],
#               [700, 800, 900]])

# increase = np.array([1.10, 1.20, 1.30])

# result = a * increase

# print(result)


# import numpy as np

# d = np.array([10, 20, 30, np.nan, 40, np.nan, 60])

# missing = np.isnan(d).sum()
# print("Missing values:", missing)

# mean_value = np.nanmean(d)
# print("Mean:", mean_value)

# d[np.isnan(d)] = mean_value

# print("Updated array:", d)
     
     
     
# import numpy as np

# a = np.array([[[1,2,3],[4,5,6]],
#               [[7,8,9],[10,11,12]]])

# print(a.reshape(-1,3)[1:])  

# b = np.concatenate((a[0,1:], a[1]))

# print(b)





import numpy as np

marks = np.array([
    [78, 85, 90, 66],
    [45, 56, 72, 80],
    [90, 92, 88, 95],
    [33, 40, 45, 50],
    [67, 73, 70, 65]
])

total = np.sum(marks, axis=1)

average = np.mean(marks, axis=1)

subject_avg = np.mean(marks, axis=0)

highest_total_student = np.argmax(total)

highest_total_marks = np.max(total)

highest_avg_subject = np.argmax(subject_avg)

highest_subject_average = np.max(subject_avg)

students_above_75 = np.where(average > 75)[0]

below_40 = np.where(np.any(marks < 40, axis=1))[0] + 1

above_90 = np.where(np.any(marks > 90, axis=1))[0] + 1

print("Total ")
print(total)

print("\nAverage")
print(average)

print("\n average:")
print(subject_avg)

print("\n highest total marks:")
print(" number:", highest_total_student + 1)
print("Total marks:", highest_total_marks)

print("\nSubject with highest average:")
print("Subject number:", highest_avg_subject + 1)
print("Average marks:", highest_subject_average)

print("\nStudents whose average is greater than 75:")
print(students_above_75 + 1)


print("Students scoring below 40 in at least one subject:")
print(below_40)

print("\nStudents scoring above 90 in at least one subject:")
print(above_90)



highest = np.max(marks, axis=1)
lowest = np.min(marks, axis=1)

print("Highest marks of each student:")
print(highest)

print("\nLowest marks of each student:")
print(lowest)