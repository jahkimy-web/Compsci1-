# part 1: getting started with random numbers
import random

# generate a random number between 1 and 100
number = random.randint(1, 100)
print('your random number is:', number)


# part 2: lucky or unlucky?
# using nested conditionals (an if inside an if)
if number % 7 == 0:
    print("lucky")
    if number > 50:
        print('big luck!')
else:
    print("unlucky")


# part 3: guess the category
# using an if / elif / else chain
if number < 33:
    print('small number')
elif number <= 66:  # this checks if it is between 33 and 66
    print('medium number')
else:
    print('large number')


# part 4: magic number game
# generate a second number between 1 and 10
magic_number = random.randint(1, 10)
print('first number:', number)
print('magic number:', magic_number)

# check combinations using 'and' / 'or'
if number % 2 == 0 and magic_number % 2 == 0:
    print('double even power!')
elif number % 2 != 0 and magic_number % 2 != 0:
    print('odd twins!')
elif (number % 2 == 0 and magic_number % 2 != 0) or (number % 2 != 0 and magic_number % 2 == 0):
    print('mismatched pair!')


# part 5: mood generator (mandatory)
# generate a mood number between 1 and 5
mood = random.randint(1, 5)

# extra rule: check the high number override first!
if number > 90:
    print('super lucky mood!')
else:
    if mood == 1:
        print('you feel happy')
    elif mood == 2:
        print('you feel sad')
    elif mood == 3:
        print('you feel excited')
    elif mood == 4:
        print('you feel nervous')
    elif mood == 5:
        print('you feel relaxed')
