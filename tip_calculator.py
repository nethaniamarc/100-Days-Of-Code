bill = 0
tip = 0
num_people = 0

def get_user_inputs():
    global bill, tip, num_people
    bill = float(input("What was the total bill? $"))
    tip = float(input("What percentage tip would you like to give?"))
    num_people = int(input("How many people to split the bill? "))

def tip_calculator(bill, tip, num_people):
    total = bill + (bill * tip / 100)
    return float(round(total / num_people, 2))

def main():
    print("Welcome to the Tip Calculator!")
    get_user_inputs()
    print(f"Each person should pay: ${tip_calculator(bill, tip, num_people)}")

if __name__ == "__main__":
    main()