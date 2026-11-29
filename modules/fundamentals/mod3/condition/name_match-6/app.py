while True:
    data = input("Name: ").lower().title()

    name_1 = "Leandro"
    name_2 = "Edvaldo"

    if data == name_1 or data == name_2:
        print(f"You in, {data}")
        break
    else:
        print(f"Time out, {data} is invalid")