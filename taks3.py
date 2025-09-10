
birthday_dict = {
    "Albert Einstein": "03/14/1879",
    "Benjamin Franklin": "01/17/1706",
    "Ada Lovelace": "12/10/1815"
}

print("Welcome to the birthday dictionary. We know the birthdays of:")
for name in birthday_dict:
    print(name)


name = input("Who's birthday do you want to look up? ")


if name in birthday_dict:
    print(f"{name}'s birthday is {birthday_dict[name]}.")
else:
    print("Sorry, we don't have that person's birthday.")