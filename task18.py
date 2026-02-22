##   Create a function that asks the user for their birth year and returns their age. (No arguments, but has a return)

def DOB():
    year=int(input("enter your birth year"))
    current_year=2026
    age=current_year-year
    return age
print(DOB())