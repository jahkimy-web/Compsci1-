# jahkeem pianhki
# 11/13/2026
# email check lab
quest = "yes"
while quest.lower() != "no":
    ants = input("enter your email: ")

    atsym = ants.find("@")
    psym = ants.find(".")

    if atsym == -1:
        print("missing @ symbol bro")
    elif atsym == 0:
        print("you need a user before the @")
    elif psym == -1:
        print("missing a dot like .com")
    else:
        user = ants[0:atsym]
        domainexpand = ants[atsym + 1:]

        print("valid email!")
        print("user:", user)
        print("domain:", domainexpand)

    quest = input("\n do you want to check another email")
    if quest.lower() == "yes":
        print("okay")
    else:
        while quest.lower() != "yes" and quest.lower() != "no":
            print("what?")
            quest = input("\n do you want to check another email?")
    if quest.lower() == "no":
        break

# jahkeem pianhki
# 11/16/2026
# email check lab
runnn = ""
while runnn.lower() != "no":
    email = input("enter an email address: ")
    status = "yes boi"
    at_sym = email.find("@")
    last_at = email.rfind("@")
    emspace = email.find(" ")
    doty2 = email.find("..")
    total_len = len(email)
    if total_len >= 254 or emspace != -1:
        status = "no boi"
    elif at_sym == -1 or at_sym != last_at or at_sym == 0 or at_sym == total_len - 1:
        status = "no boi"
    elif doty2 != -1:
        status = "no boi"
    else:
        user = email[0:at_sym]
        domain_str = email[at_sym + 1:]
        user_len = len(user)
        domain_len = len(domain_str)
        dot_idx = domain_str.find(".")
        if user_len > 64 or domain_len > 255 or dot_idx == -1:
            status = "no boi"
    print("Status:", status)
    if status == "yes boi":
        print("user:", user)
        print("domain:", domain_str)
    again_str = input("\ndo you want to test another email? (yes or no): ")
    if again_str.lower() == "yes":
        print("okay")
    else:
        while again_str.lower() != "yes" and again_str.lower() != "no":
            print("what?")
            again_str = input("\ndo you want to test another email? ")
    if again_str.lower() == "no":
        runnn = "no"