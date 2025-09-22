#--------------------Simple-CLI-calculator:----------------------------------------

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        if s.lower() in ("q", "quit", "exit"):
            raise SystemExit
        try:
            return float(s)
        except ValueError:
            print("❌ Invalid number. Enter a valid number or 'q' to quit.")

def main():
    menu = {
        "1": ("Add", add),
        "2": ("Subtract", subtract),
        "3": ("Multiply", multiply),
        "4": ("Divide", divide),
    }

    print("🧮 CLI Calculator — type 'q' anytime to quit\n")
    while True:
        for k, (name, _) in menu.items():
            print(f"{k}. {name}")
        print("q. Quit")

        choice = input("Choose operation: ").strip().lower()
        if choice in ("q", "quit", "exit"):
            print("👋 Goodbye!")
            break
        if choice not in menu:
            print("Invalid choice ❌ — try again.\n")
            continue

        try:
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            fn = menu[choice][1]
            result = fn(a, b)
        except ZeroDivisionError as e:
            print("❌ Error:", e, "\n")
            continue
        except SystemExit:
            print("👋 Goodbye!")
            break

        print(f"✅ Here is your Result: {result}\n")

if __name__ == "__main__":
    main()