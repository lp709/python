while True:
    rain = input("Is it rainning?: ").lower()

    if rain == "no":
        print("Go to school")
        break
    elif rain == "yes":
        print("Do not go to school")
        break
    else:
        print("\nPlease try: yes  or no\n")