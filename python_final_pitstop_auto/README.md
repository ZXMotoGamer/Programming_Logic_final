# Pitstop Auto

Pitstop Auto is a terminal-based Python application for managing oil-change
work orders. It supports a console menu and includes a helper module for
customer information and work-order data.

> This is a classroom project currently under development. Several menu and
> work-order features are represented in the source but are not fully
> implemented yet.

## Features

The application is intended to provide:

- Customer lookup by phone number
- Add, edit, and view customer information
- Oil-change and add-on selection
- Work-order and invoice generation
- Customer service history
- JSON-based customer and invoice storage

## Project files

- `psa_main_0.04.py` - application entry point and main menu
- `psa_functions.py` - menu, validation, customer, and JSON helper functions
- `project_layout.txt` - original project requirements and system design

## Requirements

- Python 3.10 or newer

The application uses only the Python standard library.

## Run the application

Open a terminal in this directory and run:

```powershell
python psa_main_0.04.py
```

## Data files

The terminal application attempts to load customer and invoice records from:

- `customer_information.json`
- `invoices.json`

If these files do not exist or contain invalid JSON, the application starts with
an empty data set. Use fictional customer details for testing; this project is
intended for classroom use and does not include production-grade security or
database storage.

## Available services

| Service | Price |
|---|---:|
| Standard oil change | $39.95 |
| Syn-blend oil change | $54.95 |
| Full-syn oil change | $69.95 |

Available oil weights are `10w30`, `5w30`, and `5w20`.

| Add-on | Price |
|---|---:|
| Air filter | $24.95 |
| Cabin air filter | $29.95 |
| Wiper blades | $44.00 |
| Tire rotation | $20.00 |
| Wheel alignment | $129.95 |

## Development status

The main menu and customer search flow are implemented, but the following
features in `psa_functions.py` are placeholders and still need implementation:

- Work-order creation
- Service price calculation
- Invoice display and invoice archiving
- Customer history display
