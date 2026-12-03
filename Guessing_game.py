# Create a guessing game that ask the user to input a number and check if the number matches the computer number then it should print correct is he/her go it right else try again.

# Solution.
# Use the random package.
import random

# Generate a random number/integer save it to a variable called secret_number.
secret_number = random.randint(0, 101)
#print(secret_number)

trial_count = 3 
while 0 < 1:
    try:
        if trial_count > 0:
            # Ask the user to input their guess .
            user_guess = int(input('Pick a number from 0, 100: '))

            # Check if the user guess is eqaul to the secret number, if yes print correct
            if user_guess == secret_number:
                print('correct')
                break
            else:
                trial_count-= 1
                print('Try again')
            # else print try again
        else:
            print('No more attemps. GAME OVER!')
            break
    except:
        print('please enter a valid integer')