import math

def check_prime():
    try:
        num = int(input("Enter an integer to check: "))
        if num <= 1:
            print(f"{num} is not a prime number.")
            return

        is_prime = True
        limit = int(math.sqrt(num)) + 1

        for i in range(2, limit):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(f"Yes, {num} is a prime number!")
        else:
            print(f"No, {num} is not a prime number.")

    except ValueError:
        print("That's not an integer. Please try again.")

if __name__ == "__main__":
    check_prime()