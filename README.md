# Address check

![tests](https://github.com/i-jaykumarverma/address-check/actions/workflows/tests.yml/badge.svg)

A small Python tool that checks Indian orders before dispatch and marks each one SHIP or HOLD.

It finds:

- phone numbers that are not valid
- PIN codes that are not valid
- missing city, short address or no house number
- possible duplicate orders (same phone and address)

All orders in `sample_orders.csv` are made up.

## Run it

Python 3.9 or newer. No extra packages are needed.

```
python check_addresses.py
```

Output on the sample data:

```
S-101  SHIP
S-102  HOLD  address too short; house or plot number missing
S-103  HOLD  phone number not valid
S-104  HOLD  PIN code not valid
S-105  HOLD  possible duplicate of S-101
S-106  HOLD  city missing

5 of 6 orders on hold. Saved to checked.csv
```

For your own file, keep the same column names and run:

```
python check_addresses.py my_orders.csv --out checked.csv
```

## Tests

```
python -m unittest
```

## Limits

The tool checks the format only. It does not confirm that a PIN code exists or matches the city. Some correct addresses have no house number, so a person should review the orders on hold.
