#create a dictionary

food_menu = {
    "noodles": 90,
    "triple_rice": 120,
    "fried_rice": 100,
    "kaju_panner": 250.50,
    "tandoor_roti": 15.90,
    "water_bottle": 30
}


food_menu["plain_rice"]= 80

#existing price change
food_menu["noodles"] = 130

try:
    food_menu.pop["noodles"]
except:
    print("It is not present in food_menu")


print(food_menu)