# 1. Student Record Manager
# A school wants to store student names in a file.
# Task
# Take the student's name from the user.
# Save it to students.txt.
# Display all student names.
# Exception Handling
# If the file does not exist while reading, display "Student record not found."
# If the user enters an empty name, raise an exception.

try:
    name = input("Enter the name: ")

    if name == "":
        raise ValueError("Name cannot be empty.")

    file = open("student.txt", "a")
    file.write(name + "\n")
    file.close()

    file = open("student.txt", "r")
    print("Student records:")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("Student record not found.")

except ValueError as e:
    print(e)


# 2. Expense Tracker
# You want to save your daily expenses.
# Task
# Enter the amount spent.
# Append it to expenses.txt.
# Display the total expense.
# Exception Handling
# If the amount entered is not numeric.
# If the amount is negative.
# If the file does not exist while reading.

try:
    amount = input("Enter the amount: ")

    if not amount.isdigit():
        raise ValueError("Enter a numeric amount.")

    amount = int(amount)

    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    file = open("expenses.txt", "a")
    file.write(str(amount) + "\n")
    file.close()

    file = open("expenses.txt", "r")

    total = 0

    for i in file:
        total += int(i.strip())

    file.close()

    print("Total expense is:", total)

except FileNotFoundError:
    print("Expense file not found.")

except ValueError as e:
    print(e)


# 3. Login History
# Every successful login should be saved.
# Task
# Take username.
# Save it to login.txt.
# Display login history.
# Exception Handling
# Username cannot be empty.
# Handle the case when login.txt does not exist.

try:
    user = input("Enter the username: ")

    if user == "":
        raise ValueError("Username cannot be empty.")

    file = open("login.txt", "a")
    file.write(user + "\n")
    file.close()

    file = open("login.txt", "r")
    print("Successful login history:")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("login.txt file does not exist.")

except ValueError as e:
    print(e)


# 4. Marks Management System
# A teacher stores students' marks.
# Task
# Take marks as input.
# Save them into marks.txt.
# Display the highest mark.
# Exception Handling
# Marks should be between 0 and 100.
# Handle non-numeric input.
# Handle missing file.

try:
    marks = int(input("Enter the marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks should be between 0 and 100.")

    file = open("marks.txt", "a")
    file.write(str(marks) + "\n")
    file.close()

    file = open("marks.txt", "r")

    high = 0

    for i in file:
        i = int(i.strip())

        if i > high:
            high = i

    file.close()

    print("Highest mark is:", high)

except FileNotFoundError:
    print("marks.txt file is missing.")

except ValueError as e:
    print(e)


# 5. Contact Book
# Store names and phone numbers.
# Task
# Save contacts into contacts.txt.
# Read all contacts.
# Exception Handling
# Phone number must contain exactly 10 digits.
# Handle file not found.
# Handle empty name.

try:
    name = input("Enter the name: ")
    no = input("Enter the phone number: ")

    if name == "":
        raise ValueError("Name cannot be empty.")

    if not no.isdigit() or len(no) != 10:
        raise ValueError("Phone number must contain exactly 10 digits.")

    file = open("contacts.txt", "a")
    file.write(name + "," + no + "\n")
    file.close()

    file = open("contacts.txt", "r")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("File not found.")

except ValueError as e:
    print(e)


# 6. Library Book Search
# A file contains book names.
# Task
# Ask the user for a book name.
# Check whether the book exists in the file.
# Exception Handling
# Handle missing file.
# Handle empty search input.

try:
    book = input("Enter the book name: ")

    if book == "":
        raise ValueError("Book name cannot be empty.")

    file = open("book.txt", "r")

    found = False

    for i in file:
        if i.strip() == book:
            found = True
            break

    file.close()

    if found:
        print("The book exists in the file.")
    else:
        print("The book does not exist in the file.")

except FileNotFoundError:
    print("book.txt file not found.")

except ValueError as e:
    print(e)


# 7. Employee Salary Record
# Store employee names and salaries.
# Task
# Save the details in salary.txt.
# Display all employees earning more than ₹50,000.
# Exception Handling
# Salary cannot be negative.
# Salary must be numeric.
# Handle missing file.

try:
    name = input("Enter the employee name: ")
    salary = input("Enter the employee salary: ")

    if not salary.isdigit():
        raise ValueError("Salary must be numeric.")

    salary = int(salary)

    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    file = open("salary.txt", "a")
    file.write(name + "," + str(salary) + "\n")
    file.close()

    file = open("salary.txt", "r")

    print("Employees earning more than 50000:")

    for i in file:
        data = i.strip().split(",")

        if int(data[1]) > 50000:
            print(data[0], data[1])

    file.close()

except FileNotFoundError:
    print("salary.txt file is missing.")

except ValueError as e:
    print(e)


# 8. Hospital Patient Record
# Store patient details.
# Task
# Save patient name and age into patients.txt.
# Display all patient records.
# Exception Handling
# Age cannot be negative.
# Age must be numeric.
# Handle missing file.

try:
    name = input("Enter patient name: ")
    age = input("Enter patient age: ")

    if not age.isdigit():
        raise ValueError("Age must be numeric.")

    age = int(age)

    if age < 0:
        raise ValueError("Age cannot be negative.")

    file = open("patients.txt", "a")
    file.write(name + "," + str(age) + "\n")
    file.close()

    file = open("patients.txt", "r")
    print("Patient details:")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("Patient details file is missing.")

except ValueError as e:
    print(e)


# 9. Shopping Bill Generator
# Store purchased item names and prices.
# Task
# Save the data into bill.txt.
# Calculate and display the total bill.
# Exception Handling
# Price cannot be negative.
# Price must be numeric.
# Handle missing file.

try:
    name = input("Enter product name: ")
    prices = input("Enter the price of product: ")

    if not prices.isdigit():
        raise ValueError("Price must be numeric.")

    prices = int(prices)

    if prices < 0:
        raise ValueError("Price cannot be negative.")

    file = open("bill.txt", "a")
    file.write(name + "," + str(prices) + "\n")
    file.close()

    file = open("bill.txt", "r")

    total = 0

    for i in file:
        data = i.strip().split(",")
        total += int(data[1])

    file.close()

    print("Total bill price:", total)

except FileNotFoundError:
    print("bill.txt file is not found.")

except ValueError as e:
    print(e)


# 10. Quiz Result System
# Store students' quiz scores.
# Task
# Save the score into result.txt.
# Calculate and display the average score.
# Exception Handling
# Marks should be between 0 and 100.
# Handle invalid input.
# Handle missing file.

try:
    score = int(input("Enter the score: "))

    if score < 0 or score > 100:
        raise ValueError("Marks should be between 0 and 100.")

    file = open("result.txt", "a")
    file.write(str(score) + "\n")
    file.close()

    file = open("result.txt", "r")

    total = 0
    count = 0

    for i in file:
        total += int(i.strip())
        count += 1

    file.close()

    average = total / count

    print("Score saved successfully.")
    print("Average score:", average)

except FileNotFoundError:
    print("File not found.")

except ValueError as e:
    print(e)
