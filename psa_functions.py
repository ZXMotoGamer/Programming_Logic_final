"""
Functions
"""

import os

SYSTEM_MAIN_MENU = "\n\t\tPitstop Auto\n\n1. New Work Order\n2. Customer information\n3. Customer history\n4. Quit"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def main_menu():
    while True:
        print(SYSTEM_MAIN_MENU)
        try:
            main_menu_choice = int(input("\nMenu option: ").strip())
            if main_menu_choice not in (1, 2, 3, 4):
                clear_screen()
                print("\nInvalid menu option, please enter a menu option.")
            else:
                return main_menu_choice
        except ValueError:
            clear_screen()
            print("\nInvalid entry, please enter a number.")


def make_new_work_order():
    # Todo: produce a ticket/service invoice from customer service requests.
    pass


def add_new_customer():
    # Todo: ask customer for all relevant info for system archives.
    while True:
        new_customer_name = input("Customer name: ").strip().upper()
        new_customer_address = input("Customer address: ").strip().upper()
        new_customer_phone_number = input("Customer phone number: ").strip()
        new_customer_vehicle_year = input("Customer vehicle year: ").strip().upper()
        new_customer_vehicle_make = input("Customer vehicle make: ").strip().upper()
        new_customer_vehicle_model = input("Customer vehicle model: ").strip().upper()
        new_customer_license_plate = input("Customer license plate: ").strip().upper()
        new_customer_info = (
            new_customer_name,
            new_customer_address,
            new_customer_phone_number,
            new_customer_vehicle_year,
            new_customer_vehicle_make,
            new_customer_vehicle_model,
            new_customer_license_plate,
        )
        print(new_customer_info)


def update_customer_info():
    # Todo: change old customer info to new correct info.
    pass


def lookup_customer_history():
    # Todo: search for customer archived history.
    pass


def calculate_price():
    # Todo: calculate prices of customer services requested.
    pass


def display_invoice():
    # Todo: display invoice/services mark up for customer.
    pass


def archive_invoice():
    # Todo: save invoice/service mark up for customer history
    pass
