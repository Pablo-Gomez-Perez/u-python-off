
#Working on modify variables data

name = "Fabian Cancellara"
races_won = 70
is_active = False


def print_cyclist_info(name, races, is_active):
    print("====== Ciclyst information =========")
    print("Name: " + name)
    print("Races won: " + str(races))
    print("Is active: " + "Yes" if is_active else "No")
    print("===================================")

print_cyclist_info(name, races_won, is_active)

name = "Chris Froome"
races_won = 120
is_active = False

print_cyclist_info(name, races_won, is_active)