
# BUS TICKET COUNTER

route = "Dhaka - Chittagong"
total_seats = 40
available_seats = 40
ticket_price = 800

total_tickets_sold = 0
total_income = 0

print("=" * 45)
print("       BUS TICKET COUNTER")
print("=" * 45)
print(f"Route       : {route}")
print(f"Total Seats : {total_seats}")
print(f"Ticket Fare : Tk {ticket_price}")

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Buy Tickets")
    print("2. Available Seats")
    print("3. Today's Report")
    print("4. Close Counter")
    print("===============================")

    choice = input("Enter your choice: ")

    # OPTION 1: BUY TICKETS

    if choice == "1":

        if available_seats == 0:
            print("\nHousefull! 🎉")
            continue

        quantity = input("How many tickets do you need? ")

        if not quantity.isdigit():
            print("Invalid quantity! Please enter a number.")
            continue

        quantity = int(quantity)

        if quantity <= 0:
            print("Please enter a valid ticket quantity.")

        elif quantity > available_seats:
            print(f"Sorry, only {available_seats} seats available.")

        else:

            print("\nPassenger Type:")
            print("1. General")
            print("2. Student")
            print("3. Child")

            passenger = input("Select passenger type: ")

            if passenger == "1":
                passenger_type = "General"
                discount = 0

            elif passenger == "2":
                passenger_type = "Student"
                discount = 20

            elif passenger == "3":
                passenger_type = "Child"
                discount = 50

            else:
                print("Invalid passenger type.")
                continue

            # Calculate Fare

            subtotal = quantity * ticket_price

            discount_amount = subtotal * discount / 100

            final_amount = subtotal - discount_amount

            # Bulk Discount

            bulk_discount = 0

            if quantity >= 5:
                bulk_discount = 100
                final_amount -= bulk_discount

            # Update Seats and Income

            available_seats -= quantity
            total_tickets_sold += quantity
            total_income += final_amount

            # Print Receipt

            print("\n" + "=" * 40)
            print("           BUS TICKET RECEIPT")
            print("=" * 40)

            print(f"Route          : {route}")
            print(f"Passenger Type : {passenger_type}")
            print(f"Tickets        : {quantity}")
            print(f"Ticket Price   : Tk {ticket_price}")
            print(f"Subtotal       : Tk {subtotal:.2f}")
            print(f"Discount       : Tk {discount_amount:.2f}")
            print(f"Bulk Discount  : Tk {bulk_discount:.2f}")

            print("-" * 40)

            print(f"Total Amount   : Tk {final_amount:.2f}")
            print(f"Remaining Seat : {available_seats}")

            print("=" * 40)

            if available_seats == 0:
                print("\nHousefull! 🎉")

    # OPTION 2: AVAILABLE SEATS

    elif choice == "2":

        print(f"\nAvailable Seats: {available_seats}")

        if available_seats == 0:
            print("Housefull! 🎉")

    # OPTION 3: TODAY'S REPORT

    elif choice == "3":

        print("\n========== TODAY'S REPORT ==========")

        print(f"Total Tickets Sold : {total_tickets_sold}")
        print(f"Total Income       : Tk {total_income:.2f}")
        print(f"Available Seats    : {available_seats}")

        print("====================================")

    # OPTION 4: CLOSE COUNTER

    elif choice == "4":

        print("\n========== FINAL REPORT ==========")

        print(f"Route              : {route}")
        print(f"Total Seats        : {total_seats}")
        print(f"Tickets Sold       : {total_tickets_sold}")
        print(f"Available Seats    : {available_seats}")
        print(f"Total Income       : Tk {total_income:.2f}")

        print("==================================")
        print("Bus Counter Closed. Thank You!")

        break

    # INVALID OPTION

    else:
        print("Invalid option! Please select 1 to 4.")
