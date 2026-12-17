"""Run this file together. Predict which lines will print for each input."""


def read_deposit():
    while True:
        text = input("Deposit in whole dollars > ")
        try:
            amount = int(text)
        except ValueError:
            print("Conversion failed. Enter a whole number.")
        else:
            print("Conversion worked.")
            if amount > 0:
                return amount
            print("The deposit must be positive.")
        finally:
            print("Attempt finished.")


if __name__ == "__main__":
    print("Try ten, then -5, then 10. When will finally run?")
    deposit = read_deposit()
    print(f"Accepted ${deposit}.")
    print("Which input needed except? Which needed an if statement?")
