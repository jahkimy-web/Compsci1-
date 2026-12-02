# while looper
# Jahkeem pianhki
# 10/19/2026
# PART 1
name_str = "alex"
for i in range(10):
    print(name_str)


ants = input("enter a number: ")
max_num = int(ants)
for x in range(max_num + 1):
    if x % 2 == 1:
        print(x)


ans2 = input("enter another number: ")
limit_num = int(ans2)

tot = 0
coun = 0

for y in range(limit_num + 1):
    tot += y
    coun += 1

avg = tot / coun
print("sum:", tot)
print("average:", avg)



# PART 2
band_str = "the living tombstone"
for i in range(0, 15):
    print(band_str)

class_str = "chemistry"
for x in range(0, 10, 1):
    print(class_str)


in1 = input("enter start: ")
in2 = input("enter stop: ")
in3 = input("enter step: ")

start_num = int(in1)
stop_num = int(in2)
step_num = int(in3)

tot = 0

for y in range(start_num, stop_num + 1, step_num):
    if y % 2 == 0:
        tot += y

print("sum of evens:", tot)

quest = ""
while quest.lower() != "exit":
    ants = input("enter a positive number: ")
    num = int(ants)

    while num < 0:
        print("not a positive number bro")
        ants = input("enter a positive number: ")
        num = int(ants)

    if num <= 1:
        print("not a prime")
    else:
        for i in range(2, num):
            if num % i == 0:
                print("not a prime")
                break
        else:
            print("Is a prime")
    quest = input("\n do you want to continue? (yes or no): ")
    if quest.lower() == "yes":
        print("okay")
    else:
        while quest.lower() != "yes" and quest.lower() != "no":
            print("what?")
            quest = input("\n do you want to continue? (yes or no): ")
    if quest.lower() == "no":
        break
