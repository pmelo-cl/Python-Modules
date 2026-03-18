import sys


def parse_inventory(args):
    """Parse command line arguments into an inventory dictionary."""
    inventory = {}
    for arg in args:
        if ':' in arg:
            item, qty = arg.split(':', 1)
            inventory[item] = int(qty)
        else:
            raise Exception("Items must be in format (Item:Quantity)")
    return inventory


def display_inventory_report(inventory):
    """Display detailed inventory statistics and categories."""
    print("=== Inventory System Analysis ===")

    total_items = sum(inventory.values())
    unique_types = len(inventory)
    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {unique_types}\n")

    print("=== Current Inventory ===")
    for item, qty in inventory.items():
        percent = (qty / total_items) * 100 if total_items else 0
        print(f"{item}: {qty} unit{'s' if qty > 1 else ''} ({percent:.1f}%)")

    most_abundant = max(inventory.items(), key=lambda x: x[1])
    least_abundant = min(inventory.items(), key=lambda x: x[1])
    print("\n=== Inventory Statistics ===")
    print(f"Most abundant: {most_abundant[0]} ({most_abundant[1]} units)")
    print(f"Least abundant: {least_abundant[0]} ({least_abundant[1]} "
          f"unit{'s' if least_abundant[1] > 1 else ''})")

    moderate = {}
    scarce = {}
    for item, qty in inventory.items():
        if qty >= 4:
            moderate[item] = qty
        else:
            scarce[item] = qty

    print("\n=== Item Categories ===")
    print(f"Moderate: {moderate}")
    print(f"Scarce: {scarce}")

    restock = [item for item, quantity in scarce.items() if quantity <= 1]
    print("\n=== Management Suggestions ===")
    if restock:
        print(f"Restock needed: {', '.join(restock)}")
    else:
        print("No immediate restock needed")

    print("\n=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {', '.join(inventory.keys())}")
    print("Dictionary values: "
          f"{', '.join(str(v) for v in inventory.values())}")
    sample_item = next(iter(inventory))
    print(f"Sample lookup - '{sample_item}' "
          f"in inventory: {sample_item in inventory}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 ft_inventory_system.py item:quantity ...")
        return
    try:
        inventory = parse_inventory(sys.argv[1:])
        display_inventory_report(inventory)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
