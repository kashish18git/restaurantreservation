import datetime

# --- Global Data Structures (replacing CSV files) ---

menu_data = {
    1: {"name": "Fried Rice", "price": 250},
    2: {"name": "Chholle Bhature", "price": 350},
    3: {"name": "Veg Biryani", "price": 370},
    4: {"name": "Palak Paneer", "price": 280},
    5: {"name": "Masala Dosa", "price": 190},
    6: {"name": "Chana Kadi", "price": 220},
    7: {"name": "Palak Kofta", "price": 300}
}

# In-memory storage for current order
current_order = {} 
# In-memory storage for all reservations
reservations_list = []
# In-memory storage for customer feedback
feedback_list = []
# Simulated Loyalty Program
LOYALTY_CUSTOMERS = {"John Doe", "Jane Smith", "Alice", "Bob"}


def display_header(title):
    """Prints a formatted header."""
    print("=" * 50)
    print(f"{title:^50}")
    print("=" * 50)

def get_loyalty_discount(customer_name):
    """Checks if the customer is a loyalty member and returns the discount rate."""
    if customer_name.lower() in [name.lower() for name in LOYALTY_CUSTOMERS]:
        print("\n\t*** Loyalty Member Detected! You receive 10% off! ***")
        return 0.10
    else:
        return 0.05 # Default 5% discount

def display_menu():
    """Displays the menu from the in-memory dictionary."""
    display_header("Heritage Restaurant Menu")
    print(" {:<5} {:<25} {:>10}".format("No.", "Item", "Price (INR)"))
    print("-" * 50)
    for num, item in menu_data.items():
        print(f" {num:<5} {item['name']:<25} {item['price']:>10}")
    print("-" * 50)

def edit_order():
    """Allows customer to modify current items in their order."""
    if not current_order:
        print("\tYour current order is empty. Please place an order first.")
        return

    print("\n\t--- Edit Your Order ---")
    print("\tCurrent Items:")
    for num, item in menu_data.items():
        if item['name'] in current_order:
            print(f"\t{num}. {item['name']} - {current_order[item['name']]} Qty")
    
    try:
        choice = input("\n\tEnter the number of the item to modify, or 'R' to remove an item: ").upper()
        
        if choice == 'R':
            item_name_to_remove = input("\tEnter the name of the item to remove: ")
            if item_name_to_remove in current_order:
                del current_order[item_name_to_remove]
                print(f"\t'{item_name_to_remove}' removed from your order.")
            else:
                print("\tItem not found in your order.")
            return

        dish_num = int(choice)
        if dish_num not in menu_data:
            print("\tInvalid dish number.")
            return
        
        item_name = menu_data[dish_num]['name']
        current_qty = current_order.get(item_name, 0)
        
        new_quant = int(input(f"\tCurrent quantity of {item_name} is {current_qty}. Enter new quantity: "))
        
        if new_quant <= 0:
            if item_name in current_order:
                del current_order[item_name]
                print(f"\t{item_name} removed from order.")
        else:
            current_order[item_name] = new_quant
            print(f"\tOrder updated: {item_name} quantity set to {new_quant}.")

    except ValueError:
        print("\tInvalid input. Please enter a number or 'R'.")
    except Exception as e:
        print(f"\tAn error occurred during editing: {e}")


def place_order():
    """Allows the customer to place an order, storing it in memory."""
    print("\n\t--- PLEASE PLACE YOUR ORDER ---")
    display_menu()
    
    global current_order
    
    while True:
        try:
            choice = input("\tEnter dish number or 'E' to edit current order: ").upper()
            
            if choice == 'E':
                edit_order()
                continue
            
            dish_num = int(choice)
            
            if dish_num not in menu_data:
                print("\tWrong option selected.")
                continue
            
            item_name = menu_data[dish_num]['name']
            quant = int(input(f"\tEnter number of {item_name} you want to order: "))
            
            if quant > 0:
                # Add/Update order
                current_order[item_name] = current_order.get(item_name, 0) + quant
                print(f"\tAdded {quant} x {item_name} to your order.")
            else:
                print("\tQuantity must be positive.")
            
            ans = input("\tAnything else? (y/n): ")
            if ans.lower() == "n":
                break
                
        except ValueError:
            print("\tInvalid input. Please enter a valid dish number or 'E'.")
        except Exception as e:
            print(f"\tError placing order: {e}")

    if current_order:
        print("\tOrder placed successfully. Use option 5 to Generate Bill.")
    else:
        print("\tNo items ordered.")


def generate_bill(customer_name):
    """Generates the bill, applying loyalty discounts."""
    if not current_order:
        print("\n\tERROR: Cannot generate bill. Please place an order first (Option 2).")
        return

    display_header("Final Bill")
    print(f"Customer: {customer_name}")
    print("-" * 50)
    print(" {:<25} {:>10} {:>10}".format("Item", "Qty", "Cost (INR)"))
    print("-" * 50)
    
    subtotal = 0
    
    # Calculate subtotal and display items
    for item_name, quantity in current_order.items():
        price = next((data['price'] for data in menu_data.values() if data['name'] == item_name), 0)
        item_cost = price * quantity
        subtotal += item_cost
        print(" {:<25} {:>10} {:>10}".format(item_name, quantity, item_cost))
        
    print("-" * 50)
    print(" {:<35} {:>10}".format("Subtotal:", subtotal))
    
    # Apply discount
    discount_rate = get_loyalty_discount(customer_name)
    discount_amount = round(subtotal * discount_rate, 2)
    final_amount = round(subtotal - discount_amount, 2)
    
    print(" {:<35} {:>10}".format(f"Discount ({int(discount_rate*100)}%):", f"-{discount_amount}"))
    print("-" * 50)
    print(" {:<35} {:>10}".format("NET TOTAL:", final_amount))
    print("=" * 50)
    
    # Clear the order after generating the bill
    current_order.clear()
    print("\tOrder complete. The current order has been cleared.")

