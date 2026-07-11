# marks=int(input("Enter the marks:"))
# if marks>=35:
#     print("You have passed the exam")
# else:
#     print("You have failed the exam")

#Age

# age=int(input("Enter your age:"))
# if age>=18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

#salary

# salary=int(input("Enter your salary:"))
# if salary>=50000:
#     print("High Salary")
# else:
#     print("Low salary")

# marks = int(input("Enter marks: "))

# if marks >= 90:
#     print("Grade A")

# elif marks >= 80:
#     print("Grade B")

# elif marks >= 70:
#     print("Grade C")

# else:
#     print("Fail")


# age=int(input("Enter your age: "))
# if age >= 18:
#     license=input("Do you have a driving license?(yes/no): ")
#     if license == "yes":
#         print("You are eligible to drive.")
#     else:
#         print("You are not eligible to drive.")
# else:
#     print("You are not old enough to drive.")


#Homework
# Num=int(input("enter the number:"))
# if Num%2==0:
#     print("The number is even")
# else:
#     print("The number is odd")

# Num1=int(input("Enter the your number:"))
# if Num1>0:
#     print("The number is positive")
# else:
#     print("The number is negative")

# num1=int(input("Enter the first number:"))
# num2=int(input("Enter the second number:"))
# num3=int(input("Enter the third number:"))
# if num1>num2 and num1>num3:
#     print("The greatest number is:",num1)
# elif num2>num1 and num2>num3:
#     print("The greatest number is:",num2)
# else:
#     print("The greatest number is:",num3)
percentage = int(input("Enter the percentage: "))

if percentage >= 60:
    admission = input("Entrance exam passed? (yes/no): ")

    if admission == "yes":
        print("Admission Granted")

    elif admission == "no":
        print("Entrance Exam Required")

    else:
        print("Please enter only 'yes' or 'no'.")

else:
    print("Not Eligible for admission")