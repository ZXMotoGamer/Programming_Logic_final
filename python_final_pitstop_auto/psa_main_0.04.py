"""
Assignment: Finale project
date:11/22/2026 - //2026
File: psa_main_0.04.py
"""

import json
import psa_functions

SERVICES = ("Standard oil change", "Syn-blend oil change", "Full-syn oil change")
OIL_WEIGHT = ("10w30", "5w30", "5w20")
ADD_ONS = (
    "Air filter",
    "Cabin air filter",
    "Wiper blades",
    "Tire rotation",
    "Wheel alignment",
)

customer_info = {}
invoices = {}

customer_info = psa_functions.load_json("customer_information.json")
invoices = psa_functions.load_json("invoices.json")


def main():
    is_running = True
    while is_running:
        psa_functions.clear_screen()
        user_choice = psa_functions.main_menu()
        match user_choice:
            case 1:
                psa_functions.search_customer_info(customer_info)

            case 2:
                psa_functions.clear_screen()
                psa_functions.search_customer_info(customer_info)

            case 3:
                psa_functions.clear_screen()
                psa_functions.search_customer_info(customer_info)

            case 4:
                while True:
                    psa_functions.clear_screen()
                    try:
                        shutdown = int(input("1. Shutdown\n2. Back").strip())
                        if shutdown not in (1, 2):
                            psa_functions.clear_screen()
                            print(
                                "\nA number must be entered from the provided options"
                            )
                            acknowledge = input("\nPress enter to continue. ")
                            continue
                        elif shutdown == 2:
                            break
                        else:
                            psa_functions.clear_screen()
                            print("Shutting down...")
                            is_running = False
                            break
                    except ValueError:
                        print("\nA number must be entered from the provided options")
                        acknowledge = input("\nPress enter to continue. ")

            case _:
                pass


if __name__ == "__main__":
    main()
