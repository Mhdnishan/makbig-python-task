##Write a Python program that:
	##	Uses variables to store student name and number of subjects
	##	Uses a function to calculate total and average marks
	##	Uses a loop to read marks for each subject
	##	Uses if–else to decide the grade
##Grade Rules
	##	Average ≥ 75 → Distinction
	##	Average ≥ 50 → Pass
	##	Else → Fail


def calculate_result():
   
    name = input("Enter student name: ")
    n = int(input("Enter number of subjects: "))

    total = 0
    for i in range(1, n + 1):
        mark = int(input(f"Enter marks for subject {i}: "))
        total += mark
    average = total / n
    if average >= 75:
        grade = "Distinction"
    elif average >= 50:
        grade = "Pass"
    else:
        grade = "Fail"

    
    print("\nStudent Name:", name)
    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Grade:", grade)



calculate_result()