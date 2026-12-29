# Exness AI Bot
# Version 1.0 Demo

def welcome():
    print("========================")
    print("     EXNESS AI BOT")
    print("========================")
    print("AI Trading Assistant")
    print("Demo mode - No real trades")


def risk_calculator():
    balance = float(input("Enter account balance: "))
    risk = float(input("Risk percentage (1-2): "))
    stop_value = float(input("Loss per unit at stop: "))

    if balance <= 0 or not 0 < risk <= 2 or stop_value <= 0:
        print("Invalid input.")
        return

    risk_amount = balance * risk / 100
    quantity = risk_amount / stop_value

    print("Risk amount:", round(risk_amount, 2))
    print("Position quantity:", round(quantity, 4))


if __name__ == "__main__":
    welcome()
    risk_calculator()
