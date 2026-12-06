"""Input validation helpers."""


from decimal import Decimal, InvalidOperation
import re


def get_choice(prompt, options):
    """Read a choice from a fixed set of options."""
    allowed = {str(option) for option in options}
    while True:
        value = input(prompt).strip()
        if value in allowed:
            return value
        print(f"Invalid choice. Choose one of: {', '.join(sorted(allowed))}.")


def get_int(prompt, min_val=None, max_val=None):
    """Read an integer within optional limits."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if min_val is not None and value < min_val:
            print(f"Value must be at least {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"Value must be no more than {max_val}.")
            continue
        return value


def get_decimal(prompt, min_val=None, max_val=None, places=None):
    """Read a decimal within optional limits."""
    while True:
        raw = input(prompt).strip()
        try:
            value = Decimal(raw)
            if not value.is_finite():
                raise InvalidOperation
        except (InvalidOperation, ValueError):
            print("Invalid input. Please enter a number.")
            continue
        if min_val is not None and value < Decimal(str(min_val)):
            print(f"Value must be at least {min_val}.")
            continue
        if max_val is not None and value > Decimal(str(max_val)):
            print(f"Value must be no more than {max_val}.")
            continue
        if places is not None and max(0, -value.as_tuple().exponent) > places:
            print(f"Enter no more than {places} decimal places.")
            continue
        return value


def get_name(prompt):
    """Read a valid personal name."""
    while True:
        value = " ".join(input(prompt).strip().split())
        if 2 <= len(value) <= 40 and re.fullmatch(r"[A-Za-z ]+", value):
            return value
        print("Name must contain 2-40 letters and spaces.")


def get_nonempty_text(prompt, max_length=80):
    """Read a non-empty text value."""
    while True:
        value = input(prompt).strip()
        if value and len(value) <= max_length:
            return value
        print(f"Enter text containing 1-{max_length} characters.")


def get_category(prompt, categories):
    """Read one category from the allowed list."""
    lookup = {item.casefold(): item for item in categories}
    while True:
        value = input(prompt).strip()
        if value.casefold() in lookup:
            return lookup[value.casefold()]
        print(f"Choose a category from: {', '.join(categories)}.")


def get_yes_no(prompt):
    """Read a yes or no response."""
    while True:
        value = input(prompt).strip().casefold()
        if value in ("y", "yes"):
            return True
        if value in ("n", "no"):
            return False
        print("Please enter yes or no.")
