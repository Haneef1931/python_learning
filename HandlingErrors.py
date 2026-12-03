# Write a function that prompt the user to input their birth year,the function calculate their age and print out a message ' you are age years old '
# Solution
def age_calculator():
    birth_year = int(input('What is your birth year? '))
    current_year = int(input('What is the current year? '))
    age = current_year - birth_year
    print(f"You are {age} years old")


age_calculator()