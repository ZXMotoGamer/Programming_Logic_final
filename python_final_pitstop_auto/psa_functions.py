"""
Functions
"""

import json
import os

SYSTEM_MAIN_MENU = "\n\t\tPitstop Auto\n\n1. New Work Order\n2. Customer information\n3. Customer history\n4. Quit"


def load_json(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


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


def make_work_order():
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
                    while True:
                        customer_name = input("Customer name: ").strip().upper()
                        if not customer_name:
                            print("\nName is required")
                        else:
                            customer_record[0] = customer_name
                            break

                case 2:
                    while True:
                        customer_address = input("Customer address: ").strip().upper()
                        if not customer_address:
                            print("\nAddress is required")
                        else:
                            customer_record[1] = customer_address
                            break

                case 3:
                    while True:
                        customer_phone_number = (
                            input("Customer phone number: ")
                            .strip()
                            .replace("-", "")
                            .replace(" ", "")
                            .replace("(", "")
                            .replace(")", "")
                        )
                        if not customer_phone_number.isdigit():
                            print("\nA phone number is required")
                        else:
                            customer_record[2] = customer_phone_number
                            break

                case 4:
                    while True:
                        customer_vehicle_year = (
                            input("Customer vehicle year: ").strip().upper()
                        )
                        if not customer_vehicle_year.isdigit():
                            print("\nVehicle year is required")
                        else:
                            customer_record[3] = customer_vehicle_year
                            break

                case 5:
                    while True:
                        customer_vehicle_make = (
                            input("Customer vehicle make: ").strip().upper()
                        )
                        if not customer_vehicle_make:
                            print("\nVehicle make is required")
                        else:
                            customer_record[4] = customer_vehicle_make
                            break

                case 6:
                    while True:
                        customer_vehicle_model = (
                            input("Customer vehicle model: ").strip().upper()
                        )
                        if not customer_vehicle_model:
                            print("\nVehicle model is required")
                        else:
                            customer_record[5] = customer_vehicle_model
                            break

                case 7:
                    while True:
                        customer_license_plate = (
                            input("Customer license plate: ").strip().upper()
                        )
                        if not customer_license_plate:
                            print("\nVehicle license plate is required")
                        else:
                            customer_record[6] = customer_license_plate
                            break

                case 8:
                    break

                case _:
                    print("\nA number must be entered from the provided options")
                    acknowledge = input("\nPress enter to continue. ")

        except ValueError:
            print("\nA number must be entered from the provided options.")
            acknowledge_error = input("\nPress enter to continue. ")


def add_new_customer(customer_info):
    # Todo: ask customer for all relevant info for system archives.
    clear_screen()
    while True:
        new_customer_name = input("Customer name: ").strip().upper()
        if not new_customer_name:
            print("\nName is required")
        else:
            break
    while True:
        new_customer_address = input("\nCustomer address: ").strip().upper()
        if not new_customer_address:
            print("\nAddress is required")
        else:
            break
    while True:
        new_customer_phone_number = (
            input("\nCustomer phone number: ")
            .strip()
            .replace("-", "")
            .replace(" ", "")
            .replace("(", "")
            .replace(")", "")
        )
        if not new_customer_phone_number.isdigit():
            print("\nA phone number is required")
        else:
            break
    while True:
        new_customer_vehicle_year = input("Customer vehicle year: ").strip()
        if not new_customer_vehicle_year.isdigit():
            print("\nVehicle year is required")
        else:
            break
    while True:
        new_customer_vehicle_make = input("Customer vehicle make: ").strip().upper()
        if not new_customer_vehicle_make:
            print("\nVehicle make is required")
        else:
            break
    while True:
        new_customer_vehicle_model = input("Customer vehicle model: ").strip().upper()
        if not new_customer_vehicle_model:
            print("\nVehicle model is required")
        else:
            break
    while True:
        new_customer_license_plate = input("Customer license plate: ").strip().upper()
        if not new_customer_license_plate:
            print("\nVehicle license plate is required")
        else:
            break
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
    highest_number = 0
    for cust_id in customer_info:
        current_number = int(cust_id.split("-")[1])
        if current_number > highest_number:
            highest_number = current_number
    new_customer_id = f"CUST-{highest_number + 1:04d}"
    customer_info[new_customer_id] = new_customer_info
    with open("customer_information.json", "w") as file:
        json.dump(customer_info, file, indent=2)
    clear_screen()
    print(f"New customer added: {new_customer_id}")
    acknowledge = input("\nPress enter to continue. ")


def search_customer_info(customer_info):
    search_running = True
    while search_running:
        clear_screen()
        try:
            user_search = int(input("1. Search\n2. Back\n\n").strip())
        except ValueError:
            clear_screen()
            print("\nA number must be entered from the provided options")
            acknowledge = input("\nPress enter to continue. ")
            continue

        if user_search not in (1, 2):
            clear_screen()
            print("\nA number must be entered from the provided options")
            acknowledge = input("\nPress enter to continue. ")
            continue
        elif user_search == 2:
            return None, None

        while True:
            clear_screen()
            customer_search = (
                input("Enter phone number: ")
                .strip()
                .replace("-", "")
                .replace(" ", "")
                .replace("(", "")
                .replace(")", "")
            )

            found = False
            for cust_id, cust_data in customer_info.items():
                if cust_data[2] == customer_search:
                    return cust_id, cust_data
            if not found:
                print("Customer not found")
                acknowledge = input("\nPress enter to continue. ")

            while True:
                back_to_search_menu = (
                    input("Continue searching (Yes/No) ").strip().upper()
                )
                if back_to_search_menu == "YES":
                    break
                elif back_to_search_menu == "NO":
                    search_running = False
                    break
                else:
                    print('\nPlease enter "Yes" or "No"')
                    acknowledge = input("\nPress enter to continue. ")

            if not search_running:
                break

    return None, None


def display_customer_info(cust_id, cust_data):
    print(
        f"\nCustomer ID: {cust_id}"
        f"\nName: {cust_data[0]}"
        f"\nAddress: {cust_data[1]}"
        f"\nPhone number: {cust_data[2]}"
        f"\nVehicle year: {cust_data[3]}"
        f"\nVehicle make: {cust_data[4]}"
        f"\nVehicle model: {cust_data[5]}"
        f"\nLicense plate: {cust_data[6]}"
    )


def display_customer_history():
    # Todo: search for customer archived history.
    pass


def calculate_price():
    # Todo: calculate prices of customer services requested.
    pass


def display_invoice():
    # Todo: display invoice/services mark up for customer.
    # Todo: Archive/Save invoice to invoices JSON file.
    pass
