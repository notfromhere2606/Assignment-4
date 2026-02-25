def get_top_numbers():
    numbers = []

    print("Enter numbers one by one. Press Enter on a blank line to finish.")

    while True:
        user_input = input("Enter a number: ")
        if user_input == "":
            break

        try:
            num = float(user_input)
            numbers.append(num)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    numbers.sort(reverse=True)
    top_five = numbers[:5]

    print("\n--- Results ---")
    if top_five:
        print(f"The top {len(top_five)} numbers are:")
        for i, val in enumerate(top_five, 1):
            print(f"{i}. {val}")
    else:
        print("No numbers were entered.")

if __name__ == "__main__":
    get_top_numbers()