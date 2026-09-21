# python lab monkey resturant
# jahkeem pianhki
# 9/14/2026
print("welcome to John monkey's")

reservation = input("Do you have a reservation? ")
time = input("What time is your reservation? ")
guests = int(input("How many people will be dining? "))

print("Great! Let's place your order:")
apps = input("How many appetizers for the table? ")
apps = int(apps)
entrees = int(input("How many entrees tonight? "))
desserts = int(input("Any desserts? "))

loyalty = input("Are you a loyalty club member? ")

member_level = "none"
if loyalty == "yes":
    member_level = input("What level are you (silver or gold)? ")

subtotal = (apps * 9.99) + (entrees * 19.99) + (desserts * 7.99)

gratuity = 0
if guests >= 6:
    gratuity = subtotal * 0.2
else:
    if entrees >= 6:
        gratuity = subtotal * 0.2

total = subtotal + gratuity

points = 0
if loyalty == "yes" and member_level == "silver":
    points = int(total * 5)
if loyalty == "yes" and member_level == "gold":
    points = int(total * 10)

print("----- Your Receipt -----")
print("Appetizers: " + str(apps) + " @ $9.99 = $" + "%.2f" % (apps * 9.99))
print("Entrees: " + str(entrees) + " @ $19.99 = $" + "%.2f" % (entrees * 19.99))
print("Desserts: " + str(desserts) + " @ $7.99 = $" + "%.2f" % (desserts * 7.99))
if gratuity > 0:
    print("Gratuity (20%): $" + "%.2f" % gratuity)
print("------------------------")
print("TOTAL: $" + "%.2f" % total)

print(" Thanks for dining with Johnny Monkey’s!")
if loyalty == "yes":
    print("You earned " + str(points) + " loyalty points.")