import re


def is_valid_number(phone_numbers):
    pattern = re.compile(r'^(?:(?:\+?38|\(\+?38\))[\s-]?)?0[569]\d[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}$')
    for number in phone_numbers:
        if pattern.match(number):
            print(f'Number "{number}" is correct')
        else:
            print(f'Number "{number}" is not correct')

phone_numbers = (
    '0964567654', '38 0976787654', '+380506780098', '096-456-76-54',
    '096 456 76 54', '(+38)0506780098', '44555', '196 4567654',
    '9964567654', '0864567654', '480976787654', '361976787654',
    '09645676544', '380976787654456', '+0964567654',
    '(+38)020-373-12-21', '(+37)0506780098'
)

is_valid_number(phone_numbers)