def manage_reservation():
    """Handles reservation check and new reservations."""
    print("\n\t--- Reservation Information ---")
    ans = input("Do you have an existing reservation? (y/n): ")
    
    if ans.lower() == "n":
        anss = input("Would you like to reserve a seat? (y/n): ")
        if anss.lower() == "y":
            print("\tProceeding to reserve a seat.")
            try:
                namess = input("Dear Customer, please enter your name for reservation: ")
                time_str = input("Please enter the time (HH:MM e.g., 18:30): ")
                seats = int(input("Please enter the number of seats (1-10): "))
                
                # Basic validation
                if not (1 <= seats <= 10):
                    print("\tInvalid number of seats. Must be between 1 and 10.")
                    return
                
                # Simple time format check (not exhaustive)
                datetime.datetime.strptime(time_str, '%H:%M')
                
                new_reservation = {
                    'Name': namess,
                    'Time': time_str,
                    'Seats': seats
                }
                reservations_list.append(new_reservation)
                
                print("\n\tReservation successful!")
                print(f"\tName: {namess}")
                print(f"\tTime: {time_str}")
                print(f"\tNumber of seats: {seats}")

            except ValueError:
                print("\tInvalid input for time or seats. Please use HH:MM format and enter a number for seats.")
            except Exception as e:
                print(f"\tReservation error: {e}")
        else:
            print("\tYou chose not to reserve a seat.")
            
    elif ans.lower() == "y":
        name_file = input("Dear Customer, kindly enter the name under which the reservation was made: ")
        found = False
        print("\n\tSearching for reservation...")
        for row in reservations_list:
            if row['Name'].lower() == name_file.lower():
                print("\tReservation Found:")
                print(f"\tName: {row['Name']}")
                print(f"\tTime: {row['Time']}")
                print(f"\tNumber of seats: {row['Seats']}")
                found = True
                break
        
        if not found:
            print("\tNo reservation found under that name.")
            
    else:
        print("\tInvalid input.")

def cancel_reservation():
    """Cancels a reservation from the in-memory list."""
    name_file = input("Dear Customer, kindly enter the name under which the reservation was made: ")
    
    global reservations_list
    initial_count = len(reservations_list)
    
    # Filter out the reservation to be cancelled (case-insensitive)
    reservations_list = [
        row for row in reservations_list 
        if row['Name'].lower() != name_file.lower()
    ]
    
    final_count = len(reservations_list)
    
    if final_count < initial_count:
        print(f"\tReservation under the name '{name_file}' has been successfully canceled.")
    else:
        print("\tNo reservation found under that name to cancel.")

def submit_feedback(customer_name):
    """Allows the user to submit a rating and comment, storing it in memory."""
    print("\n\t--- Customer Feedback ---")
    try:
        rating = int(input("\tPlease rate our service (1 to 5 stars): "))
        if not (1 <= rating <= 5):
            print("\tRating must be between 1 and 5.")
            return

        comment = input("\tAny comments or suggestions (optional, press Enter to skip): ")
        
        feedback_entry = {
            'Customer': customer_name,
            'Rating': rating,
            'Comment': comment,
            'Timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        feedback_list.append(feedback_entry)
        print("\n\tThank you! Your feedback has been recorded.")

    except ValueError:
        print("\tInvalid input. Please enter a number for the rating.")


# --- Main Application Logic ---

display_header("WELCOME TO HERITAGE RESTAURANT")

customer_name = input("Dear customer, Please enter your name: ")

def open_hours():
    print("\tMonday to Saturday: 10am to 12pm")
    print("\tClosed on Sundays")


while True:
    print("\n--- Main Menu ---")
    print("1. Display Menu")
    print("2. Place/Edit Order")
    print("3. Check Reservation")
    print("4. Cancel Reservation")
    print("5. Generate Bill")
    print("6. Opening Hours")
    print("7. Submit Feedback") # New Feature
    print("8. Exit")
    
    try:
        choice = int(input("Enter your choice (1-8): "))
        
        if choice == 1:
            display_menu()
        elif choice == 2:
            place_order()
        elif choice == 3:
            manage_reservation()
        elif choice == 4:
            cancel_reservation()
        elif choice == 5:
            generate_bill(customer_name)
        elif choice == 6:
            open_hours()
        elif choice == 7:
            submit_feedback(customer_name)
        elif choice == 8:
            break
        else:
            print("\tWrong Choice Selected")
    
    except ValueError:
        print("\tInvalid input. Please enter a number corresponding to the menu option.")

    # Continue prompt only if not exiting
    if choice != 8:
        ans = input("Do you want to continue again? (y/n): ")
        if ans.lower() == "n":
            break

# Final Exit Message
display_header("Thank you for visiting Heritage Restaurant!")
print(f"Hope you liked our service, {customer_name}. Visit Again.")
print("=" * 50)

# Optional: Display collected data for debugging/review (Not part of user interaction)
# print("\n--- Debug Info ---")
# print("All Reservations:", reservations_list)
# print("All Feedback:", feedback_list)