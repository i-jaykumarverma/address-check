"""Mark orders to ship or hold by checking phone, PIN code and address before dispatch.

Usage: python check_addresses.py [orders.csv] [--out checked.csv]
"""
import argparse
import csv
import re
from pathlib import Path


def digits(value):
    return re.sub(r"\D", "", value or "")


def phone_number(value):
    """Ten-digit Indian mobile number, or an empty string if it is not valid."""
    number = digits(value)
    if len(number) == 12 and number.startswith("91"):
        number = number[2:]
    elif len(number) == 11 and number.startswith("0"):
        number = number[1:]
    return number if re.fullmatch(r"[6-9]\d{9}", number) else ""


def find_issues(order):
    issues = []
    address = (order["address"] or "").strip()
    if not phone_number(order["phone"]):
        issues.append("phone number not valid")
    if not re.fullmatch(r"[1-9]\d{5}", (order["pincode"] or "").replace(" ", "")):
        issues.append("PIN code not valid")
    if not (order["city"] or "").strip():
        issues.append("city missing")
    if len(address) < 15:
        issues.append("address too short")
    if not re.search(r"\d", address):
        issues.append("house or plot number missing")
    return issues


def check(orders):
    seen, results = {}, []
    for order in orders:
        issues = find_issues(order)
        key = (phone_number(order["phone"]), order["address"].strip().lower())
        if key[0] and key in seen:
            issues.append(f"possible duplicate of {seen[key]}")
        seen.setdefault(key, order["order_id"])
        results.append({"order_id": order["order_id"], "action": "HOLD" if issues else "SHIP",
                        "issues": "; ".join(issues)})
    return results


def main():
    p = argparse.ArgumentParser(description="Check order addresses before dispatch.")
    p.add_argument("orders", nargs="?", default=str(Path(__file__).parent / "sample_orders.csv"))
    p.add_argument("--out", default="checked.csv")
    args = p.parse_args()
    with open(args.orders, newline="", encoding="utf-8-sig") as f:
        rows = check(csv.DictReader(f))
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["order_id", "action", "issues"])
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['order_id']}  {r['action']}  {r['issues']}".rstrip())
    print(f"\n{sum(r['action'] == 'HOLD' for r in rows)} of {len(rows)} orders on hold. Saved to {args.out}")


if __name__ == "__main__":
    main()
