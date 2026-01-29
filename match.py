fruit=input("Enter a fruit")
match fruit:
    case "apple":
        print("you have given an apple")
    case "mango":
        print("you have given a mango")
    case _:
        print("Invalid input")