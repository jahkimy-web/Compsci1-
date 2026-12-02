import random
import time
rich = False
right = None
balance = 1000
running = True
bet = 0
rounds = 0
wins = 0
loses = 0

print('''welcome to eggworker0th's casino
starting balance is 1,000
fair warning, this game requires high rng to beat''')
while running == True:
    bet = 0
    while True:
        try:
            bet = float(input("how much do you bet? "))
            if bet <= 0:
                print("please enter a valid number")
            elif bet > balance:
                print("you cant bet more than you have dummy")
            else:
                break
        except ValueError:
            print("please enter a valid number")
    while True:
        try:
            gam = int(input('choose a number 1 to 50: ').strip())
            if 1 <= gam <= 50:
                break
            print("wrong number.")
        except ValueError:
            print("please enter a valid integer.")
    gam_n = input("red or black ").strip().lower()
    while gam_n != "red" and gam_n != "black":
        print("that's wrong, try again")
        gam_n = input("red or black ").strip().lower()
    ran1 = random.randint(1,2)
    if ran1 == 1:
        right = "red"
    if ran1 == 2:
        right = "black"

    #"loading." "loading.." "loading..."
    print("\nloading", end="", flush=True)
    for _ in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    time.sleep(0.5)
    print("\n")

    upper = random.randint(24,51)
    lower = random.randint(1,26)
    if gam_n == right and gam in range(lower,upper):
        print(f'you won {bet*2} dollars!')
        balance += bet*2
        wins += 1
        rounds += 1
        print(f'your balance is now {balance}')
    else:
        print('you lost, try gambling again later')
        balance -= bet
        loses += 1
        rounds += 1
        print(f'your balance is now {balance}')
    if balance <= 0:
        print('you fell into debt, game over')
        print(f'''you lost {loses} times \n you won {wins} times \n and you played {rounds} rounds''')
        break
    if balance >= 10000:
        rich = True
        print('''YOU GOT R11CH!!!!!!
       ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⡀⢠⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⣔⣶⣹⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣀⠀⣾⣷⣿⣏⠽⣫⣦⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣜⡼⢫⢧⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⢯⣷⢾⡿⣽⡹⢿⣶⣾⣷⣷⣖⡢⢄⣀⣀⣀⣀⣀⣀⣌⣾⣭⣿⡏⡾⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡼⣾⣯⡷⣹⢻⣿⣿⣾⣱⣦⢏⡼⣛⡳⣬⣛⠿⣷⣢⢾⣿⣿⣿⣿⣿⣅⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡀⠹⢿⣿⢳⠿⣻⣿⣯⣛⢷⣺⡕⣣⠳⣥⣻⣣⣾⣷⣿⣏⡷⠟⣚⣙⣓⠯⢽⣷⡄⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣝⣟⣶⣌⠙⠻⢿⣿⣿⡿⣾⢽⣷⡱⣿⣿⡽⢶⣛⡿⣿⣿⣿⣿⣭⣽⣾⠿⠛⣻⠇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⠃⠀⠙⢻⣷⡄⠘⣯⠟⡶⢯⣿⣾⣿⡯⢶⣟⣛⣾⡯⠽⠿⠛⠋⠉⣁⣤⡤⢴⠋⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⠃⠀⡈⠀⠄⠙⢿⣦⣽⣿⣾⣷⡿⠷⠚⠉⠉⠀⡀⠀⠀⡀⡀⣄⣴⠶⠋⠀⡀⠸⣇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⡀⠀⠐⠀⠂⠄⡀⠉⠓⠶⠲⠚⠉⢩⣏⢻⣛⠛⠛⠛⠛⠉⡉⠉⠀⡀⠄⠂⢀⠀⠸⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣇⠀⠌⠀⠁⠠⠐⠀⠂⠀⢄⣠⣤⣿⣿⣾⣷⣤⣤⡀⠄⠐⠀⠄⠁⡀⠄⠂⠀⠄⣸⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⠷⣤⣈⠐⠀⠠⠁⡀⣡⣿⣿⣿⣿⣿⢿⣿⣿⣿⣿⣦⠐⠈⢀⠐⠀⣀⣀⣡⣴⢿⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣇⠀⠉⠙⠂⠀⠄⠂⠁⣿⣿⣿⣿⣿⣿⢸⡿⣿⡿⡿⠿⠆⠀⠌⠀⠂⠉⠋⠉⢉⢸⡆⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡏⠀⠌⠀⠐⠈⢀⠐⠈⠹⣿⣿⣿⣿⣿⣿⣿⣦⣤⣀⠐⠀⠠⠈⢀⠁⠐⠈⢰⡏⠰⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⠃⠀⡐⠈⢀⠂⠠⠀⢂⠀⡉⠛⠿⣿⣿⣿⣿⣿⣿⣿⣷⡌⠀⢂⠠⠐⠈⠀⣿⡇⠘⣧⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⡏⠀⡐⠀⠀⠂⠀⠁⠐⢠⣤⣴⣶⣶⢸⣿⢹⡟⣿⣿⣿⣿⣷⠀⠠⠀⠐⠈⠀⢸⣇⠈⣿⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⠃⠀⠄⠂⠁⠠⢁⠈⠄⠘⢿⣿⣿⣿⣿⣿⣼⣿⣿⣿⣿⣿⠇⠀⡐⠀⠡⠀⢁⠀⡈⠀⢹⡆⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⠶⣤⣄⡐⠈⢀⠠⠐⠀⠂⠈⠻⠿⣿⣿⣿⣿⣿⣿⡿⠟⠁⠠⠐⠀⠈⠄⠈⠀⠠⢀⣤⡿⢧⣄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣷⡀⠀⡀⠈⢁⠀⠀⠄⠂⠀⣁⠀⠐⠀⠸⠿⠸⠗⠀⠀⣀⡈⠀⠐⠀⠡⠀⠐⠒⠛⠉⠁⠀⠀⠹⣦⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⠇⠀⡀⠄⠁⠠⠐⠈⡀⠌⠀⠈⠉⠛⠛⠛⠟⠻⠛⠛⠛⠉⢀⠐⠈⢀⠁⠠⠁⢀⠂⠠⠁⠈⠠⠀⢻⡄⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣰⣋⡤⣴⣤⣀⠈⠄⠀⡁⠠⠀⠌⢀⠡⠐⠀⠂⡀⠂⠁⡀⠂⢈⠀⠠⠈⢀⠀⠂⠠⠀⠠⢀⠐⠀⠂⢄⣸⠇⠀⠀⠀
⠀⣀⣀⣤⣴⣶⣞⣿⣟⠾⣽⣫⣽⣓⣯⣶⡁⠀⠄⠐⠠⠀⠠⠀⠂⠁⡀⠄⠁⡀⠐⡀⠠⠁⢀⠂⣀⣈⣤⣬⣤⣴⣶⣯⣽⢻⢶⣧⣆⢄⡀
⢻⡷⢯⣗⣺⣻⣿⣝⠾⣽⣶⣿⣿⣿⣿⡯⡁⠑⠚⠒⠶⠶⠶⠶⠶⠦⡤⢤⠤⠤⠤⠤⠴⠒⢺⣿⢽⣺⢯⡽⠮⣟⣻⣿⣿⣿⣟⢶⣺⣿⣷
⠀⠉⠛⠺⠿⠿⠖⠛⠛⠻⢿⣿⢯⣝⡲⣭⣿⣵⢢⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠓⠿⢿⣿⣻⠭⠷⠟⠛⠛⠉⠉⠁⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠓⠿⣿⣶⣶⣏⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀''')
    continu3 = input("do you want to continue (yes or no)")
    if continu3.lower().strip() == "no":
        print(f'''you lost {loses} times \n you won {wins} times \n and you played {rounds} rounds''')
        time.sleep(5)
        running = False
        break
    elif continu3.lower().strip() == "yes":
        print('lets try this again \n')
    else:
        while continu3.lower() != "yes" and continu3.lower() != "no":
            print(f'what is {continu3}??')
            continu3 = input("do you want to continue (yes or no)")
            if continu3.strip().lower() == "no":
                print(f'''you lost {loses} times \n you won {wins} times \n and you played {rounds} rounds''')
                time.sleep(5)
                running = False
                break
            elif continu3.lower().strip() == "yes":
                print('lets try this again \n')

if rich is True:
    print('nice')
