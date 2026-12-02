# python luck lab
# Jahkeem pianhki
# 9/21/2026
#part 1
import random

number = random.randint(1, 100)
print('your random number is:', number)


# part 2: lucky or unlucky?
if number % 7 == 0:
    print("lucky")
    if number > 50:
        print('big luck!')
elif number == 69:
    print('nice')
else:
    print("unlucky")


# part 3: guess the category
if number < 33:
    print('small number')
elif number <= 66:
    print('medium number')
else:
    print('large number')


# part 4: magic number game
magic_number = random.randint(1, 10)
print('first number:', number)
print('magic number:', magic_number)

if number % 2 == 0 and magic_number % 2 == 0:
    print('double even power!')
elif number % 2 != 0 and magic_number % 2 != 0:
    print('odd twins!')
elif (number % 2 == 0 and magic_number % 2 != 0) or (number % 2 != 0 and magic_number % 2 == 0):
    print('mismatched pair!')


# part 5: mood generator (mandatory)
mood = random.randint(1, 5)

if number > 90:
    if number == 99:
        print('buy a lottery ticket!')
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
