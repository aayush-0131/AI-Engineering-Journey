import re

def validate_phone(phone):
    pattern = r'^\d{3}-\d{8}$'      #Where ^ represents the start of the string,$ represents the end,\d{3} represents the std and \d{8} represents the local number.

    if re.fullmatch(pattern, phone):
        print(f"'{phone}' is a VALID phone number.")
    else:
        print(f"'{phone}' is an INVALID phone number.")

test_numbers = [
    "011-12345678",
    "987-00112233",
    "01-123456789",
    "0111-1234567",
    "011-1234567",
    "011123456789",
    "01A-12345678",
    "011-1234-5678",
]

for num in test_numbers:
    validate_phone(num)
