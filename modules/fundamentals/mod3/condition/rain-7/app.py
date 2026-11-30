print("If it's not rainning just press enter")
rain = bool(input("Is it rainning?: ").lower())

if not rain == True and rain == "sim":
    print("Go to school")
else:
    print("Do not go to school")