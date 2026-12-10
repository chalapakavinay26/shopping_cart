def calculate_discount(subtotal, discount_percent):
    discount_amount = (subtotal * discount_percent) / 100
    final_total = subtotal - discount_amount
    return discount_amount, final_total


def get_positive_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            val = float(raw)
            if val > 0:
                return val
            print("Enter a number greater than 0.")
        except ValueError:
            print("Invalid number. Try again.")


def get_discount_percent(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            pct = float(raw)
            if 0 <= pct <= 100:
                return pct
            print("Discount must be between 0 and 100.")
        except ValueError:
            print("Invalid number. Try again.")


def run_cart():
    cart = []
    print("=== Shopping Cart & Discount Calculator ===")

    while True:
        print("\n1. Add Item")
        print("2. View Cart")
        print("3. Checkout with Discount")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            name = input("Item name: ").strip()
            if not name:
                print("Item name cannot be empty.")
                continue
            price = get_positive_float("Price per item: ")
            qty = int(get_positive_float("Quantity: "))
            total_item = price * qty
            cart.append((name, price, qty, total_item))
            print(f"Added {qty} x {name} = {total_item:.2f}")

        elif choice == "2":
            if not cart:
                print("Cart is empty.")
            else:
                print("\n--- Cart Items ---")
                subtotal = 0.0
                for i, (name, price, qty, total_item) in enumerate(cart, 1):
                    subtotal += total_item
                    print(f"{i}. {name} | {price:.2f} x {qty} = {total_item:.2f}")
                print(f"Subtotal: {subtotal:.2f}")

        elif choice == "3":
            if not cart:
                print("Cart is empty. Add items first.")
                continue
            subtotal = sum(item[3] for item in cart)
            disc_pct = get_discount_percent("Discount % (0-100): ")
            disc_amt, final_amt = calculate_discount(subtotal, disc_pct)
            print("\n--- Bill Summary ---")
            print(f"Subtotal      : {subtotal:.2f}")
            print(f"Discount ({disc_pct:.1f}%): -{disc_amt:.2f}")
            print(f"Final Payable : {final_amt:.2f}")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Choose a valid option from 1 to 4.")


if __name__ == "__main__":
    run_cart()
  
