balance = []

try:
    with open("balance.txt", "r") as f:
        balance = [int(x) for x in f.read().splitlines()]
except FileNotFoundError:
    pass



while True:
    choise = input("Please choose an option:\n1. Add invoice \n2. Add expense \n3. Show current balance \n4. Show history"
                   "\n5. Delete entry \n6. Exit ")

    if choise == "1":
        amount = int(input("Please add invoice amount: "))
        balance.append(amount)

        with open("balance.txt", "w") as f:
            for item in balance:
                f.write(str(item) + "\n")


    elif choise == "2":
        amount = int(input("Please add expense: "))
        balance.append(-amount)
        with open("balance.txt", "w") as f:
            for item in balance:
                f.write(str(item) + "\n")

    elif choise == "3":
        total = sum(balance)
        print(total)



    elif choise == "4":
        if len(balance) == 0:
            print("No entries!")
        else:
            for i, item in enumerate(balance, start=1):
                print(f"{i}. {item}")


    elif choise == "5":
        if len(balance) == 0:
            print("Nothing to delete!")
        else:
            for i, item in enumerate(balance, start=1):
                print(f"{i}. {item}")

            num = int(input("Which entry to delete: "))
            index = num - 1

            if 0 <= index < len(balance):
                balance.pop(index)

                with open("balance.txt", "w") as f:
                    for item in balance:
                        f.write(str(item) + "\n")

                print("Entry deleted!")
            else:
                print("Invalid number!")

    elif choise == "6":
        break
