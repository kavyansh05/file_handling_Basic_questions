# # 1. Student Record Manager
# A school wants to store student names in a file.
# Task
# Take the student's name from the user.
# Save it to students.txt .
# Display all student names.
# Exception Handling
# If the file does not exist while reading, display "Student record not found."
# If the user enters an empty name, raise an exception.
# Ans =
# try:
#     name=input("Enter the name")
#     if name=="":
#         raise ValueError("name cannot be empty .")
#     file=open("student.txt","a")
#     file.write(name + "\n")
#     file.close

#     file=open("student.txt","r")
#     print("student record:")
#     print(file.read())
#     file.close()
# except FileNotFoundError:
#     print("student record not found")
# except ValueError:
#     print("name cannot be empty")

# 2. Expense Tracker
# You want to save your daily expenses.
# Task
# Enter the amount spent.
# Append it to expenses.txt .
# Display the total expense.
# Exception Handling
# If the amount entered is not numeric.
# If the amount is negative.
# If the file does not exist while reading.
# Ans=
# try:
#     amount=input("enter the amount")

#     if not amount.isdigit():
#         print("enter numeric no")
#     file=open("expenses.txt","a")
#     file.write(amount + "\n")
#     file.close()

#     file=open("expenses.txt","r")
#     print("mothely expense is")
#     print(file.read())
#     file.close
# except FileNotFoundError  :
#     print("mothely expense not found ")
# except ValueError:
#     print("monthely expense is not in negative")

# 3. Login History
# Every successful login should be saved.
# Task
# Take username.
# Save it to login.txt .
# Display login history.
# Exception Handling
# Username cannot be empty.
# Handle the case when login.txt does not exist.
# # Ans=
# try:
#     user=input("enter the  username")

#     if user=="":
#         raise ValueError("username cannot be empty")
#     file=open("login.txt","a")
#     file.write(user+"\n")
#     file.close()

#     file=open("login.txt","r")
#     print("sucessful login is ")
#     print(file.read())
#     file.close()  

# except   FileNotFoundError:
#     print("login.txt file is not exist")
# except ValueError as e:
#     print(e)

# 4. Marks Management System
# A teacher stores students' marks.
# Task
# Take marks as input.
# Save them into marks.txt .
# Display the highest mark.
# Exception Handling
# Marks should be between 0 and 100.
# Handle non-numeric input.
# Handle missing file.
# try:
#     marks=int(input("enter the marks"))

#     if marks <0 and marks>100:
#         raise ValueError("marks should between 0 and 100")
    

#     file=open("marks.txt","a")
#     file.write(str(marks)+"\n")
#     file.close()

#     file=open("marks.txt","r")
#     high=0
#     for i in file:
#         i=int(i.strip())
#         if i>high:
#             high=i
#     file.close()
#     print("highest mark is",high)
# except FileNotFoundError:
#     print("marks.txt file is mising")

# except ValueError as e:
#     print(e)

# 5. Contact Book
# Store names and phone numbers.
# Task
# Save contacts into contacts.txt .
# Read all contacts.
# Exception Handling
# Phone number must contain exactly 10 digits.
# Handle file not found.
# Handle empty name.
# Ans=
# try:
#     name=input(" enter the name")
#     no=input("enter the phone no")

#     if name=="":
#         raise ValueError("name can not be empty")
#     if no.isdigit() and len(no)==10:
#         print(no,"valide no")
#     else:
#         print("phone no must contain 10 digits")
#     file=open("context.txt","a")
#     file.write(name+","+no+"\n")
#     file.close()

#     file=open("context.txt","r")
#     print(file.read())
#     file.close()
# except FileNotFoundError:
#     print("file not found")
# except ValueError as e:
#     print(e)

# 6. Library Book Search
# A file contains book names.
# Task
# Ask the user for a book name.
# Check whether the book exists in the file.
# Exception Handling
# Handle missing file.
# Handle empty search input.
# Ans=
# try:
#     book=input("enter the book name")
#     if book=="":
#         raise ValueError("book name not be empty")
    
#     file=open("book.txt","r")
#     found=False
#     for i in file:
#         if i.strip()==book:
#             found=True
#             break

#     file.close()
#     if found==True:
#         print("the book exists in the file")
#     else:
#         print("the file not exists in the file")
# except FileNotFoundError:
#     print("book.txt file not found")
# except ValueError as e:
#     print(e)

# 7. Employee Salary Record
# Store employee names and salaries.
# Task
# Save the details in salary.txt .
# Display all employees earning more than ₹50,000.
# Exception Handling
# Salary cannot be negative.
# Salary must be numeric.
# Handle missing file.
# Ans=
# try:
#     name=input("enter the employee name")
#     salary=input("enter the employee salary")

#     if not salary.isdigit():
#         raise ValueError("salary must be in numerice")
#     salary=int(salary)
#     if salary<0:
#         raise ValueError("salary cannot be negative")
    
#     file=open("salary.txt","a")
#     file.write(name + "," +str(salary)+"\n")
#     file.close()

#     file=open("salary.txt","r")
#     if salary>=50000:
#         print(name,salary)
#     file.close()
# except FileNotFoundError:
#     print("salary.txt file is missing")
# except ValueError as e:
#     print(e)

# 8. Hospital Patient Record
# Store patient details.
# Task
# Save patient name and age into patients.txt .
# Display all patient records.
# Exception Handling
# Age cannot be negative.
# Age must be numeric.
# Handle missing file.
# try:
#     name=input("enter patients name")
#     age=input("enter patients age ")

#     if not age.isdigit():
#         raise ValueError("age is not numerical")
#     age=int(age)
#     if age<0:
#         raise ValueError("age never negative")
#     file=open("patients.txt","a")
#     file.write(name+","+str(age)+"\n")
#     file.close()

#     file=open("patients.txt","r")
#     print("patient details")
#     print(file.read())
#     file.close()

# except FileNotFoundError:
#     print("patient details file is missing")
# except ValueError as e:
#     print(e)

# 9. Shopping Bill Generator
# Store purchased item names and prices.
# Task
# Save the data into bill.txt .
# Calculate and display the total bill.
# Exception Handling
# Price cannot be negative.
# Price must be numeric.
# Handle missing file.
# try:
#     name=input("enter product name")
#     prices=int(input("enter the price of product"))
#     if prices<0:
#         raise ValueError("price cannot be nagative")

#     if not prices.isdigit():
#         raise ValueError("price must be numerical")
    
#     file=open("bill.txt","a")
#     file.write(name+","+str(prices)+"\n")
#     file.close()

#     file=open("bill.txt","r")
#     print("shopping bill")
#     price=sum(prices)
#     print("total bill price",price)
#     print(file.read())
#     file.close()
# except FileNotFoundError:
#     print("bill.txt file is not found")
# except ValueError as e:
#     print(e)

# 
# 10. Quiz Result System
# Store students' quiz scores.
# Task
# Save the score into result.txt .
# Calculate and display the average score.
# Exception Handling
# Marks should be between 0 and 100.
# Handle invalid input.
# Handle missing file.
# Ans=
# try:
#     score=int(input("enter the score"))

#     if score<0 or score>100:
#         raise ValueError("marks should be between 0 to 100")
#     file=open("result.txt","a")
#     file.write(str(score)+"\n")
#     file.close()

#     file=open("result.txt","r")
#     total=0
#     count=0
#     for i in file:
#         total+=int(i)
#         count+=1
#     file.close()

#     avg=total/count
#     print("score saved succesfuly")
#     print("avrege score:",avg)
# except FileNotFoundError:
#     print("file not found")
# except ValueError as e:
#     print(e)