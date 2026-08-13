def name_generator(town, name):
    return town + " " + name

def main(): 
    print("Welcome to the Band Name Generator!")
    print("You'll be prompted to enter a town and a name, and we'll generate a band name for you.")
    town_input = input("Enter a town: ")
    name_input = input("Enter a name: ")
    print("Your band name could be:", name_generator(town_input, name_input))

if __name__ == "__main__":
    main()
