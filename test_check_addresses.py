import unittest

from check_addresses import check, find_issues, phone_number

GOOD = {"order_id": "1", "phone": "9000000001", "address": "12 Garden Road, City Park",
        "city": "Bhopal", "pincode": "462001"}


class CheckAddresses(unittest.TestCase):
    def test_good_order_ships(self):
        self.assertEqual(check([GOOD])[0]["action"], "SHIP")

    def test_phone_formats(self):
        for value in ("+91 90000 00001", "09000000001", "9000000001"):
            self.assertEqual(phone_number(value), "9000000001")
        for value in ("", "12345", "1000000001"):
            self.assertEqual(phone_number(value), "")

    def test_pincode(self):
        self.assertEqual(find_issues({**GOOD, "pincode": "462 001"}), [])
        self.assertEqual(find_issues({**GOOD, "pincode": "062001"}), ["PIN code not valid"])

    def test_duplicate(self):
        rows = check([GOOD, {**GOOD, "order_id": "2"}])
        self.assertEqual(rows[1]["issues"], "possible duplicate of 1")

    def test_missing_details(self):
        self.assertEqual(find_issues({**GOOD, "city": "", "address": "Main Road"}),
                         ["city missing", "address too short", "house or plot number missing"])


if __name__ == "__main__":
    unittest.main()
