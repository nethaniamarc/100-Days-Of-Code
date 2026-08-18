def pizza_order(bill):
    size = input("What size pizza do you want? S, M, or L: ")
    bill += size_cost(size)

    add_pepperoni = input("Do you want pepperoni? Y or N: ")
    bill += pepperoni_price(add_pepperoni, size)

    extra_cheese = input("Do you want extra cheese? Y or N: ")
    bill += extra_cheese_price(extra_cheese)
    return bill

def size_cost(size):
    if size == "S":
        return 15
    elif size == "M":
        return 20
    elif size == "L":
        return 25
    else:
        return 0

def pepperoni_price(add_pepperoni, size):
    if add_pepperoni == "Y":
        if size == "S":
            return 2
        else:
            return 3
    else:
        return 0

def extra_cheese_price(add_cheese):
    if add_cheese == "Y":
        return 1
    else:
        return 0



def main():
    print("Welcome to Python Pizza Deliveries!")
    bill = 0
    order = input("Would you like to order a pizza? (Y/N): ")
    while order == "Y":
        bill = pizza_order(bill)
        order = input("Would you like to order another pizza? (Y/N): ")

    print(f"Your final bill is: ${bill}")

if __name__ == "__main__":
    main()