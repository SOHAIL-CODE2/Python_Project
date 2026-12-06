"""Invoice calculations and billing menus."""


from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from validators import get_decimal, get_int, get_name, get_nonempty_text

TAX_RATE = Decimal("0.18")
CENT = Decimal("0.01")


def calculate_discount(subtotal):
    """Choose the discount rate for a subtotal."""
    if subtotal < Decimal("1000"):
        return Decimal("0.00")
    if subtotal < Decimal("5000"):
        return Decimal("0.05")
    if subtotal < Decimal("10000"):
        return Decimal("0.10")
    return Decimal("0.15")


def calculate_invoice(items, tax_rate=TAX_RATE):
    """Calculate subtotal, discount, tax, and final total."""
    subtotal = sum((item["price"] * item["quantity"] for item in items), Decimal("0.00"))
    discount_rate = calculate_discount(subtotal)
    discount_amount = (subtotal * discount_rate).quantize(CENT, rounding=ROUND_HALF_UP)
    taxable = subtotal - discount_amount
    tax_amount = (taxable * tax_rate).quantize(CENT, rounding=ROUND_HALF_UP)
    grand_total = (taxable + tax_amount).quantize(CENT, rounding=ROUND_HALF_UP)
    return {"subtotal": subtotal, "discount_rate": discount_rate,
            "discount_amount": discount_amount, "taxable": taxable,
            "tax_rate": tax_rate, "tax_amount": tax_amount,
            "grand_total": grand_total}


def print_invoice(invoice):
    """Display an itemized invoice."""
    print("\nInvoice")
    print(f"Bill No: {invoice['bill_no']}  Date: {invoice['date']}")
    print(f"Customer: {invoice['customer']}")
    print(f"{'Item':<22}{'Price':>10}{'Qty':>6}{'Total':>12}")
    for item in invoice["items"]:
        line_total = item["price"] * item["quantity"]
        print(f"{item['name']:<22}{item['price']:>10.2f}{item['quantity']:>6}{line_total:>12.2f}")
    totals = invoice["calculation"]
    print(f"Subtotal: {totals['subtotal']:.2f}")
    print(f"Discount ({totals['discount_rate'] * 100:.0f}%): -{totals['discount_amount']:.2f}")
    print(f"Taxable amount: {totals['taxable']:.2f}")
    print(f"Tax ({totals['tax_rate'] * 100:.0f}%): {totals['tax_amount']:.2f}")
    print(f"GRAND TOTAL: {totals['grand_total']:.2f}")
    print("Thank you for your purchase!")


def create_bill(bills):
    """Collect invoice items and save the completed bill."""
    customer = get_name("Customer name: ")
    print("Add items one by one. Type 'done' when finished.")
    items = []
    while True:
        name = input("Item name (or done): ").strip()
        if name.casefold() == "done":
            break
        if not name:
            print("Item name cannot be empty.")
            continue
        price = get_decimal("Unit price: ", min_val=Decimal("0.01"), places=2)
        quantity = get_int("Quantity (at least 1): ", min_val=1)
        items.append({"name": name, "price": price, "quantity": quantity})
    if not items:
        print("No items added. Bill was not created.")
        return
    invoice = {"bill_no": f"B-{len(bills) + 1:04d}", "date": date.today().isoformat(),
               "customer": customer, "items": items}
    invoice["calculation"] = calculate_invoice(items)
    bills.append(invoice)
    print_invoice(invoice)


def billing_menu(bills):
    """Open billing options."""
    while True:
        print("\nBilling system")
        print("1. Create bill\n2. View bills\n3. Back")
        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            create_bill(bills)
        elif choice == "2":
            if not bills:
                print("No bills available.")
            else:
                for bill in bills:
                    print_invoice(bill)
        elif choice == "3":
            return
        else:
            print("Invalid choice. Enter 1-3.")
