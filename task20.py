 ##   Create a function that:
	##	Takes a list of salaries
	##	Uses a loop to calculate total salary
	##	Returns the total
def income():
    salary=[30000,40000,50000]
    total_salary=0
    for i in salary:
        total_salary+=i
    return total_salary
print(income())
        

