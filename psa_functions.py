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


def input_confirmation():
    while True:
        confirmation = (
            input("\nConfirm that information entered is correct (Yes/No): ")
            .strip()
            .upper()
        )
        if confirmation == "NO":
            return "edit"
        elif confirmation == "YES":
            return "confirm"
        else:
            print("\nPlease confirm info entered with (Yes/No)")


def edit_customer_info(customer_record):
    edit_customer_info_menu = "1. Name\n2. Address\n3. Phone number\n4. Vehicle year\n5. Vehicle make\n6. Vehicle model\n7. License plate\n8. Quit editing"
    while True:
        clear_screen()
        print(edit_customer_info_menu)
        try:
            edit_menu_choice = int(
                input("\nInput the option you want to edit: ").strip()
            )
            match (edit_menu_choice):
                case 1:
                    customer_name = input("Customer name: ").strip().upper()
                    customer_record[0] = customer_name

                case 2:
                    customer_address = input("Customer address: ").strip().upper()
                    customer_record[1] = customer_address

                case 3:
                    customer_phone_number = input("Customer phone number: ").strip()
                    customer_record[2] = customer_phone_number

                case 4:
                    customer_vehicle_year = (
                        input("Customer vehicle year: ").strip().upper()
                    )
                    customer_record[3] = customer_vehicle_year

                case 5:
                    customer_vehicle_make = (
                        input("Customer vehicle make: ").strip().upper()
                    )
                    customer_record[4] = customer_vehicle_make

                case 6:
                    customer_vehicle_model = (
                        input("Customer vehicle model: ").strip().upper()
                    )
                    customer_record[5] = customer_vehicle_model

                case 7:
                    customer_license_plate = (
                        input("Customer license plate: ").strip().upper()
                    )
                    customer_record[6] = customer_license_plate

                case 8:
                    return

                case _:
                    print("\nA number must be entered from the provided options")
                    acknowledge = input("\nPress enter to continue. ")

        except ValueError:
            print("\nA number must be entered from the provided options.")
            acknowledge_error = input("\nPress enter to continue. ")


def add_new_customer():
    # Todo: ask customer for all relevant info for system archives.
    clear_screen()
    new_customer_name = input("Customer name: ").strip().upper()
    new_customer_address = input("Customer address: ").strip().upper()
    new_customer_phone_number = input("Customer phone number: ").strip()
    new_customer_vehicle_year = input("Customer vehicle year: ").strip().upper()
    new_customer_vehicle_make = input("Customer vehicle make: ").strip().upper()
    new_customer_vehicle_model = input("Customer vehicle model: ").strip().upper()
    new_customer_license_plate = input("Customer license plate: ").strip().upper()
    new_customer_info = [
        new_customer_name,
        new_customer_address,
        new_customer_phone_number,
        new_customer_vehicle_year,
        new_customer_vehicle_make,
        new_customer_vehicle_model,
        new_customer_license_plate,
    ]
    while True:
        clear_screen()
        print(
            f"\nName: {new_customer_info[0]}"
            f"\nAddress: {new_customer_info[1]}"
            f"\nPhone number: {new_customer_info[2]}"
            f"\nVehicle year: {new_customer_info[3]}"
            f"\nVehicle make: {new_customer_info[4]}"
            f"\nVehicle model: {new_customer_info[5]}"
            f"\nLicense plate: {new_customer_info[6]}"
        )
        if input_confirmation() == "edit":
            edit_customer_info(new_customer_info)
        else:
            break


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
